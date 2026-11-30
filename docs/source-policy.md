# Source records and credentials

Record supplier URLs, retrieval dates, part numbers and the measurements used by the design. Keep manufacturer CAD and datasheets needed to reproduce verification. Do not commit downloaded website HTML, browser profiles, checkout sessions, cookies or credentials. Our generated CAD viewers are project outputs and belong in Git.

Run `python3 scripts/check_secrets.py` before publishing. It scans tracked files and ZIP contents without displaying credentials. It checks common credential formats; it is not proof that every possible secret is absent. Install the repository hooks with `git config core.hooksPath .githooks`.

The supplier HTML snapshots were removed on 2026-11-30. A supplier Google Maps key triggered GitHub alert #1. GitHub reported validity unknown. Removing a tracked file does not erase past commits or revoke a key. Historical copies need a separately approved history rewrite; a third-party key can only be revoked by its owner.

Three obsolete build ZIPs that bundled raw supplier HTML were removed from the current tree. Their reproducible sources and earlier Git milestones remain. The current controller ZIP is rebuilt from the cleaned sources.

The user chose to retain published history. The cleanup applies to the current files; historical snapshots remain in earlier commits and tags.
