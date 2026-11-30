# Building the controller

Run these commands from the repository root on an Apple Silicon Mac:

```sh
python3 electronics/setup_toolchain.py
python3 electronics/setup_toolchain.py --check
python3 electronics/build_firmware.py
python3 electronics/verify.py --controls-only
```

The installer downloads the versions pinned in `toolchain.lock.json` and keeps them in `.toolchains/arduino/`. This cache is ignored by Git; a fresh clone recreates it. The first installation needs internet access. Other platforms need a verified download entry in the lock file.

Compiled binaries are in `firmware/release/`. Their hashes and source hashes are recorded in `firmware/manifest.json`.

The controls-only check runs the controller tests and verifies source, firmware and manufacturing-file identities. PCB changes also require the full `verify.py` check with KiCad installed.

To rebuild the downloadable source package:

```sh
python3 electronics/package_release.py
```

The result is `electronics/release/controller-build.zip`.
