"""Executable command-policy reference; it cannot energize a motor.

The embedded adapter must translate each result to Rev B Controller.request,
never to raw driver GPIOs. Home Assistant integration is a separate adapter.
"""
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Sample:
    fahrenheit: float
    sampled_s: float

    def fresh(self, now):
        return (math.isfinite(self.fahrenheit) and -40 <= self.fahrenheit <= 185
                and math.isfinite(self.sampled_s) and 0 <= now - self.sampled_s < 180)


def intent(mode, position, now, indoor=None, outdoor=None, scheduled=None):
    """Return a desired endpoint or None;unknown/moving positions cannot start."""
    if position not in ('open', 'closed'):
        return None
    if mode == 'Schedule':
        return ('open' if scheduled else 'close') if isinstance(scheduled, bool) else None
    if mode not in ('Indoor temperature', 'Free cooling'):
        return None
    if indoor is None or not indoor.fresh(now):
        return None
    room = indoor.fahrenheit
    if mode == 'Indoor temperature':
        return 'open' if room > 75 else ('close' if room < 70 else None)
    if outdoor is None or not outdoor.fresh(now):
        return None
    air = outdoor.fahrenheit
    if room < 70 or air < 55 or air > 85 or air >= room - 1:
        return 'close'
    if room > 75 and 55 <= air <= 85 and air <= room - 3:
        return 'open'
    return None


class Policy:
    def __init__(self):
        self.automatic = False
        self._mode = 'Manual'
        self.candidate = None
        self.candidate_since = None
        self.last_dispatch = None
        self.awaiting_motion = False

    @property
    def mode(self):
        return self._mode

    @mode.setter
    def mode(self, value):
        if value not in ('Manual', 'Indoor temperature', 'Free cooling', 'Schedule'):
            raise ValueError(value)
        self._mode = value
        self.set_automatic(False)

    def set_automatic(self, enabled):
        self.automatic = bool(enabled)
        self._clear_candidate()
        self.awaiting_motion = False

    def manual(self, command):
        if command not in ('open', 'close', 'stop'):
            raise ValueError(command)
        self.set_automatic(False)
        return command

    def _clear_candidate(self):
        self.candidate = self.candidate_since = None

    def decide(self, *, now, position, ready, fault, indoor=None, outdoor=None, scheduled=None):
        # Fault unknown/unavailable is not evidence of safety.
        if fault is not False:
            self.set_automatic(False)
            return None
        if position in ('opening', 'closing'):
            self.awaiting_motion = False
        if not self.automatic or not ready or position not in ('open', 'closed'):
            self._clear_candidate()
            return None
        if self.awaiting_motion:
            return None  # no blind retry if command was never acknowledged
        target = intent(self.mode, position, now, indoor, outdoor, scheduled)
        if target is None or target == ('open' if position == 'open' else 'close'):
            self._clear_candidate()
            return None
        if target != self.candidate:
            self.candidate, self.candidate_since = target, now
            return None
        if now < self.candidate_since:
            self._clear_candidate()
            return None
        if now - self.candidate_since < 120:
            return None
        if self.last_dispatch is not None and now - self.last_dispatch < 600:
            return None
        self.last_dispatch = now
        self.awaiting_motion = True
        self._clear_candidate()
        return target
