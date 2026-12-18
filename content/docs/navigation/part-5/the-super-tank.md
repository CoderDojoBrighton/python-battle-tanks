---
title: The Super Tank
weight: 5
---

# Part 5 - {{< param "title" >}}

Every fifth enemy is a **Super Tank**! It's red, it has three guns and a radio aerial, it's faster, and it takes 3 hits to destroy. On this page we'll make it appear. On the next page we'll make it tough.

## Red

- Add this colour under `GREEN = (0, 255, 0)`

```python
RED = (255, 0, 0)
```

- Add these lines under `enemy_shell_time = 0`

```python
super_tank = False
enemy_hits = 1
```

`super_tank` is `True` when the enemy is a Super Tank. `enemy_hits` is how many more hits the enemy can take.

## Design the Super Tank

The Super Tank is the normal tank with some extra lines added on.

- Add this list under the `TANK` list:

```python
# The Super Tank is the normal tank with some extra lines
SUPER_TANK = TANK + [
    # two more gun barrels
    ((-9, 16, 5), (-9, 16, 45)),
    ((-6, 16, 5), (-6, 16, 45)),
    ((-9, 16, 45), (-6, 16, 45)),
    ((6, 16, 5), (6, 16, 45)),
    ((9, 16, 5), (9, 16, 45)),
    ((6, 16, 45), (9, 16, 45)),
    # radio aerial
    ((8, 20, -12), (8, 45, -12)),
    ((4, 45, -12), (12, 45, -12)),
]
```

## Draw it in red

At the moment, `draw_model()` always draws in green. Let's give it a choice of colour.

- Change `draw_model()` so it looks like this. There are two changes: `colour=GREEN` on the first line, and `colour` on the last line:

```python
def draw_model(model, x, z, angle, colour=GREEN):
    for (start, end) in model:
        a = place(start, x, z, angle)
        b = place(end, x, z, angle)
        if a and b:
            screen.draw.line(a, b, colour)
```

- In `draw()`, **replace** the line `draw_model(TANK, enemy_x, enemy_z, enemy_angle)` with these lines:

```python
    if super_tank:
        draw_model(SUPER_TANK, enemy_x, enemy_z, enemy_angle, RED)
    else:
        draw_model(TANK, enemy_x, enemy_z, enemy_angle)
```

- In `draw()`, add these lines straight under the `LEVEL` line and above `if crack_time > 0:`. They show when the enemy is a Super Tank, and how many hits it has left:

```python
    if super_tank:
        screen.draw.text("SUPER TANK " + str(enemy_hits), center=(400, 150), color=RED, fontsize=40)
```

## Every fifth tank

- Change `place_enemy()` so it looks like this. There are new names on the `global` line, and new lines at the end:

```python
def place_enemy():
    global enemy_x, enemy_z, enemy_angle, super_tank, enemy_hits
    # Put the enemy 500 steps away in a random direction
    direction = random.uniform(0, 2 * math.pi)
    enemy_x = player_x + math.sin(direction) * 500
    enemy_z = player_z + math.cos(direction) * 500
    enemy_angle = random.uniform(0, 2 * math.pi)
    # Every fifth tank is a Super Tank
    if tanks % 5 == 4:
        super_tank = True
        enemy_hits = 3
        beep("A4", 0.5)
    else:
        super_tank = False
        enemy_hits = 1
```

- Press **Play** and destroy 4 tanks. The fifth one is a Super Tank!

<img src="/python-battle-tanks/part-5/super-tank.webp" alt="A red Super Tank with three guns and an aerial" style="width:400px;"/>

**What's going on?**

- `TANK + [...]` joins two lists together. The Super Tank has all the lines of the normal tank, plus the new ones. If you change your `TANK` design, the Super Tank changes too!
- `colour=GREEN` gives `draw_model()` a **default** colour. If we don't say a colour, like for the pyramids, it uses green. If we do say one, like `RED`, it uses that instead.
- `tanks % 5` is the remainder when you divide by 5. It goes 0, 1, 2, 3, 4, 0, 1, 2, 3, 4... When it's 4, you've destroyed 4, 9, 14... tanks, so the next one is the fifth, tenth, fifteenth... tank.

The Super Tank still blows up with one hit. Let's fix that next!

*Can you design your own Super Tank? Try adding tracks, a bigger turret, or a flag on the aerial.*
