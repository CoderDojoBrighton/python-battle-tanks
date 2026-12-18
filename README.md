# Python Battle Tanks

A step-by-step tutorial for building a first-person 3D tank game, in the style of the 1980 arcade classics, in Python using [Pygame Zero](https://pygame-zero.readthedocs.io/) and the [Mu editor](https://codewith.mu/).

The tutorial is published at https://coderdojobrighton.github.io/python-battle-tanks

## What's in this repository

```text
python-battle-tanks/
├── code/tanks.py       # The finished game
├── content/            # The tutorial pages (Markdown, built with Hugo)
├── static/             # Screenshots and the favicon
├── themes/hugo-book/   # The Hugo theme
└── hugo.toml           # Hugo settings
```

## The tutorial

1. **Part 1** - the battlefield: horizon, mountains, a gunsight, and turning the tank
2. **Part 2** - the 3D trick: a magic camera, pyramids, and driving around
3. **Part 3** - design the enemy tank, make it hunt you, and add radar
4. **Part 4** - fire shells, explosions, the enemy fires back, and game over
5. **Part 5** - sounds, levels, a high score, and the Super Tank

## Run the finished game

The game doesn't need any pictures or sounds: everything is drawn with lines, and the sounds are notes made by Pygame Zero's `tone`. Open `code/tanks.py` in Mu, switch to **Pygame Zero** mode and press **Play**.

Without Mu, install Pygame Zero and run it with `pgzrun`:

```bash
pip install pgzero
pgzrun code/tanks.py
```

## Controls

| Key | Action |
| --- | --- |
| Left / Right | Turn |
| Up / Down | Drive forwards / backwards |
| Space | Fire |
| R | Play again after game over |

## Working on the tutorial

The tutorial is built with [Hugo](https://gohugo.io/) and the [hugo-book](https://github.com/alex-shpak/hugo-book) theme. To preview it locally:

```bash
make docs
```

or run `hugo server` and open http://localhost:1313/python-battle-tanks/

Pushing to `main` builds and deploys the site to GitHub Pages using `.github/workflows/hugo.yaml`.
