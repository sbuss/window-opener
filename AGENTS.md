# Model version control

The user explicitly wants version control for working models.

- Keep native FreeCAD files, source parameters/generators, CAD exports, drawings, BOM, control specifications and final review artifacts in Git.
- Save coherent design milestones as commits. Use `codex/` branches for design experiments and preserve existing milestone tags.
- Record each released model in `VERSION_HISTORY.md`, including its validation status and unresolved physical measurements. A valid CAD file is not a physically proven mechanism.
- Before regenerating CAD, inspect Git status and preserve any user edits to the native FreeCAD model. GUI-only edits can be lost when the generator overwrites the file; transfer intended changes into the source or retain them in a separate committed revision.
- When changing geometry, update corresponding exports and verify them with `research/verify_exports.py`. Commit sources and matching outputs together. Apply equivalent targeted checks when only documents or controls change.
- Keep FreeCAD recovery files and temporary preview renders local. Do not delete them to make Git status clean.
- Do not push or create a remote repository unless the user authorizes that destination. Local commits provide history; they are not an off-device backup.
