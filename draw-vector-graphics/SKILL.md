---
name: draw-vector-graphics
description: Draw an original, editable vector graphic from a written brief, redraw a particular image or object, reconstruct a historical design, or reproduce a modern specification. Use for emblems, flags, ornaments, repeating motifs, and other vector artwork, including requests to identify or compare versions.
---

# Draw Vector Graphics

## Decide what the user needs

Read the request and available material for the subject, purpose, date or version, proportions, intended display size, wording, required counts, connections, and freedom of design. A sketch, photograph, scan, or source collection can inform a drawing. A sufficiently clear written request is enough to start one. Make reasonable design choices yourself. Ask one focused question only when the available evidence leaves a consequential ambiguity. For identification, research, or comparison alone, give the findings in the reply.

For a drawing request, create the artwork and inspect the saved file. Choose or combine the following methods as the subject requires.

- **Original design.** Compose from the stated goal. Establish hierarchy, silhouette, negative space, and a palette that works at the intended size. Count required elements and trace each specified connection in the finished image.
- **Redraw a particular source.** Identify the exact plate, object, or image revision. Preserve its proportions, edge shapes, spacing, overlaps, and meaningful irregularities. Distinguish perspective, glare, paper texture, and print screens from the design. Retain physical wear when the requested subject is that particular artifact.
- **Historical reconstruction.** Match dated evidence to each component. A contemporary plate can establish contour, a surviving object can establish color, and a formal description can settle an obscured charge. Resolve conflicts against the requested date and purpose. State which details remain inferred or unknown.
- **Modern specification.** Confirm the institution, application, and edition. Look first for an applicable official master or construction sheet. Verify, organize, or convert an authorized source master when appropriate. Preserve specified proportions, clear space, lettering, and colors. Distinguish documented colors from screen approximations.

For historical and heraldic work, consult the [illustrated-work case notes](references/case-studies.md) when the question concerns evidence, version selection, or component boundaries. For any direct asset or path reuse, check the license of that exact file and revision, retain required attribution and terms, and identify what changed. The original designer, vector artist, and later reviser may be different people.

## Construct the drawing

Set the page and viewBox for the chosen proportions and intended use. Block in the silhouette, openings, counts, orientation, pose, junctions, and occlusion before drawing internal lines or ornament. Use editable primitives for regular geometry. Shape free contours with Béziers, placing nodes at meaningful turns and curvature changes. Fit outline, fill, and relief to the subject. Inspect any automatic trace for joined elements, fragments, accidental holes, and excess nodes.

Mirror, rotate, or reuse only geometrically equivalent parts. Draw distinct supporters separately. For a continuous ornament, find the smallest unit that preserves the rhythm, plan its translation and how its edges meet, and keep the unit accessible for editing.

## Organize the master for the next editor

Decide what someone will want to hide, move, recolor, or replace as a unit. Make those major parts named SVG groups in paint order. Declare the Inkscape namespace on the root and mark a panel layer like this:

```xml
<svg xmlns="http://www.w3.org/2000/svg"
     xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" viewBox="0 0 120 80">
  <g id="bridge" inkscape:groupmode="layer" inkscape:label="Bridge">
    <!-- Place the editable bridge geometry here. -->
  </g>
</svg>
```

Use readable IDs for key parts and concise layer labels. Within each layer, group subordinate features by meaning and leave local edits selectable. A bridge and two leaves keep their own identities even when they share a fill. A flag field can contain separate band and border objects while a badge moves as a whole. If another component passes between two parts of one object, identify its back and front groups by name. Use linked instances for intentional shared edits and independent geometry for details that can vary. Preserve names, ownership, editable objects, and edit scope through any optimization or export.

## Inspect, edit, and deliver

1. Open the saved SVG and render it at its intended display size and enlarged. Check silhouettes, openings, clearances, text, overlaps, transparency, and page edges. For a redraw, align the render with the designated source. For a reconstruction, audit the distinguishing parts against dated evidence. For a repeat, join at least three units and inspect both seams.
2. On a disposable copy, reopen in a graphical vector editor. Use its Layers panel to locate and hide an entire component. Enter a different component, select one local shape, and change its fill. Save and reopen the copy. Compare the visible change with the intended scope, including any linked instances. Inkscape can write a new fill into inline CSS while retaining the old presentation attribute. Check the rendered color or computed style. If the editor is unavailable, report exactly which operations remain untested. A source edit, XML parser, or command-line render can verify different properties.
3. Check the viewBox, internal references, independent rendering, and editable vector content. Run the bundled `scripts/check_svg.py` with Python 3 if available. Inspect the actual render for fit and clipping, and the object tree for a raster standing in for the artwork. For a Commons destination, check the target renderer's handling of fonts, references, and unsupported features. [Commons SVG guidance](https://commons.wikimedia.org/wiki/Help:SVG)
4. **Default delivery.** Deliver exactly one layered Inkscape SVG (`.svg`) per drawing. That file is both the finished artwork and the editable master. Export plain SVG, PDF, PNG, another format, or another version only when explicitly requested in this task. “For print” informs page dimensions and detail. Keep QA renders, overlays, and edit copies separate. Check the actual delivery file list before handing it over. In the reply, identify the sources, version, design assumptions, uncertainties, and checks actually performed.
5. By default, omit the document-level Short title and Image title metadata from generated SVGs. Write either field only when the user explicitly requests it. Use a direct child of the root `<svg>` for each requested field (`<title>` for Short title, `<desc>` for Image title). Omit unrequested elements entirely and avoid duplicating these fields in `<metadata>`. Preserve layer names and visible lettering, including mottos. Verify that any `aria-labelledby` and `aria-describedby` references resolve to existing IDs.
