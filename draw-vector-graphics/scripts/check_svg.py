"""Check the structure of a standalone layered SVG master (Python 3, standard library)."""

import argparse
from collections import Counter
from pathlib import Path
import math
import re
import sys
import xml.etree.ElementTree as ET


SVG = "{http://www.w3.org/2000/svg}"
INK = "{http://www.inkscape.org/namespaces/inkscape}"
XLINK = "{http://www.w3.org/1999/xlink}"
SHAPES = {SVG + tag for tag in ("path", "rect", "circle", "ellipse", "line",
                                  "polyline", "polygon", "text")}
DEFINITIONS = {SVG + tag for tag in ("defs", "clipPath", "mask", "marker", "pattern", "symbol")}
URL = re.compile(r"""url\(\s*(['"]?)(.*?)\1\s*\)""", re.IGNORECASE)


def has_vector(element, objects, visited):
    """Follow local instances, including symbols. Skip unused definitions."""
    if element in visited:
        return False
    visited.add(element)
    if element.tag in SHAPES:
        return True
    if element.tag == SVG + "use":
        href = element.get("href", element.get(XLINK + "href", ""))
        target = objects.get(href[1:]) if href.startswith("#") else None
        return target is not None and has_vector(target, objects, visited)
    return any(has_vector(child, objects, visited) for child in element
               if child.tag not in DEFINITIONS)


def inspect(root):
    errors = []
    if root.tag != SVG + "svg":
        return ["Expected an SVG root element in the standard SVG namespace."], []
    try:
        box = [float(n) for n in re.split(r"[\s,]+", root.get("viewBox", "").strip())]
        if len(box) != 4 or not all(map(math.isfinite, box)) or min(box[2:]) <= 0:
            raise ValueError
    except ValueError:
        errors.append("Set a finite, four-number viewBox with positive width and height.")

    ids = Counter(el.get("id") for el in root.iter() if el.get("id"))
    errors.extend(f"Duplicate ID: {key}" for key, count in ids.items() if count > 1)
    layers = [el for el in root.iter() if el.get(INK + "groupmode") == "layer"]
    if not layers:
        errors.append("No Inkscape layers found.")
    for layer in layers:
        if layer.tag != SVG + "g" or not layer.get("id") or not layer.get(INK + "label", "").strip():
            errors.append("Each panel layer needs an SVG group, an ID, and an Inkscape label.")

    objects = {el.get("id"): el for el in root.iter() if el.get("id")}
    visited = set()
    if not any(has_vector(layer, objects, visited) for layer in layers):
        errors.append("No vector shapes, text, or instances found in the layer tree.")
    for el in root.iter():
        # A navigation hyperlink is not an external resource needed for rendering.
        refs = [el.get(k) for k in ("href", XLINK + "href") if el.get(k)
                and (el.tag != SVG + "a" or el.get(k).startswith("#"))]
        values = list(el.attrib.values())
        if el.tag == SVG + "style":
            values.append(el.text or "")
        for value in values:
            refs.extend(m.group(2).strip() for m in URL.finditer(value))
        for ref in refs:
            if ref.startswith("#") and ref[1:] not in ids:
                errors.append(f"Unresolved fragment: {ref}")
            elif not ref.startswith(("#", "data:")):
                errors.append(f"External resource needed: {ref}")
    names = [layer.get(INK + "label", "(unnamed)") for layer in layers]
    return errors, names


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    path = parser.parse_args().svg
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, OSError) as exc:
        print(exc, file=sys.stderr)
        return 1
    errors, layers = inspect(root)
    if errors:
        print("\n".join(dict.fromkeys(errors)), file=sys.stderr)
        return 1
    print("Inkscape layers: " + ", ".join(layers))
    print("Source checks passed. Inspect the render and test object selection in an editor.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
