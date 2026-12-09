<p align="center">
  <img alt="Box3D for Redot" width="600" src="redot/branding/box3d-redot-logo-dark.png">
</p>

# Box3D for Redot

**Current release:** [0.1.0](https://github.com/AluranDev/box3d-redot/releases/tag/v0.1.0) — the first public Redot release; it tracks `box3d-godot` 0.6.0.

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
> production dependency. The current delivery targets Windows x86_64
> (release-only) and Linux x86_64 (addon build); the demo is also exported for
> threaded Web. Android and macOS are not included.

**[Box3D](https://github.com/erincatto/box3d)**, Erin Catto's 3D rigid-body
physics engine, embedded in **[Redot 26.3+](https://redotengine.org)** as a
GDExtension: drop in a `Box3DWorld`, add `Box3DBody` nodes, and simulate.

<p align="center">
  <img alt="Redot 26.3+" src="https://img.shields.io/badge/Redot-26.3%2B-ff3b0a">
  <img alt="Windows x86_64" src="https://img.shields.io/badge/platform-Windows%20x86__64-0078d4">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-blue"></a>
</p>

This repository keeps the upstream Box3D engine unchanged and ports the
original binding to Redot. Everything Redot-specific lives in
**[`redot/`](redot/)**; the upstream engine sources remain unchanged so the
fork stays easy to sync with upstream.

**Contents:** [Features](#features) ·
[New in 0.6.0](#new-in-060-upstream-binding) ·
[Demo](#demo) ·
[Getting started](#getting-started) ·
[Your own project](#add-box3d-to-your-own-project) ·
[Platform status](#platform-status) ·
[Building](#building) ·
[Troubleshooting](#if-something-goes-wrong)

## Features

- **Near-complete API parity with upstream Box3D** across 21 documented
  classes: worlds; static/kinematic/dynamic bodies;
  box/sphere/capsule/cylinder/cone/convex-hull/triangle-mesh/height-field
  colliders; nine joints (hinge, slider, distance, ball, fixed, motor, wheel,
  parallel, filter); contact and sensor events; ray/shape/overlap queries; a
  character controller with spring suspension; continuous collision; recording
  and replay; and live solver tuning. The gaps are deliberate and documented:
  upstream's external task-system hooks stay unbound for thread-safety, and
  the raw solver callbacks ship as the `Box3DContactRules` data table instead
  of script callbacks.
- **Feels native in the editor.** Every class carries in-editor documentation
  (F1 answers for the binding the way it does for a built-in node), and
  colliders and joints draw editor gizmos: a hinge shows its axis and limit
  arc before you ever press play.
- **One addon package.** `addons/box3d/` contains the Windows x86_64 debug and
  release libraries; the Linux package adds Linux x86_64 libraries, icons and
  licenses. Unzip it next to your `project.godot` and restart Redot. The debug
  library is what the editor loads; exported games use the release library.
- **An 86-sample demo**: stacks, a ragdoll, a drivable car, joints, queries,
  determinism showcases and toys, organised by category, with a physics-engine
  selector that reruns any sample on Redot Physics or Jolt for side-by-side
  comparison.
- **Buildable from source.** One SCons build produces the GDExtension; no
  prebuilt engine binary is required.

## New in 0.6.0 (upstream binding)

The 0.1.0 Redot release packages upstream `box3d-godot` 0.6.0; these are the
upstream changes it brings.

- **Old recordings no longer load.** Upstream added a world setting to the
  snapshot and recording formats, so `.b3rec` files made with 0.5.0 or earlier
  are refused. Record them again. This is why the version jumps to 0.6.0.
- **Upstream synced** through Erin's solver and joint rework, contact manifold
  fixes, and gyroscopic torque that is now skipped on near-spherical bodies.
  The new `Box3DWorld.isotropic_inertia_tolerance` (default 0.2) sets how close
  to a sphere a body must be for that.
- **New bindings:**
  - `Box3DBody`: `safety_factor`, `start_asleep`, `get_min_extent()` /
    `get_max_extent()`, `cast_shape()` / `overlaps_shape()` with any proxy
    plus `max_fraction` and `can_encroach`, `collide_mover()` and
    `time_of_impact_mover()`.
  - `Box3DWorld`: `collide_mover()` and `get_move_events()`.
  - `Box3DCollision`: `solve_planes()` and `clip_vector()`, the character
    plane solver on its own.
  - `Box3DJoint.is_awake()` and `Box3DCollisionShape.get_contacts()`.
- **`step(0)` now runs collision and events without solving**, as upstream
  defines a zero time step. Negative, NaN and infinite steps are refused
  instead of corrupting body positions.
- **14 new samples:** Safety Factor, Spinning Capsule, Body Cast, Capsule
  Plane, Mover Overlap, Breakable Joints, Card House, Arch, Ragdoll Pile,
  Lock Mixing, Fixed Rotation, Rolling Resistance, Body Move Events and Rope
  Bridge. Character Controller gains upstream's falling plate and tree.
- **A refreshed demo:** a grid floor that runs to the horizon, a new UI theme,
  Settings split into Sample, Physics, View and Tools tabs, and Rec / Replay on
  the top bar (F2 and F3).
- Fixes: the length scale project setting now shows without Advanced
  Settings, and switching Compare Engines to Jolt or Redot Physics no longer
  logs a script error on most samples.

## Demo

**Play in the browser:** https://aluran.itch.io/box3d-redot

**Native demo:** [v0.1.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.1.0) (Windows demo, Windows/Linux addons, Web ZIP).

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
  **Redot Physics** or **Jolt**, which is the quickest way to see what the
  binding is actually doing.

The demo runs on Windows x86_64, Linux (addon/project) and threaded Web.
Android and macOS builds from the original binding are not part of this
release.

## Getting started

Never used a GDExtension before? This walks the whole way, from nothing
installed to a crate falling onto a floor. **You do not need a compiler.** The
extension is a small prebuilt library that you download and drop into a folder.
Building it yourself is optional and covered in [Building](#building).

> [!TIP]
> **Just want to run the demo?** Download `box3d-windows-demo.zip` from the
> [v0.1.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.1.0),
> unzip it and run `Demo.exe`. If you want the project source instead, install
> Redot 26.3 or 26.4, clone this repository, download
> `box3d-windows-addon.zip` from the same release, unzip it into `redot/demo/`,
> open `redot/demo/project.godot`, and press play.

The short version with the repository: install Redot 26.3 or 26.4, get this
repository, download `box3d-windows-addon.zip` from the
[v0.1.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.1.0)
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

Download `box3d-windows-addon.zip` from the
[v0.1.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.1.0).
That one file holds the Windows x86_64 debug and release libraries.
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
    libbox3d_redot.windows.template_debug.x86_64.dll
    libbox3d_redot.windows.template_release.x86_64.dll
  icons/
```

**Why two DLLs?** The `template_debug` one is what the Redot editor itself
loads, so it is the one you need to press play. The `template_release` one is
used when you export a finished game.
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
[v0.1.0 release](https://github.com/AluranDev/box3d-redot/releases/tag/v0.1.0).
(Or copy `redot/demo/addons/box3d/` from the repository, which is the same
folder.) The manifest's paths are relative to `res://addons/box3d/`, so the
folder must keep that name and nothing needs editing.

This release ships:

| Box3D for Redot | Redot |
| --- | --- |
| 0.1.0 (binding 0.6.0) | 26.3 stable (Web) / 26.4 alpha (`compatibility_minimum = "26.3"`) |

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
| Windows x86_64, standard | **Validated**; release-only distribution |
| Windows x86_64, Mono editor | **Validated**: 1017/86 with debug and release DLL; known `EditorSettings` import diagnostic |
| Windows x86_64, debug export | Deferred (no debug export template shipped) |
| Linux x86_64 | Build and package validated; editor/export validation pending |
| Web (threaded) | **Validated on Redot 26.3 stable** with the dlink web template; itch.io provides COOP/COEP |
| macOS, Android | Deferred |

The debug DLL is included in the addon and is used by the editor. What is not
shipped is a standalone debug **export** (the engine `template_debug` binary).
Debug export remains a follow-up; the Mono editor validation is included above.

## Mono

The native GDExtension loads in the Redot Mono editor. Validation on Redot
26.4 alpha Mono `26.4.alpha.mono.gh.9ad6bae57`:

- `features`: 1017/1017 PASS.
- `samples`: 86/86 PASS.
- Same counts with the debug DLL and with the release DLL forced as the
  editor library.
- Import succeeds, but the Mono editor emits an `EditorSettings` diagnostic
  during import. It is editor-level and does not fail the Box3D suites.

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
| A downloaded `.dll` is flagged by antivirus | Expected for unsigned binaries. Build it locally if that is a concern. |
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
