---
title: Design the Enemy Tank
weight: 2
---

# Part 3 - {{< param "title" >}}

Every battle needs an enemy! We'll build the enemy tank out of lines, just like the pyramid.

## Design it on paper first

This is a great step to do away from the computer. Use squared paper and draw the tank twice:

- **From the side:** `y` goes up (0 is the ground) and `z` goes along (the front of the tank is at the positive end).
- **From above:** `x` goes left and right, and `z` goes along.

The middle of the tank is at `x = 0`, `z = 0`. Each corner gets three numbers `(x, y, z)`, and each edge is a line from one corner to another. Our tank is about 50 wide, 70 long and 20 tall. The pyramids are 60 wide, so that's a good size.

## Type in the tank

Here is our design. If typing all of it is a lot, start with the body (the first 12 `((...), (...)),` lines, down to the end of the `# sides joining bottom to top` part), test it, then add the turret and the gun.

- Add this list under the `PYRAMID` list:

```python
TANK = [
    # bottom of the body
    ((-20, 0, -30), (20, 0, -30)),
    ((20, 0, -30), (20, 0, 30)),
    ((20, 0, 30), (-20, 0, 30)),
    ((-20, 0, 30), (-20, 0, -30)),
    # top of the body (a bit bigger)
    ((-25, 10, -35), (25, 10, -35)),
    ((25, 10, -35), (25, 10, 35)),
    ((25, 10, 35), (-25, 10, 35)),
    ((-25, 10, 35), (-25, 10, -35)),
    # sides joining bottom to top
    ((-20, 0, -30), (-25, 10, -35)),
    ((20, 0, -30), (25, 10, -35)),
    ((20, 0, 30), (25, 10, 35)),
    ((-20, 0, 30), (-25, 10, 35)),
    # turret top
    ((-12, 20, -15), (12, 20, -15)),
    ((12, 20, -15), (12, 20, 5)),
    ((12, 20, 5), (-12, 20, 5)),
    ((-12, 20, 5), (-12, 20, -15)),
    # turret sides, sloping down to the body
    ((-12, 20, -15), (-18, 10, -25)),
    ((12, 20, -15), (18, 10, -25)),
    ((12, 20, 5), (18, 10, 15)),
    ((-12, 20, 5), (-18, 10, 15)),
    # gun barrel
    ((-2, 16, 5), (-2, 16, 50)),
    ((2, 16, 5), (2, 16, 50)),
    ((-2, 16, 50), (2, 16, 50)),
]
```

Watch the brackets! Every line of the tank is `((x, y, z), (x, y, z)),` with a comma at the end.

## Put it in the world

- Add where the enemy is, and which way it faces, under `player_z = 0`

```python
enemy_x = 0
enemy_z = 300
enemy_angle = 0
```

- In `draw()`, add this line just after the pyramids loop:

```python
    draw_model(TANK, enemy_x, enemy_z, enemy_angle)
```

- Press **Play**. The enemy is 300 steps straight ahead, pointing away from you.

## Make it spin

To check the tank from every side, let's make it spin slowly, like a model in a shop window.

- In `update()`, add `enemy_angle` to the `global` line, and add a line straight under the `global` line to turn it a little bit every time. Indent it by 4 spaces, like the other lines in `update()`:

```python
def update():
    global player_angle, player_x, player_z, enemy_angle
    enemy_angle += 0.01
```

The rest of `update()` stays the same.

- Press **Play**. Drive up close and drive round it. Check every edge is where you meant it to be.

<img src="/python-battle-tanks/part-3/enemy-tank.webp" alt="A green wireframe tank among the pyramids" style="width:400px;"/>

**What's going on?**

- `draw_model` is the same function we used for the pyramids. It works for any shape, as long as it's a list of lines.
- The spinning is only for testing. On the next page the enemy gets a brain instead!

*Can you add an aerial, a second turret, or tracks? Each new edge is just another line in the list.*
