# Rebuilding the controller

All project sources,CAD,PCB exports,compiled firmware and milestone history are versioned in this Git repository. Downloaded compiler binaries are dependencies,not project work. Their exact versions and vendor-verified checksums are committed in toolchain.lock.json.

On thisAppleSiliconMac:

```sh
python3 controls/thread-m5/setup_toolchain.py
python3 controls/thread-m5/setup_toolchain.py --check
python3 controls/thread-m5/build_firmware.py
python3 controls/thread-m5/verify.py --controls-only
```

The installer caches downloads and tools persistently under project.toolchains/arduino(ignored byGit). Reboots do not normally remove it. A fresh clone recreates that cache from the committed lock/setup files;the initial install needs network access. Installer checks theArduinoCLI archive and executable SHA256,then installs pinnedESP32core3.3.12. CLI verifies the core/tool archive checksums from the vendor index. Other computer platforms need a vendor-verified archive/checksum entry;do not change the build version ad hoc.

Compiled binaries and their source hashes are in firmware/release and firmware/manifest.json. They remain inGit even if the compiler cache is missing. Firmware build logs and targetFQBN/core version are recorded.

For a firmware/docs-only change,the controls-only verifier runs all controller/circuit/pickup tests and verifies manufacturing file/source/binary identities. It explicitly does not rerunKiCadERC/DRC. Hardware/routing changes require the full verify.py command withKiCad configured.

Project remote:https://github.com/sbuss/window-opener.git
