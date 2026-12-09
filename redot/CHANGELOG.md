# Changelog

What changed in each release of Box3D for Redot, newest first. The Redot port
tracks [`Stink-O/box3d-godot`](https://github.com/Stink-O/box3d-godot); each
entry lists the upstream binding release it packages.

## 0.2.0 (2026-12-09)

Tracks `box3d-godot` 0.7.0 and upstream Box3D c49bcc6. This is the first Redot
release that includes the full 0.7 sample set and the new character and joints.

- **Old recordings no longer load.** Upstream bumped the snapshot and
  recording formats when it removed per-body motion locks, so `.b3rec` files
  made with 0.1.0 (binding 0.6.0) or earlier are refused. Record them again.
  Upstream bumped its own version to 0.7.0 for this format change.
- **Upstream synced** to c49bcc6: the dynamic mover, motion locks as a joint,
  mover/pogo/tire joints, ghost-collision reduction on meshes, the pull-model
  task API, vehicle tech and many fixes.
- **`Box3DDynamicCharacter`**, upstream's new dynamic character controller: a
  real dynamic capsule body that walks on a pogo spring, so it climbs steps,
  rides platforms, gets pushed and pushes back. Set `move_input`, call
  `jump()`. It is documented and has its own icon alongside the original
  kinematic `Box3DCharacterBody`.
- **New joints:** `Box3DMotionLockJoint` (lock a body to the world or another
  body along chosen axes, including 2D motion) and `Box3DMoverJoint` (drive a
  body to a target velocity with a force cap). Both have doc classes, editor
  gizmos and icons.
- **Body locks changed underneath.** `lock_linear_*` / `lock_angular_*` keep
  working, but Box3D now implements them as fixed rotation plus a motion lock
  joint. Linear locks now hold a position (the old ones only stopped
  velocity), and locking exactly one rotation axis is no longer supported
  (it warns and is ignored).
- `Box3DHingeJoint.max_spring_torque` now uses Box3D's own spring cap instead
  of a hidden helper joint.
- `Box3DCollision.collide_triangle_and_hull()` ignores `triangle_flags`
  (upstream dropped them).
- **14 new samples:** Dynamic Mover (upstream's full playground for the new
  character), Raycast Vehicle, Motion Lock Joint, Locked Joints, Far Motion
  Lock, Translation Locked Platform, Spherical Motor Frame, Bollard Twist
  Spring, Hinge Joint Motors, Bricard Linkage, Turning Platform, Rolling Deck,
  Bullet Thin Plate and Wedged Sphere. The demo now has **100 samples**.
- **Smoother motion on fast screens.** Labels, wheels, ropes and debug lines
  in the demo no longer trail a ghost behind the bodies they follow on
  120 Hz+ displays, and the demo's physics jitter fix is off as Redot advises
  with interpolation. `Box3DWorld` warns in the Scene dock when a project's
  settings would make bodies judder, and the addon README explains the fix for
  your own followers.
- Updated doc classes, icons, tests, demo project and README for the 0.7
  binding. The feature suite passes 1050/1050 checks and the sample suite
  passes 100/100 samples on Redot 26.4 alpha (standard, Windows x86_64).

## 0.1.0 (2026-10-23)

First public Redot release. Tracks `box3d-godot` 0.6.0 and Box3D v0.1.0.

- Rebuilt the original GDExtension binding for Redot 26.3+.
- 86 interactive samples, 21 documented classes, editor gizmos, recording and
  replay, and a physics-engine selector (Box3D, Godot Physics, Jolt).
- Windows x86_64 addon and demo, Linux x86_64 addon/demo project, and a
  threaded Web demo.
