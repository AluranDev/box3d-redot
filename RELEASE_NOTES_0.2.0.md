# Box3D for Redot 0.2.0

The second Redot release. It ports `box3d-godot` **0.7.0** (upstream Box3D
c49bcc6) and keeps the binding built for Redot 26.3+.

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

- Redot **26.3+**: validated on Redot 26.4 alpha standard (Windows x86_64);
  the addon declares `compatibility_minimum = "26.3"`. The Web build keeps the
  validated 26.3-stable dlink target.
- The Web build needs a dlink-enabled web template. The stock
  `web_release.zip` has no GDExtension support; use `web_dlink_release.zip`
  from the matching export templates pack.
- `.b3rec` recordings made with 0.1.0 or any earlier release will not load;
  the recording format changed upstream in 0.7.0.

## Highlights

- **100 interactive samples**, up from 86: stacks, ragdolls, drivable
  vehicles, both character controllers, joints, queries, determinism
  showcases and toys.
- **24 documented `Box3D*` classes**, with in-editor documentation and
  gizmos. Includes the new `Box3DDynamicCharacter`, `Box3DMotionLockJoint`
  and `Box3DMoverJoint`.
- **Two character controllers:** the kinematic `Box3DCharacterBody` and the
  new dynamic `Box3DDynamicCharacter` (mover + pogo spring).
- **Eleven joints**, including the new motion-lock and mover joints.
- Engine selector to rerun a sample on Box3D, Godot Physics or Jolt.
- Recording and replay timeline, stats overlay and per-phase solver profiler.
- Smoother followers on 120 Hz+ displays: the demo uses Redot physics
  interpolation with the jitter fix off, and `Box3DWorld` warns when a
  project's settings would make bodies judder.
- One addon folder for Windows and Linux; the demo is also exported for
  threaded Web.

## Validation

On Redot 26.4 alpha standard for Windows x86_64, the 0.2.0 debug library
passes the full self-test: **1050/1050 feature checks** and **100/100
samples**. The release library is built from the same sources; the Mono editor
rerun is pending.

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
