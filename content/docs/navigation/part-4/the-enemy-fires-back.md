---
title: The Enemy Fires Back
weight: 4
---

# Part 4 - {{< param "title" >}}

It's not fair if only you can shoot! Let's teach the enemy to fire back. If its shell hits you, you lose a life.

## New variables

- Add this setting under `SHELL_SPEED = 8`

```python
ENEMY_SHELL_SPEED = 6
```

The enemy's shell is a little slower than yours, so you have a chance to dodge it.

- Add these lines under `explosion_z = 0`

```python
lives = 3

enemy_shell_alive = False
enemy_shell_x = 0
enemy_shell_z = 0
enemy_shell_angle = 0
enemy_shell_time = 0
```

## The enemy pulls the trigger

The enemy fires when it's pointing at you, you're close enough, and it hasn't already got a shell flying. Even then it only fires 1 time in 100, so it doesn't shoot the moment it sees you.

- At the top of `move_enemy()`, add two more `global` lines:

```python
def move_enemy():
    global enemy_x, enemy_z, enemy_angle
    global enemy_shell_alive, enemy_shell_x, enemy_shell_z
    global enemy_shell_angle, enemy_shell_time
```

- And add these lines at the very **end** of `move_enemy()`

```python
    # Pointing at the player? Sometimes fire!
    close = distance(enemy_x, enemy_z, player_x, player_z) < 600
    if abs(turn) < 0.1 and close and not enemy_shell_alive:
        if random.randint(1, 100) == 1:
            enemy_shell_alive = True
            enemy_shell_x = enemy_x
            enemy_shell_z = enemy_z
            enemy_shell_angle = enemy_angle
            enemy_shell_time = 120
```

## The enemy's shell

This is nearly the same as `move_shell()`, but it checks whether it has hit **you**.

- Add this function **above** `def draw_mountains():`

```python
def move_enemy_shell():
    global enemy_shell_alive, enemy_shell_x, enemy_shell_z, enemy_shell_time
    global lives
    if not enemy_shell_alive:
        return
    enemy_shell_x += math.sin(enemy_shell_angle) * ENEMY_SHELL_SPEED
    enemy_shell_z += math.cos(enemy_shell_angle) * ENEMY_SHELL_SPEED
    enemy_shell_time -= 1
    if enemy_shell_time == 0 or hit_pyramid(enemy_shell_x, enemy_shell_z):
        enemy_shell_alive = False
    elif distance(enemy_shell_x, enemy_shell_z, player_x, player_z) < 20:
        enemy_shell_alive = False
        lives -= 1
```

## Draw it all

- In `draw()`, under the explosion lines, draw the enemy's shell. It uses the same `SHELL` shape as yours:

```python
    if enemy_shell_alive:
        draw_model(SHELL, enemy_shell_x, enemy_shell_z, enemy_shell_angle)
```

- And at the end of `draw()`, under the score, show how many lives you have left:

```python
    screen.draw.text("LIVES " + str(lives), (660, 20), color=GREEN, fontsize=40)
```

- In `update()`, add this line under `move_shell()`

```python
    move_enemy_shell()
```

- Press **Play**. Watch out!

<img src="/python-battle-tanks/part-4/enemy-fires.webp" alt="The enemy tank's shell flying towards you" style="width:400px;"/>

**What's going on?**

- `abs(turn)` means "how much turning is left, ignoring whether it's left or right". Less than 0.1 means the enemy is nearly aimed straight at you.
- `random.randint(1, 100) == 1` picks a random number from 1 to 100. It's only `1` about once in every 100 tries. The enemy checks 60 times a second, so once it's aimed at you it usually fires within a couple of seconds.
- If you keep moving, the enemy's shell often misses. It goes where you **were** when it fired, not where you are now!

At the moment, your lives can go down past 0 and the game keeps going. We'll fix that on the next page.

*Can you dodge the enemy's shells? Try hiding behind a pyramid.*
