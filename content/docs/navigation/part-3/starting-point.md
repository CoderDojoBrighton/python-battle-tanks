---
title: Starting Point
weight: 1
---

# Part 3 - {{< param "title" >}}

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
MOVE_SPEED = 2
SCALE = 400
EYE = 15

player_angle = 0
player_x = 0
player_z = 0


# Make a list of 40 random mountain heights
mountains = []
for i in range(40):
    mountains.append(random.randint(10, 70))

PYRAMID = [
    ((-30, 0, -30), (30, 0, -30)),
    ((30, 0, -30), (30, 0, 30)),
    ((30, 0, 30), (-30, 0, 30)),
    ((-30, 0, 30), (-30, 0, -30)),
    ((-30, 0, -30), (0, 60, 0)),
    ((30, 0, -30), (0, 60, 0)),
    ((30, 0, 30), (0, 60, 0)),
    ((-30, 0, 30), (0, 60, 0)),
]


def distance(x1, z1, x2, z2):
    return math.sqrt((x1 - x2) ** 2 + (z1 - z2) ** 2)


# Scatter 15 pyramids around, but not on top of the player
pyramids = []
while len(pyramids) < 15:
    x = random.randint(-800, 800)
    z = random.randint(-800, 800)
    if distance(x, z, 0, 0) > 100:
        pyramids.append((x, z))


def hit_pyramid(x, z):
    for (px, pz) in pyramids:
        if distance(x, z, px, pz) < 40:
            return True
    return False


def to_screen(x, y, z):
    # How far is the point from the player?
    dx = x - player_x
    dz = z - player_z
    # Turn it round so it's measured from where the player is looking
    s = math.sin(player_angle)
    c = math.cos(player_angle)
    across = dx * c - dz * s
    ahead = dx * s + dz * c
    # Behind us (or too close)? Don't draw it
    if ahead < 5:
        return None
    # Far away things are smaller and closer to the middle
    screen_x = WIDTH / 2 + across * SCALE / ahead
    screen_y = HORIZON - (y - EYE) * SCALE / ahead
    return (screen_x, screen_y)


def place(point, x, z, angle):
    (px, py, pz) = point
    s = math.sin(angle)
    c = math.cos(angle)
    world_x = x + px * c + pz * s
    world_z = z - px * s + pz * c
    return to_screen(world_x, py, world_z)


def draw_model(model, x, z, angle):
    for (start, end) in model:
        a = place(start, x, z, angle)
        b = place(end, x, z, angle)
        if a and b:
            screen.draw.line(a, b, GREEN)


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
    for (x, z) in pyramids:
        draw_model(PYRAMID, x, z, 0)
    draw_crosshair()


def update():
    global player_angle, player_x, player_z
    if keyboard.left:
        player_angle -= TURN_SPEED
    if keyboard.right:
        player_angle += TURN_SPEED
    old_x = player_x
    old_z = player_z
    if keyboard.up:
        player_x += math.sin(player_angle) * MOVE_SPEED
        player_z += math.cos(player_angle) * MOVE_SPEED
    if keyboard.down:
        player_x -= math.sin(player_angle) * MOVE_SPEED
        player_z -= math.cos(player_angle) * MOVE_SPEED
    if hit_pyramid(player_x, player_z):
        player_x = old_x
        player_z = old_z
```
