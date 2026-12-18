---
title: Boom!
weight: 3
---

# Part 4 - {{< param "title" >}}

When a shell hits the enemy, the enemy should explode, you should get 100 points, and a new enemy should appear somewhere else.

## Variables for the score and the explosion

- Add this line under `radar_sweep = 0`

```python
score = 0
```

- Add these lines under `shell_time = 0`

```python
explosion_time = 0
explosion_x = 0
explosion_z = 0
```

## A new enemy

After the enemy is destroyed, we send a new one in from somewhere else.

- Add this function **above** `def draw_mountains():`

```python
def place_enemy():
    global enemy_x, enemy_z, enemy_angle
    # Put the enemy 500 steps away in a random direction
    direction = random.uniform(0, 2 * math.pi)
    enemy_x = player_x + math.sin(direction) * 500
    enemy_z = player_z + math.cos(direction) * 500
    enemy_angle = random.uniform(0, 2 * math.pi)
```

## Did the shell hit?

- Change `move_shell()` so it looks like this. There's a new `global` line, and the `elif` part at the end is new:

```python
def move_shell():
    global shell_alive, shell_x, shell_z, shell_time
    global score, explosion_time, explosion_x, explosion_z
    if not shell_alive:
        return
    shell_x += math.sin(shell_angle) * SHELL_SPEED
    shell_z += math.cos(shell_angle) * SHELL_SPEED
    shell_time -= 1
    if shell_time == 0 or hit_pyramid(shell_x, shell_z):
        shell_alive = False
    elif distance(shell_x, shell_z, enemy_x, enemy_z) < 30:
        shell_alive = False
        score += 100
        explosion_x = enemy_x
        explosion_z = enemy_z
        explosion_time = 40
        place_enemy()
```

## Boom

The explosion is 8 sparks (short lines) flying outwards and upwards. They get further away as `explosion_time` counts down.

- Add this function **above** `def draw_mountains():`

```python
def draw_explosion():
    size = (40 - explosion_time) * 3
    for i in range(8):
        a = i * math.pi / 4
        start = to_screen(explosion_x + math.sin(a) * size, 5,
                          explosion_z + math.cos(a) * size)
        end = to_screen(explosion_x + math.sin(a) * (size + 15), 10 + size / 2,
                        explosion_z + math.cos(a) * (size + 15))
        if start and end:
            screen.draw.line(start, end, GREEN)
```

## Hook it all up

- In `draw()`, add these lines under the lines that draw the shell:

```python
    if explosion_time > 0:
        draw_explosion()
```

- And show the score by adding this line at the end of `draw()`, under `draw_radar()`

```python
    screen.draw.text("SCORE " + str(score), (20, 20), color=GREEN, fontsize=40)
```

- In `update()`, add `explosion_time` to the `global` line, and count the explosion down under `move_shell()`. The start of `update()` should now look like this:

```python
def update():
    global player_angle, player_x, player_z, radar_sweep, explosion_time
    move_enemy()
    move_shell()
    if explosion_time > 0:
        explosion_time -= 1
    radar_sweep += 0.05
```

- Press **Play**. Use the radar to find the enemy, line it up in your gunsight and press **Space**.

<img src="/python-battle-tanks/part-4/boom.webp" alt="Bits of the enemy tank flying out in an explosion" style="width:400px;"/>

**What's going on?**

- `elif` means "else if". We only check whether the shell hit the enemy if it **didn't** already fizzle out or hit a pyramid.
- If the shell is closer than 30 steps to the enemy, that's a hit! We remember where the enemy was, so the explosion can happen there, and then `place_enemy()` moves the enemy somewhere new.
- `random.uniform(0, 2 * math.pi)` picks a random direction all the way round the circle.
- `str(score)` turns the score number into text, so it can be stuck onto the end of `"SCORE "`.
- `draw_explosion()` uses `to_screen()` directly, because the explosion isn't a fixed shape. It's 8 lines that move further out each frame.

*Can you give more points for a hit? Could you make a bigger explosion?*
