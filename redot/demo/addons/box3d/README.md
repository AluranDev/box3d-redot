# Box3D for Redot

A Redot GDExtension wrapping [Box3D](https://github.com/erincatto/box3d), Erin
Catto's 3D rigid body physics engine: `Box3DWorld`, `Box3DBody`,
`Box3DCharacterBody`, `Box3DDynamicCharacter`, eleven joint types, recording and
replay, and the query and geometry helpers, all as ordinary nodes.

## Install

1. Unzip so that `addons/box3d/` sits next to your `project.godot`.
2. Start (or restart) Redot. Extensions load at startup.
3. Add a node and search for `Box3DWorld`. If it is listed, you are done.

This release covers **Windows x86_64 and Linux x86_64**; each addon package's
`bin/` contains that platform's debug and release libraries. The Windows demo
is release-only. Requires Redot 26.3+: the addon declares
`compatibility_minimum = "26.3"` and is validated with Redot 26.3 stable (Web)
and `26.4.alpha.gh.9ad6bae5` (desktop). Redot 26.4 is an alpha; 26.3 stable is
the safer target. Mono and other platforms are not certified.

The library the editor loads is the `template_debug` one; exported games use
`template_release`. Both are included for Windows and Linux x86_64.

## Project setting

Box3D's length scale lives in Project Settings under **Physics > Box 3D**
(`physics/box3d/length_units_per_meter`, default `1`; typing `length units`
in the Project Settings filter finds it). It applies to every
world in the game and is read once at startup, so restart the editor after
changing it. Leave it at `1` unless your game is not built in metres.

## Smooth motion on fast screens

Bodies move in physics ticks (60 per second by default). On a 120 Hz or
faster screen, moving bodies look juddery or leave a ghost trail unless
Redot blends them between ticks. Turn on **Project Settings > Physics >
Common > Physics Interpolation** and set **Physics Jitter Fix** in the same
section to `0`. A `Box3DWorld` shows a warning in the Scene dock until both
are set.

With interpolation on, anything you move every frame from `_process` to
follow a body (a name tag, a health bar, a rope mesh, a wheel) must read
where the body is drawn, `body.get_global_transform_interpolated()`, not
`body.global_position`, which is the last physics tick. Also set that
follower's `physics_interpolation_mode` to `Off`, since you already place it
every frame. Otherwise the follower hops behind the body it belongs to.

## Docs, demo, source

- Full node and property reference: https://github.com/AluranDev/box3d-redot/blob/main/redot/README.md
- The demo project you can open: `redot/demo/project.godot` in this repository
- Issues and source: https://github.com/AluranDev/box3d-redot
