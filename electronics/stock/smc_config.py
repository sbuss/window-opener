#!/usr/bin/env python3
"""Configure a stock Pololu 1364 via its published USB SDK protocol.

Wire the motor only after running the commissioning checks. Works without the
Windows GUI; requires PyUSB and libusb. No settings are written without --apply.
Protocol/layout: pololu/pololu-usb-sdk, SimpleMotorControllerG2/SmcG2/{Protocol,Smc}.cs.
"""
import argparse
import hashlib
import json
import struct
from pathlib import Path

SIZE = 132
VID, PID = 0x1FFB, 0x00A5  # The 24v12, not a similarly named driver carrier.
FLAGS = (1 << 2) | (1 << 7) | (1 << 10) | (1 << 11)


def current_ma(code, offset, scale):
    """Manufacturer integer formula; 24v12 current shunt is 3 milliohms."""
    voltage = code * 65536 // 3200
    return max(0, voltage - offset) * scale // 3 // 3200


def configure(source):
    if len(source) != SIZE:
        raise ValueError('Unexpected settings layout; no write is safe')
    result = bytearray(source)
    offset, scale = struct.unpack_from('<HH', source, 40)
    if not (1 <= scale <= 65535 and offset < 65535):
        raise ValueError('Invalid current calibration')
    codes = [n for n in range(3201) if current_ma(n, offset, scale) <= 4000]
    code = max(codes)
    if not 3900 < current_ma(code, offset, scale) <= 4000:
        raise ValueError('Cannot represent the required current limit')
    # Preserve the manufacturer's thermal-response selection and both thresholds.
    gradual = struct.unpack_from('<I', source)[0] & (1 << 6)
    struct.pack_into('<I', result, 0, FLAGS | gradual)
    result[4:8] = bytes([0, 0, 0, 13])  # Serial/USB, no mixing, binary, address13.
    struct.pack_into('<HHH', result, 8, 625, 1, 25)  # 115200baud,1ms,250ms.
    struct.pack_into('<HHH', result, 32, 9000, 10000, 16000)
    struct.pack_into('<H', result, 38, code)
    for at, alternate in ((44, 0), (60, 0), (76, 1), (92, 2)):
        # Closed switch grounds A input; opened/broken wire rises to +3200.
        struct.pack_into('<BBBBHHHHHH', result, at,
                         0, 0, alternate, 1 if alternate else 0,
                         0, 4095, 40, 4055, 2015, 2080)
    for at in (108, 120):
        struct.pack_into('<HHHHHH', result, at, 3200, 0, 0, 500, 0, 0)
    return bytes(result)


def verify(data):
    try:
        return configure(data) == bytes(data)
    except (ValueError, struct.error):
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--receipt', type=Path,
                        default=Path.home() / '.config/window-opener/smc-receipt.json')
    args = parser.parse_args()
    import usb.core
    devices = list(usb.core.find(find_all=True, idVendor=VID, idProduct=PID))
    if len(devices) != 1:
        raise SystemExit('Connect exactly one Pololu1364 by USB, with motor power unplugged')
    dev = devices[0]
    # USB kill first, even during a read-only configuration preview.
    dev.ctrl_transfer(0x40, 0x93, 1, 0, timeout=1000)
    before = bytes(dev.ctrl_transfer(0xC0, 0x81, 0, 0, SIZE, timeout=1000))
    after = configure(before)
    code, offset, scale = struct.unpack_from('<HHH', after, 38)
    print(json.dumps({'model': 'Pololu1364/SMC G2 24v12',
                      'current_limit_code': code,
                      'nominal_current_limit_mA': current_ma(code, offset, scale),
                      'command_timeout_ms': 250,
                      'thermal_fields_preserved': before[16:20] == after[16:20],
                      'settings_changed': before != after,
                      'applied': args.apply}, indent=2))
    if not args.apply:
        return
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    # Keep a local backup, outside Git, before altering nonvolatile settings.
    args.receipt.with_suffix('.before.bin').write_bytes(before)
    dev.ctrl_transfer(0x40, 0x82, 0, 0, after, timeout=1000)
    readback = bytes(dev.ctrl_transfer(0xC0, 0x81, 0, 0, SIZE, timeout=1000))
    if readback != after or not verify(readback):
        raise SystemExit('Settings readback failed; leave motor disconnected')
    args.receipt.write_text(json.dumps({
        'model': '1364', 'sha256': hashlib.sha256(readback).hexdigest(),
        'current_limit_code': code, 'current_limit_mA': current_ma(code, offset, scale),
        'thermal_thresholds_tenths_C': list(struct.unpack_from('<HH', readback, 16)),
        'readback_verified': True, 'physical_tests_passed': False}, indent=2) + '\n')
    print('Verified settings. Unplug USB and power-cycle before commissioning.')


if __name__ == '__main__':
    main()
