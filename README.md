# juniper-menu

Juniper Street Bakery in Burlington, Vermont keeps its weekly menu in `data/menu.json`. `scripts/build_menu.py` checks the menu and renders `templates/menu.html` into the page customers see, and `scripts/publish.sh` pushes that page to the `gh-pages` branch, which GitHub Pages serves.

Two weeks ago a new pastry went live with no price and the shop spent a Saturday answering "how much is it?". The owners want to look at a change on a staging copy of the menu before it goes live, and they want anyone with write access to be able to ask for that copy by commenting on the pull request. The live page changes only when a pull request is merged.
