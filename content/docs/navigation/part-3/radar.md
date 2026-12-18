---
title: Radar
weight: 4
---

# Part 3 - {{< param "title" >}}

The enemy can sneak up behind you, so tanks have **radar**. Ours is a circle at the top of the screen with a line sweeping round it. You are in the middle of the circle, and the enemy is a dot.

- Add this line under `enemy_angle = 0`

```python
radar_sweep = 0
```

- Add this function **above** `def draw_mountains():`

```python
def draw_radar():
    screen.draw.circle((400, 70), 50, GREEN)
    # The sweeping line
    end_x = 400 + math.cos(radar_sweep) * 50
    end_y = 70 + math.sin(radar_sweep) * 50
    screen.draw.line((400, 70), (end_x, end_y), GREEN)
    # Where is the enemy, compared to where we are looking?
    dx = enemy_x - player_x
    dz = enemy_z - player_z
    s = math.sin(player_angle)
    c = math.cos(player_angle)
    across = dx * c - dz * s
    ahead = dx * s + dz * c
    if distance(enemy_x, enemy_z, player_x, player_z) < 750:
        screen.draw.filled_circle((400 + across / 15, 70 - ahead / 15), 3, GREEN)
```

- Add `draw_radar()` as the last line of `draw()`:

```python
    draw_crosshair()
    draw_radar()
```

- To make the line sweep round, add `radar_sweep` to the `global` line in `update()`, and add one line under `move_enemy()`:

```python
def update():
    global player_angle, player_x, player_z, radar_sweep
    move_enemy()
    radar_sweep += 0.05
```

- Press **Play**.

<img src="/python-battle-tanks/part-3/radar.webp" alt="The radar circle at the top of the screen, with a dot for the enemy" style="width:400px;"/>

A dot at the top of the radar means the enemy is in front of you, and a dot at the bottom means it's behind you. Turn until the dot is straight above the middle, and the enemy will be in your gunsight.

**What's going on?**

- The radar uses the same `across` and `ahead` trick as the magic camera. Then it divides those numbers by 15 so they fit inside the circle.
- The radar circle has a radius of 50, and 50 × 15 = 750. That's why we only draw the dot if the enemy is closer than 750 steps. Any further away and the dot would be outside the circle.
- The sweeping line goes round using `cos` and `sin`. They are a handy way to find points on a circle.

*Can you make the radar bigger? You'll need to change the 50s and the 15s.*
