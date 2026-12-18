---
title: Starting Point
weight: 1
---

# Part 2 - {{< param "title" >}}

At this point your code should look like this:

```python
import math
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Battle Tanks"
HORIZON = 300
GREEN = (0, 255, 0)
TURN_SPEED = 0.03

player_angle = 0


# Make a list of 40 random mountain heights
mountains = []
for i in range(40):
    mountains.append(random.randint(10, 70))


def draw_mountains():
    shift = player_angle * 3200 / (2 * math.pi)
    for i in range(40):
        x = (i * 80 - shift) % 3200 - 80
        next_peak = (i + 1) % 40
        start = (x, HORIZON - mountains[i])
        end = (x + 80, HORIZON - mountains[next_peak])
        screen.draw.line(start, end, GREEN)


def draw_crosshair():
    screen.draw.line((380, 260), (420, 260), GREEN)
    screen.draw.line((400, 260), (400, 285), GREEN)
    screen.draw.line((380, 340), (420, 340), GREEN)
    screen.draw.line((400, 315), (400, 340), GREEN)


def draw():
    screen.clear()
    screen.draw.line((0, HORIZON), (WIDTH, HORIZON), GREEN)
    draw_mountains()
    draw_crosshair()


def update():
    global player_angle
    if keyboard.left:
        player_angle -= TURN_SPEED
    if keyboard.right:
        player_angle += TURN_SPEED
```
