---
title: Introduction
type: docs
---

# Pygame Zero: Battle Tanks Tutorial

Pygame Zero is a wrapper around Pygame, a popular Python game engine. The advantage of Pygame Zero is that it presents a very simple and streamlined interface, meaning it takes very little work to make complete games.

The features in Pygame Zero are very similar to those found in Scratch, and are designed for programmers with no experience in text-based coding.

<img src="/python-battle-tanks/part-5/super-tank.webp" alt="The finished game: a red Super Tank in the gunsight" style="width:400px;"/>

In this tutorial we'll make **Battle Tanks**, a first-person tank game in the style of the 1980 arcade classics. You sit inside the tank, mountains roll past on the horizon, and an enemy tank hunts you across a battlefield dotted with pyramids. Everything is drawn with green straight lines, and a "magic camera" turns the 3D world into a picture on the screen.

The game is split into five parts:

- **Part 1** - the battlefield: horizon, mountains, a gunsight, and turning the tank
- **Part 2** - the 3D trick: a magic camera, pyramids, and driving around
- **Part 3** - design the enemy tank, make it hunt you, and add radar
- **Part 4** - fire shells, explosions, the enemy fires back, and game over
- **Part 5** - sounds, levels, a high score, and the Super Tank

Most steps end with something to try, so you can press **Play** and watch your game grow.

## Getting set up

See https://codewith.mu/en/download for download links and instructions for installing Mu on your platform.

The Mu installer also installs Pygame and Pygame Zero.

If you have any trouble installing Mu, as a fallback you can download PortaMu from that same page. You don't need a pen drive as the website suggests. PortaMu will simply run anywhere without being installed. Just download and unzip it onto your desktop.

It is not a good idea to run the portable and the fully installed version of Mu on the same system, as they can sometimes interfere with each other and break both installations.

## Launching Mu

The first time you start Mu you might be asked which mode you want to work in. For this project you will be using Pygame Zero. If you already have Mu open in a different mode you can switch using the mode button in the top left.

If you use a different editor instead of Mu, put `import pgzrun` at the very top of your program, and `pgzrun.go()` as the very last line.

## Assets

You don't need to download any pictures or sounds for this game. Everything is drawn by our code using straight lines, just like the original arcade machines, and the sounds are musical notes that Pygame Zero makes for us.

## How Pygame Zero works

Pygame Zero calls two special functions for you, over and over again, about 60 times every second:

- `update()` moves everything a tiny bit
- `draw()` paints the screen

Because this happens so fast, lots of tiny moves look like smooth movement, just like a flip-book.

## How to read the code boxes

Type in everything you see in the code boxes. Python cares about the spaces at the start of each line, so keep the indenting exactly the same. Lines starting with `#` are notes for humans, and the computer ignores them.

Each step says **where** the new code goes. Sometimes a code box shows lines you already have, so you can find your place. When a step says **Change** or **Replace**, edit the code you already have rather than adding a second copy. The **Starting Point** pages are just for checking your code, so you don't need to type them in.

## If something goes wrong

Look at the bottom of Mu. The last line of the red message usually tells you what's wrong, and which line number to look at.

| What you see | What it usually means |
| --- | --- |
| An `UnboundLocalError` that mentions a `local variable` | A variable is missing from the function's `global` line. |
| `NameError: name '...' is not defined` | A spelling mistake, or a capital letter where there shouldn't be one (`Green` instead of `GREEN`). |
| `SyntaxError` in a shape list | A missing bracket or comma in `PYRAMID`, `TANK`, `SUPER_TANK` or `SHELL`. Check the line **before** the one Mu points at. |
| `IndentationError` | Line up the spaces at the start of the line with the lines around it. |
| Nothing moves when you press keys | Click on the game window first, so it gets the key presses. |
| The enemy spins round and round | A typo in the magic `turn = ...` line in `move_enemy()`. |
| Everything is upside down or back to front | A `+` and a `-` swapped in `to_screen()` or `place()`. |

## Tips for grown-ups

Let the kids do the typing while you read out the code. Typos are part of learning, and finding a missing bracket is real programming! Each step has a short **What's going on?** section for you to explain, and something to try where the kids change numbers to see what happens.

Part 2 has some maths (sine and cosine). Kids don't need to understand it to use it. Treat `to_screen()` like a magic camera: give it a spot in the world and it tells you where to draw it on the screen. There's a plain-English explanation for curious grown-ups on The Magic Camera page.

Designing the enemy tank in Part 3 is a great step to do away from the computer, on squared paper.
