<h1 align="center">Draw Vector Graphics</h1>

<p align="center">Draw original and source-based vector artwork with layers organized for the next editor.</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-97CA00?style=flat" alt="MIT license" /></a>
  <a href="#current-capabilities"><img src="https://img.shields.io/badge/vector-drawing-FE7D37?style=flat" alt="Vector drawing" /></a>
  <a href="draw-vector-graphics/SKILL.md"><img src="https://img.shields.io/badge/AI%20agent-skill-007EC6?style=flat" alt="AI agent skill" /></a>
  <a href="https://sailrain.github.io/"><img src="https://img.shields.io/badge/A%20SailRain-work-00897B?style=flat" alt="A SailRain work" /></a>
</p>

<p align="center">
  <a href="examples/dawnford-arms.svg">
    <img src="examples/dawnford-arms.svg" width="560" alt="A stag and a heron flank a teal shield bearing a golden water gate above three silver waves." />
  </a>
  <br />
  <em>The Arms of Dawnford</em> · Drawn with this skill in nine editable Inkscape layers.
</p>

---

## Current capabilities

Draw original compositions from text, redraw a specified image, reconstruct a dated design from multiple sources, or follow a modern construction specification. The agent chooses the method and groups objects by what an editor may want to select, hide, recolor, or replace. A comparison or identification request can be answered directly in the conversation.

The default deliverable is **one layered Inkscape SVG per drawing**, both the finished graphic and the editable master. The skill includes document-level Short title or Image title metadata only when you explicitly request that field. Request additional exports or versions explicitly. Sources, version choices, design assumptions, and remaining uncertainties accompany the drawing in the reply.

## Installation

For a project-local Codex installation, run these commands from the root of this checkout. Replace `project_dir` with the path to the project where you want to use the skill.

```sh
project_dir="/absolute/path/to/your/project"
mkdir -p "$project_dir/.agents/skills"
cp -R draw-vector-graphics "$project_dir/.agents/skills/"
cp LICENSE "$project_dir/.agents/skills/draw-vector-graphics/"
```

Start a Codex session in that project and invoke the skill by name. For another agent that reads skill instructions directly, use the installed `draw-vector-graphics/SKILL.md` as the entry point. Use an SVG renderer for visual checks and a graphical vector editor such as Inkscape for layer and object checks. The optional [source checker](draw-vector-graphics/scripts/check_svg.py) uses Python 3 and its standard library.

## Example

```text
Use $draw-vector-graphics to draw a circular emblem for a riverside trail.
Include a single-arch bridge, a river, and two willow leaves. It should
read clearly at a small size. We may replace the bridge later. For print.
```

The deliverable is one editable SVG with a replaceable bridge. The print use informs the physical size and detail of that master.

## Trial drawings

| Master | What to inspect |
| --- | --- |
| [Riverwalk emblem](examples/riverwalk.svg) | Check the single opening at a small size, then hide the whole bridge. |
| [Czech state flag](examples/czech-state-flag.svg) | Hide the hoist wedge, then select a single band inside the field. |
| [Bellflower border](examples/bellflower-border.svg) | Edit the first repeat unit and see its two linked neighbors follow. |
| [Arms of Dawnford](examples/dawnford-arms.svg) | Explore an original civic coat of arms. Hide either supporter, recolor one star inside the shield, or edit the motto along its scroll. |

The emblem and floral border are original compositions. The flag uses the Czech state's adopted half-length wedge and 2:3 height-to-length ratio. Its screen colors follow the September 20, 2011 Commons rendering. The geometry was constructed from the description. [Czech government flag history](https://vlada.gov.cz/en/clenove-vlady/historie-minulych-vlad/historie-statni-vlajky/the-czech-republics-national-flag-19198) · [Color and rendering reference](https://commons.wikimedia.org/wiki/File:Flag_of_the_Czech_Republic.svg)

The [Sodacan case notes](draw-vector-graphics/references/case-studies.md) distinguish artist testimony, observations from particular files, and recommendations for new masters.

## License

Copyright (c) 2026 Pierson Bian. Distributed under the [MIT License](LICENSE).
