---
title: The Gunsight
weight: 3
---

# Part 1 - {{< param "title" >}}

Every tank needs a gunsight in the middle of the screen, so you can see where your gun is pointing. Programmers often call this a **crosshair**.

- Add this function **above** `def draw():`

```python
def draw_crosshair():
    screen.draw.line((380, 260), (420, 260), GREEN)
    screen.draw.line((400, 260), (400, 285), GREEN)
    screen.draw.line((380, 340), (420, 340), GREEN)
    screen.draw.line((400, 315), (400, 340), GREEN)
```

- And add `draw_crosshair()` as the last line of `draw()`:

```python
def draw():
    screen.clear()
    screen.draw.line((0, HORIZON), (WIDTH, HORIZON), GREEN)
    draw_mountains()
    draw_crosshair()
```

- Press **Play**.

<img src="/python-battle-tanks/part-1/gunsight.webp" alt="Mountains with a gunsight in the middle of the screen" style="width:400px;"/>

**What's going on?**

- The gunsight is four lines: a "T" shape at the top and an upside-down "T" at the bottom, with a gap in the middle so you can see what you're aiming at.
- The middle of the screen is `(400, 300)`, because the window is 800 wide and 600 tall.

*Can you design your own gunsight? Draw it on squared paper first, then work out the numbers for each line.*
