# Windows local install for Redot

The packaging script produces a Windows x86_64 addon and a demo as separate ZIP files. Extract `addons/box3d/` next to `project.godot` and restart Redot. The package contains debug and release libraries, licenses and `SHA256SUMS.json`. The current delivery is **release-only**: the debug library is included for editor use, but no standalone debug export is distributed. Validation uses Redot 26.4 alpha standard `9ad6bae5`.

To create and inspect packages from the repository root, using new directories:

```powershell
python tools/redot-port/package/package_windows.py --output artifacts/my-package
python tools/redot-port/package/inspect_windows.py --packages artifacts/my-package --output artifacts/my-inspection
```

`--source` packages a demo copy other than `redot/demo`; the default is `redot/demo`. The script includes the seven notices from `licenses/` and `addons/box3d/LICENSE-redot-cpp.md`. Inspection checks structure, declared hashes, licenses, Windows libraries and static `ext_resource` references. It does not run the editor or an export and does not prove a clean install.

The workflow `.github/workflows/redot-windows-package.yml` builds debug and release with `/pathmap`, packages, inspects and runs the scanner.

The scanner `check_windows_distribution.py` records findings and applies the reviewed A7 disposition to the EXE whose SHA-256 and complete match list appear in `upstream-exe-policy.json`. The default policy contains the A7 and A9 identities. Each disposition keeps its reason and provenance; any different EXE, different inventory, or personal path in another file is rejected. ASCII/UTF-16 screening does not prove the absence of compressed paths or complete license compliance.
