# Box3D for Redot 0.1.0

First public release of the Redot port of Stink-O's Box3D GDExtension. It tracks
`box3d-godot` 0.6.0 and Box3D v0.1.0, with the binding rebuilt for Redot.

## Downloads

| File | What it is |
| --- | --- |
| `box3d-windows-addon.zip` | Windows x86_64 addon: debug + release DLLs, manifest, icons, licenses. Unzip so `addons/box3d/` sits next to `project.godot`. |
| `box3d-windows-demo.zip` | Windows x86_64 demo build (release-only). |
| `box3d-linux-addon.zip` | Linux x86_64 addon: debug + release `.so` libraries, manifest, icons, licenses. |
| `box3d-linux-demo.zip` | Linux x86_64 demo project. |
| `box3d-web-demo.zip` | Threaded Web demo. Needs COOP/COEP and `SharedArrayBuffer`; it is also embedded on itch. |

`SHA256SUMS.txt` contains the checksums for every file.

## Install the addon

1. Download `box3d-windows-addon.zip` (or `box3d-linux-addon.zip`).
2. Unzip it so `addons/box3d/` sits next to your `project.godot`.
3. Restart Redot. `Box3DWorld` appears in the Add Node dialog.

The debug library is for the editor; exported games use the release library.

## Requirements

- Redot **26.3+**: validated with Redot 26.3 stable (Web) and 26.4 alpha
  (desktop). The addon declares `compatibility_minimum = "26.3"`.
- The Web build needs a dlink-enabled web template. The stock
  `web_release.zip` has no GDExtension support; use `web_dlink_release.zip`
  from the matching export templates pack.

## Highlights

- 86 interactive samples: stacks, a ragdoll, a drivable car, joints, queries,
  determinism showcases and toys.
- 21 documented `Box3D*` classes, with in-editor documentation and gizmos.
- Engine selector to rerun a sample on Box3D, Godot Physics or Jolt.
- Recording and replay timeline, stats overlay and per-phase solver profiler.
- One addon folder for Windows and Linux; the demo is also exported for
  threaded Web.

## Known limitations

- Windows is distributed release-only; a standalone debug export template is
  deferred.
- Linux builds and packages are validated; editor/export validation on Linux is
  still pending.
- macOS and Android are not part of this release.
- This is an early, experimental, heavily AI-assisted project (as is the
  original `box3d-godot`). Expect rough edges and API churn.

## Credits and license

- Box3D: Erin Catto and contributors.
- Original GDExtension binding: Stink-O
  ([`box3d-godot`](https://github.com/Stink-O/box3d-godot)).
- Redot port: AluranDev and contributors.

MIT licensed. See `LICENSE` and the notices in the addon package.
