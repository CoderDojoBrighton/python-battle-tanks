---
title: Beating the Super Tank
weight: 6
---

# Part 5 - {{< param "title" >}}

Now let's make the Super Tank tough. It takes 3 hits to destroy, it's faster, and it fires more often. But beat it, and you get 500 points **and** an extra life!

## Three hits

- Change `move_shell()` so it looks like this. There are new names on the last `global` line, and the part after `elif` has changed:

```python
def move_shell():
    global shell_alive, shell_x, shell_z, shell_time
    global score, explosion_time, explosion_x, explosion_z
    global tanks, level, enemy_hits, lives
    if not shell_alive:
        return
    shell_x += math.sin(shell_angle) * SHELL_SPEED
    shell_z += math.cos(shell_angle) * SHELL_SPEED
    shell_time -= 1
    if shell_time == 0 or hit_pyramid(shell_x, shell_z):
        shell_alive = False
    elif distance(shell_x, shell_z, enemy_x, enemy_z) < 30:
        shell_alive = False
        explosion_x = enemy_x
        explosion_z = enemy_z
        explosion_time = 40
        enemy_hits -= 1
        if enemy_hits > 0:
            # A Super Tank hit, but not destroyed yet
            beep("G4", 0.1)
            return
        if super_tank:
            score += 500
            if lives < 5:
                lives += 1
        else:
            score += 100
        beep("A1", 0.6)
        tanks += 1
        level = min(1 + tanks // 3, 8)
        place_enemy()
```

## Faster and fiercer

- In `move_enemy()`, add two lines under the `turning =` line, to make the Super Tank faster:

```python
    turning = ENEMY_TURN + (level - 1) * 0.003
    if super_tank:
        speed = speed * 1.5
```

- And add two lines under `chance = level + 1`, to make it fire more often:

```python
    chance = level + 1
    if super_tank:
        chance = chance + 2
```

- Press **Play** and see if you can beat a Super Tank!

**What's going on?**

- Every hit takes one away from `enemy_hits`. A normal tank starts with 1, so it goes straight to 0 and is destroyed. A Super Tank starts with 3, so the first two hits make an explosion and a **clang**, but the Super Tank survives.
- `return` stops `move_shell()` early after a clang, so the Super Tank isn't destroyed and doesn't move away.
- `if lives < 5:` means you can't collect more than 5 lives. Otherwise really good players could never lose!
- `speed * 1.5` makes the Super Tank one and a half times as fast as a normal tank on the same level.

*Can you make the Super Tank flash, or change colour, each time you hit it?*
