<p align="center">
  <img alt="Box3D for Redot" width="600" src="redot/branding/box3d-redot-logo-dark.png">
</p>

# Box3D for Redot

**Current release:** [0.2.0](https://github.com/AluranDev/box3d-redot/releases/tag/v0.2.0) — tracks `box3d-godot` 0.7.0.

> **Port provenance:** This repository is a Redot port of
> [Stink-O/box3d-godot](https://github.com/Stink-O/box3d-godot), the original
> Godot GDExtension binding by Stink-O. That project is a fork of
> [erincatto/box3d](https://github.com/erincatto/box3d), Erin Catto's 3D
> rigid-body physics engine. The engine sources under `src/` and `include/` are
> unchanged; the Redot binding lives in `redot/`.

> **Disclaimer and project status:** This is a personal, experimental, long-term
> learning project, heavily AI-assisted (as is the original box3d-godot). I will
> try to bring over new and updated Box3D and box3d-godot features when possible,
> but the project will mainly target what works best for my own use. It may
> diverge from box3d-godot over time. The ultimate goal is a stable Box3D
> extension for Redot and for a game I am working on.
>
> **Early and experimental:** Box3D itself is v0.1.0 and this binding is young.
> Expect rough edges and API churn; it is a starting point to build on, not a
> production dependency. The current delivery covers Windows x86_64
> (release-only demo), Linux x86_64 (addons and demo project) and threaded Web.
> Android and macOS are not included.

**[Box3D](https://github.com/erincatto/box3d)**, Erin Catto's 3D rigid-body
physics engine, embedded in **[Redot 26.3+](https://redotengine.org)** as a
GDExtension: drop in a `Box3DWorld`, add `Box3DBody` nodes, and simulate.

<p align="center">
  <a href="https://redotengine.org"><img alt="Redot 26.3+" src="https://img.shields.io/badge/Redot-26.3%2B-ff3b0a"></a>
  <a href="https://github.com/AluranDev/box3d-redot/releases/tag/v0.2.0"><img alt="release v0.2.0" src="https://img.shields.io/badge/release-v0.2.0-e85d04"></a>
  <a href="https://aluran.itch.io/box3d-redot"><img alt="itch.io play in browser" src="https://img.shields.io/badge/itch.io-play%20in%20browser-fa5c5c?logo=itch.io&logoColor=white"></a>
  <a href="https://github.com/AluranDev/box3d-redot"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-source-181717?logo=github"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-blue"></a>
</p>

This repository keeps the upstream Box3D engine unchanged and ports the
original binding to Redot. Everything Redot-specific lives in
**[`redot/`](redot/)**; the upstream engine sources remain unchanged so the
fork stays easy to sync with upstream.

**Contents:** [Features](#features) ·
[New in 0.7.0](#new-in-070-upstream-binding) ·
[Changelog](redot/CHANGELOG.md) ·
[Demo](#demo) ·
[Getting started](#getting-started) ·
[Your own project](#add-box3d-to-your-own-project) ·
[Platform status](#platform-status) ·
[Building](#building) ·
[Troubleshooting](#if-something-goes-wrong)

## Features

- **Near-complete API parity with upstream Box3D** across 24 documented
  classes: worlds; static/kinematic/dynamic bodies;
  box/sphere/capsule/cylinder/cone/convex-hull/triangle-mesh/height-field
  colliders; eleven joints (hinge, slider, distance, ball, fixed, motor, wheel,
  parallel, filter, motion lock, mover); contact and sensor events;
  ray/shape/overlap queries; two character controllers (a kinematic mover
  and a fully dynamic one); continuous collision; recording
  and replay; and live solver tuning. The gaps are deliberate and documented:
  upstream's external task-system hooks stay unbound for thread-safety, and
  the raw solver callbacks ship as the `Box3DContactRules` data table instead
  of script callbacks.
- **Feels native in the editor.** Every class carries in-editor documentation
  (F1 answers for the binding the way it does for a built-in node), and
  colliders and joints draw editor gizmos: a hinge shows its axis and limit
  arc before you ever press play.
- **Prebuilt addons for Windows and Linux.** The Windows package carries the
  x86_64 debug and release DLLs; the Linux package carries the x86_64 debug and
  release `.so` libraries. Both include the manifest, icons and licenses. Unzip
  next to your `project.godot` and restart Redot. The debug library is what the
  editor loads; exported games use the release library.
- **A 100-sample demo**: stacks, ragdolls, drivable vehicles, both character
  controllers, joints, queries, determinism showcases and toys, organised by
  category, with a physics-engine selector that reruns any sample on Godot
  Physics or Jolt for side-by-side comparison.
- **Buildable from source.** One SCons build produces the GDExtension; no
  prebuilt engine binary is required.

## New in 0.7.0 (upstream binding)

The 0.2.0 Redot release packages upstream `box3d-godot` 0.7.0; these are the
upstream changes it brings.

- **Old recordings no longer load.** Upstream bumped the snapshot and
  recording formats when it removed per-body motion locks, so `.b3rec` files
  made with 0.6.0 or earlier are refused. Record them again. This is why the
  version jumps to 0.7.0.
- **Upstream synced** to c49bcc6: the dynamic mover, motion locks as a
  joint, mover/pogo/tire joints, ghost-collision reduction on meshes, the
  pull-model task API, vehicle tech and many fixes.
- **`Box3DDynamicCharacter`**, upstream's new character controller: a real
  dynamic capsule body that walks on a pogo spring, so it climbs steps,
  rides platforms, gets pushed and pushes back. Set `move_input`, call
  `jump()`.
- **New joints:** `Box3DMotionLockJoint` (lock a body to the world or another
  body along chosen axes, including 2D motion) and `Box3DMoverJoint` (drive a
  body to a target velocity with a force cap).
- **Body locks changed underneath.** `lock_linear_*` / `lock_angular_*` keep
  working, but Box3D now implements them as fixed rotation plus a motion lock
  joint. Linear locks now hold a position (the old ones only stopped
  velocity), and locking exactly one rotation axis is no longer supported
  (it warns and is ignored).
- `Box3DHingeJoint.max_spring_torque` now uses Box3D's own spring cap
  instead of a hidden helper joint.
- `Box3DCollision.collide_triangle_and_hull()` ignores `triangle_flags`
  (upstream dropped them).
- **14 new samples:** Dynamic Mover (upstream's full playground for the new
  character), Raycast Vehicle, Motion Lock Joint, Locked Joints, Far Motion
  Lock, Translation Locked Platform, Spherical Motor Frame, Bollard Twist
  Spring, Hinge Joint Motors, Bricard Linkage, Turning Platform, Rolling
  Deck, Bullet Thin Plate and Wedged Sphere. The demo now has 100 samples.
- **Smoother motion on fast screens.** Labels, wheels, ropes and debug lines
  in the demo no longer trail a ghost behind the bodies they follow on
  120 Hz+ displays, and the demo's physics jitter fix is off as Redot
  advises with interpolation. `Box3DWorld` now warns in the Scene dock when a
  project's settings would make bodies judder, and the addon README explains
  the fix for your own followers.

## Demo

**Play in the browser:** https://aluran.itch.io/box3d-redot

**Native demo:** [v0.2.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.2.0) (Windows demo, Linux demo project, Windows/Linux addons, Web ZIP).

The demo is a Redot project. Open `redot/demo/project.godot` in Redot 26.3
or 26.4, let it import once, and press **F5**. It opens on the first sample; the
**Samples** button in the top bar drops down the full list, grouped by category
and marking the sample you are on.

The controls worth knowing straight away:

- **Left-click and drag** grabs a body at the exact point you clicked and lets
  you throw it. While holding one, the **scroll wheel** reels it closer or
  pushes it further away.
- **Hold right mouse** to fly the camera with **W A S D**, plus **Q** and **E**
  for down and up, and **Shift** to move faster.
- **Hold F** to charge a shot and release to fire a ball from the camera. The
  longer you hold, the harder it goes. The **Shot** selector in the top bar
  swaps the ball for a fused bomb or a ragdoll.
- The **Settings** button opens a panel on the right: solver tuning, debug
  draw, the recorder, and an engine selector that reruns the same sample on
  **Godot Physics** or **Jolt**, which is the quickest way to see what the
  binding is actually doing.

The demo runs natively on Windows x86_64 and Linux x86_64, and in the browser
through the threaded Web build. Android and macOS builds from the original
binding are not part of this release.

## Getting started

Never used a GDExtension before? This walks the whole way, from nothing
installed to a crate falling onto a floor. **You do not need a compiler.** The
extension is a small prebuilt library that you download and drop into a folder.
Building it yourself is optional and covered in [Building](#building).

> [!TIP]
> **Just want to run the demo?** Download the native build for your platform
> from the [v0.2.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.2.0):
> `box3d-windows-demo.zip` (`Demo.exe`) or `box3d-linux-demo.zip` (a Redot
> project). You can also play the Web demo at
> <https://aluran.itch.io/box3d-redot>. If you want to open the project source
> instead, install Redot 26.3 or 26.4, clone this repository, download
> `box3d-windows-addon.zip` or `box3d-linux-addon.zip` from the same release,
> unzip it into `redot/demo/`, open `redot/demo/project.godot`, and press play.

The short version with the repository: install Redot 26.3 or 26.4, get this
repository, download `box3d-windows-addon.zip` or `box3d-linux-addon.zip` from
the [v0.2.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.2.0)
and unzip it into `redot/demo/`, open `redot/demo/project.godot`, press play.
The long version:

<details>
<summary><b>Step 1: install Redot 26.3 or 26.4</b></summary>

Download it from [redotengine.org/download](https://redotengine.org/download).
Redot is a single executable with no installer: unzip it and run it. The
standard build is the default; the Mono editor is validated functionally (see
[Platform status](#platform-status)).

**The version matters.** The extension declares
`compatibility_minimum = "26.3"`, so Redot 26.3 and newer satisfy the minimum.
This port is validated with Redot 26.3 stable (Web) and 26.4 alpha (desktop).
</details>

<details>
<summary><b>Step 2: get this repository</b></summary>

Either clone it with the binding submodule:

```sh
git clone --recursive https://github.com/AluranDev/box3d-redot
```

or, if you do not use git, open the
[repository page](https://github.com/AluranDev/box3d-redot), click the green
**Code** button and choose **Download ZIP**, then unzip it somewhere.
</details>

<details>
<summary><b>Step 3: download the addon zip</b></summary>

Download `box3d-windows-addon.zip` on Windows or `box3d-linux-addon.zip` on
Linux from the
[v0.2.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.2.0).
Each file holds that platform's x86_64 debug and release libraries.
</details>

<details>
<summary><b>Step 4: unzip it into the demo</b></summary>

Unzip the file into this folder inside the repository:

```
box3d-redot/redot/demo/
```

so that the result is `redot/demo/addons/box3d/`. That folder already exists
in the repository with the manifest (`box3d.gdextension`) and the icons; the
zip adds the `bin/` folder with the libraries. Do not rename anything: the
manifest names each library character for character.

When you are done the folder looks like this:

```
redot/demo/addons/box3d/
  box3d.gdextension
  LICENSE
  README.md
  bin/
    # Windows package:
    libbox3d_redot.windows.template_debug.x86_64.dll
    libbox3d_redot.windows.template_release.x86_64.dll
    # Linux package:
    libbox3d_redot.linux.template_debug.x86_64.so
    libbox3d_redot.linux.template_release.x86_64.so
  icons/
```

**Why two libraries?** The `template_debug` one is what the Redot editor itself
loads, so it is the one you need to press play. The `template_release` one is
used when you export a finished game. They are `.dll` files on Windows and
`.so` files on Linux.
</details>

<details>
<summary><b>Step 5: open the project and press play</b></summary>

Start Redot. On the Project Manager screen click **Import**, browse to
`box3d-redot/redot/demo/project.godot`, and open it. Redot will import the
assets once, which takes a moment the first time.

Hit **F5** (or the play button, top right). The demo opens on its first sample.
</details>

## Add Box3D to your own project

Once the demo runs, using the extension in a project of your own is three
steps.

**1. Unzip the addon zip next to your `project.godot`**, so that your project
contains `addons/box3d/`. Download `box3d-windows-addon.zip` (or
`box3d-linux-addon.zip`) from the
[v0.2.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.2.0).
(Or copy `redot/demo/addons/box3d/` from the repository, which is the same
folder.) The manifest's paths are relative to `res://addons/box3d/`, so the
folder must keep that name and nothing needs editing.

This release ships:

| Box3D for Redot | Redot |
| --- | --- |
| 0.2.0 (binding 0.7.0) | 26.3 stable (Web) / 26.4 alpha (`compatibility_minimum = "26.3"`) |

**2. Restart Redot.** Extensions are loaded at startup, so a project that was
already open will not see a newly added one until you close and reopen it.

**3. Check that it worked.** Add a new node and type `Box3DWorld` into the
search box. If it appears, the extension is loaded. If it does not, see the
troubleshooting table below.

Now make something fall. Create a `Node3D`, attach this script, and press play:

```gdscript
extends Node3D

func _ready() -> void:
    # Everything physical has to live under a Box3DWorld.
    var world := Box3DWorld.new()
    add_child(world)

    var ground := Box3DBody.new()
    ground.body_type = Box3DBody.STATIC   # static bodies never move
    ground.box_size = Vector3(20, 1, 20)
    ground.position = Vector3(0, -0.5, 0)
    ground.auto_visual = true             # give it a mesh so you can see it
    world.add_child(ground)

    var crate := Box3DBody.new()          # dynamic is the default
    crate.position = Vector3(0, 5, 0)
    crate.auto_visual = true
    world.add_child(crate)
```

You will need a `Camera3D` pointed at the origin to see it, and a light such as
a `DirectionalLight3D` so the shapes are not flat black. `auto_visual` is a
convenience that generates a mesh matching the collider, which is handy while
learning; for real work you add your own `MeshInstance3D` children.

From here, [`redot/README.md`](redot/README.md) documents every node, property
and joint.

## Platform status

| Target | Status |
| --- | --- |
| Windows x86_64, standard | **Validated**; the demo is release-only |
| Windows x86_64, Mono editor | **Loads**; validated for 0.1.0, 0.2.0 suite rerun pending; known `EditorSettings` import diagnostic |
| Windows x86_64, debug export | Deferred (no debug export template shipped) |
| Linux x86_64 | Build and package validated; in-engine test suite pending |
| Web (threaded) | **Validated on Redot 26.3 stable** with the dlink web template; itch.io provides COOP/COEP |
| macOS, Android | Deferred |

The debug library is included in the addon and is used by the editor. A
standalone debug **export** template is not shipped (Windows debug export is
deferred); Mono status is above.

0.2.0 validation: **1050/1050 feature checks** and **100/100 samples** pass on
Redot 26.4 alpha standard (Windows x86_64). The Linux packages were built and
package-inspected on Ubuntu 24.04; the Web demo was exported with Redot 26.3
stable and its dlink template. The Linux in-engine suites are still pending.

## Mono

The native GDExtension loads in the Redot Mono editor. The 0.1.0 release was
validated on Redot 26.4 alpha Mono `26.4.alpha.mono.gh.9ad6bae57`: 1017/1017
feature checks and 86/86 samples, with both the debug and the release DLL.
The 0.2.0 suites have not been rerun under Mono yet; they pass in the standard
editor. Import still emits an editor-level `EditorSettings` diagnostic, which
does not fail the Box3D suites.

## Building

No build output is tracked. The demo's libraries live in
`demo/addons/box3d/bin/`; if that folder is empty, build them as below.

You need Python 3, SCons, MSVC (Visual Studio Build Tools), and the
`redot-cpp` submodule (checked out at `redot-cpp/`). A plain clone will not
build, so clone with submodules:

```sh
git clone --recurse-submodules https://github.com/AluranDev/box3d-redot
# or, in a clone you already have:
git submodule update --init
```

### Windows

When SCons is installed through pip it is often not on `PATH`; running it
through Python always works:

```sh
cd redot
py -3 -m SCons platform=windows arch=x86_64 target=template_debug
py -3 -m SCons platform=windows arch=x86_64 target=template_release
```

The libraries are written to `demo/addons/box3d/bin/`. Open `demo/` in Redot
26.3 or 26.4 and press play.

To use it in your own project, copy the whole `demo/addons/box3d/` folder into
your project's `addons/` folder. The manifest's paths are relative to
`res://addons/box3d/`, so nothing needs editing.

### Linux

Install the toolchain and SCons:

```sh
sudo apt install build-essential scons git
```

Build both targets from `redot/`:

```sh
cd redot
scons platform=linux arch=x86_64 target=template_debug
scons platform=linux arch=x86_64 target=template_release
```

The Linux libraries are written to `demo/addons/box3d/bin/` as
`libbox3d_redot.linux.template_debug.x86_64.so` and
`libbox3d_redot.linux.template_release.x86_64.so`. The Linux package workflow
is `.github/workflows/redot-linux-package.yml`.

### Web

Install Emscripten 4.0.11, then build the threaded release side module:

```sh
cd redot
scons platform=web threads=yes target=template_release
```

The output is
`demo/addons/box3d/bin/libbox3d_redot.web.template_release.wasm32.wasm`. Export
the demo with the **Web Threaded** preset. The exported page requires COOP/COEP
headers for `SharedArrayBuffer`; itch.io's HTML5 host provides them.

The stock `web_release.zip` template is built **without** GDExtension support.
The official export templates pack also ships dlink-enabled web templates; use
`web_dlink_release.zip` (threaded) or `web_dlink_nothreads_release.zip`
(non-threaded) as the preset's **Custom Template → Release**. Without a dlink
template, the exported game stops with `GDExtension libraries are not supported
by this engine version` even though the preset has Extensions Support enabled.

The editor that writes `index.pck` and the web template must be the same engine
version: a 26.4 pack is refused by a 26.3 engine. The validated combination is
the 26.3 editor plus the 26.3 `web_dlink_release.zip` (or 26.4 with the 26.4
dlink template). Some 26.3 editor builds crash on exit after the export
finishes; the exported files are complete.

If you need a template for a build that did not ship one, compile it from the
matching Redot source:

```sh
scons platform=web target=template_release threads=yes dlink_enabled=yes
```

The output is `bin/redot.web.template_release.wasm32.zip`.

## If something goes wrong

| What you see | What it usually means |
| --- | --- |
| `Box3DWorld` is not in the node list | The addon is missing, in the wrong folder, or renamed. The folder must be `addons/box3d/` next to `project.godot`, with `box3d.gdextension` and `bin/` inside it. Restart Redot after adding it. |
| An error about the extension needing a newer version | The addon declares `compatibility_minimum = "26.3"`. Update to Redot 26.3 or newer; this port is validated with 26.3 stable and 26.4 alpha. |
| It works in the editor but the exported game crashes on start | The `template_release` library is missing. Export uses that one, the editor uses `template_debug`. |
| Redot loads but every sample is empty | The project was opened before the library was added. Close the project and reopen it. |
| A downloaded Windows binary is flagged by antivirus | Expected for unsigned Windows binaries. Build it locally if that is a concern. |
| `GDExtension libraries are not supported by this engine version` in the browser build | The export used the stock `web_release.zip` template, which has no dlink. Point the Web preset's Custom Template → Release at `web_dlink_release.zip` from the export templates pack (or build one with `dlink_enabled=yes`) and re-export. |
| The Mono editor reports assembly or `EditorSettings` diagnostics | Known Mono editor diagnostic; the Box3D suites still pass. |

## Credits and license

- Box3D: Erin Catto and contributors.
- Original GDExtension binding: Stink-O
  ([`box3d-godot`](https://github.com/Stink-O/box3d-godot)).
- Redot port: AluranDev and contributors.

MIT licensed. See [LICENSE](LICENSE) and the notices under
`tools/redot-port/package/licenses/`.

## Upstream Box3D

The upstream engine is at [erincatto/box3d](https://github.com/erincatto/box3d).
This repository keeps the upstream C sources unchanged and adds the Redot
binding. The upstream Box3D README is the reference for the C API and the
native samples.
