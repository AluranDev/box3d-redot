# Box3D for Redot

A Redot GDExtension wrapping [Box3D](https://github.com/erincatto/box3d), Erin
Catto's 3D rigid body physics engine: `Box3DWorld`, `Box3DBody`,
`Box3DCharacterBody`, nine joint types, recording and replay, and the query
and geometry helpers, all as ordinary nodes.

## Install

1. Unzip so that `addons/box3d/` sits next to your `project.godot`.
2. Start (or restart) Redot. Extensions load at startup.
3. Add a node and search for `Box3DWorld`. If it is listed, you are done.

This port certifies **Windows x86_64, release-only**; `bin/` contains the
Windows debug and release libraries. Requires Redot 26.3+: the addon declares
`compatibility_minimum = "26.3"` and is validated with Redot 26.3 stable (Web)
and `26.4.alpha.gh.9ad6bae5` (desktop). Redot 26.4 is an alpha; 26.3 stable is
the safer target. Mono and other platforms are not certified.

The library the editor loads is the `template_debug` one; exported games use
`template_release`. Both are included for Windows x86_64.

## Project setting

Box3D's length scale lives in Project Settings under **Physics > Box 3D**
(`physics/box3d/length_units_per_meter`, default `1`; typing `length units`
in the Project Settings filter finds it). It applies to every
world in the game and is read once at startup, so restart the editor after
changing it. Leave it at `1` unless your game is not built in metres.

## Docs, demo, source

- Full node and property reference: https://github.com/AluranDev/box3d-redot/blob/main/redot/README.md
- The demo project you can open: `redot/demo/project.godot` in this repository
- Issues and source: https://github.com/AluranDev/box3d-redot
