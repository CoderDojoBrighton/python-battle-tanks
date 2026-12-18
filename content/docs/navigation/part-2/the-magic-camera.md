---
title: The Magic Camera
weight: 2
---

# Part 2 - {{< param "title" >}}

This is the clever bit that makes our game look 3D. Take your time, and have a break when you get to the end of this page.

**The idea.** Our battlefield is a big flat floor. Everything on it has an `x` (how far left or right), a `z` (how far forwards or backwards) and a `y` (how high up). The tank is a spot on that floor too. Our job is to turn "a spot in the world" into "a spot on the screen".

**Two rules make things look 3D:**

1. Things far away look **smaller**.
2. Things far away sit **closer to the horizon**.

## Where the tank is

- Add these lines under `TURN_SPEED = 0.03`

```python
MOVE_SPEED = 2
SCALE = 400
EYE = 15
```

- And add these lines under `player_angle = 0`

```python
player_x = 0
player_z = 0
```

`EYE` is how high your eyes are off the ground inside the tank. `SCALE` is like the zoom on a camera.

## The magic camera

- Add this function **above** `def draw_mountains():`

```python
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
```

You don't need to understand all the maths to use it! Think of `to_screen()` as a magic camera: give it a spot in the world, and it tells you where to draw that spot on the screen. If the spot is behind you, it gives back `None`, which means "don't draw this".

## Draw a pyramid

A 3D shape is just a list of lines, and each line goes from one `(x, y, z)` point to another.

- Add this list under the `mountains.append(...)` loop:

```python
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
```

The first four lines are the square base on the ground (`y` is 0). The last four lines go up to the point at the top, 60 high.

Now we need two helper functions. `place()` moves and turns one point of a shape to where the shape is in the world. `draw_model()` draws every line of a shape.

- Add these functions **above** `def draw_mountains():`

```python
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
```

- Let's test it with one pyramid, 200 steps in front of you. In `draw()`, add this line just after `draw_mountains()`

```python
    draw_model(PYRAMID, 0, 200, 0)
```

- Press **Play** and turn left and right.

<img src="/python-battle-tanks/part-2/pyramid.webp" alt="One green pyramid in front of the tank" style="width:400px;"/>

The pyramid should stay in the same place in the world while you turn, just like the mountains.

**What's going on?**

- `px`, `py` and `pz` are a point's position inside the shape, measured from the shape's middle. `place()` turns the shape to face its way, then adds on where the shape is in the world.
- `if a and b:` only draws a line if **both** ends are in front of us. If either end is behind us, `to_screen` gave back `None`, and we skip that line.
- Dividing by `ahead` is the trick behind the two rules. Something twice as far away gets divided by twice as much, so it's drawn half the size, and half as far from the horizon.

**For curious grown-ups:** `across` and `ahead` are the point's position measured from the tank's point of view: how far to the right, and how far in front. Sine and cosine do that rotation. The tank faces along `(sin(angle), cos(angle))` on the floor, and `place()` uses the same rotation to turn a model to face its own way.

*Time for a break!*
