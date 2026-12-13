#!/usr/bin/env python3
"""Check data/menu.json and render site/index.html from templates/menu.html."""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SECTIONS = ["Bread", "Pastry", "Drinks"]

raw = (ROOT / "data" / "menu.json").read_text()
items = json.loads(raw)
failures, seen = [], set()
for i, item in enumerate(items):
    line = i + 2
    name = item.get("name", "?")
    if "price" not in item:
        failures.append(f'line {line}: "{name}" has no price')
    elif not 0 < item["price"] <= 50:
        failures.append(f'line {line}: "{name}" price {item["price"]} is outside 0 to 50')
    if item.get("section") not in SECTIONS:
        failures.append(f'line {line}: "{name}" has section {item.get("section")}, allowed {", ".join(SECTIONS)}')
    if name in seen:
        failures.append(f'line {line}: "{name}" is already on the menu')
    seen.add(name)
if failures:
    print("Menu check failed:")
    for f in failures:
        print("- " + f)
    sys.exit(1)

cards = "".join(
    f'<li class="item" data-section="{x["section"]}"><span class="name">{x["name"]}</span>'
    f'<span class="price">${x["price"]:.2f}</span></li>'
    for x in items
)
page = (ROOT / "templates" / "menu.html").read_text().replace("{{ITEMS}}", cards).replace("{{COUNT}}", str(len(items)))
out = ROOT / "site"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(page)
print(f"Built the menu page with {len(items)} items")
