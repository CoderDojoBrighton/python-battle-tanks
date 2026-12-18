---
title: Game Over
weight: 5
---

# Part 4 - {{< param "title" >}}

When you get hit, your screen should crack. After 3 hits it's game over, and pressing **R** starts a new game. Then we have a whole game!

## New variables

- Add these lines under `lives = 3`

```python
crack_time = 0
game_over = False
```

## Losing a life

- Change `move_enemy_shell()` so it looks like this. The `global` line has two more names on it, and there are new lines at the end:

```python
def move_enemy_shell():
    global enemy_shell_alive, enemy_shell_x, enemy_shell_z, enemy_shell_time
    global lives, crack_time, game_over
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
        crack_time = 90
        if lives == 0:
            game_over = True
```

## Crack the screen

When you're hit, zig-zag cracks spread out from the middle of the screen for a second and a half. There are 7 cracks, and each one is made of 5 short lines that bend left, right, left, right.

- Add this function **above** `def draw_mountains():`

```python
def draw_crack():
    for i in range(7):
        angle = i * 0.9
        x = WIDTH / 2
        y = HORIZON
        for j in range(5):
            if j % 2 == 0:
                angle += 0.5
            else:
                angle -= 0.5
            new_x = x + math.cos(angle) * 70
            new_y = y + math.sin(angle) * 70
            screen.draw.line((x, y), (new_x, new_y), GREEN)
            x = new_x
            y = new_y
```

- Add these lines at the very end of `draw()`, under the `LIVES` line:

```python
    if crack_time > 0:
        draw_crack()
    if game_over:
        screen.draw.text("GAME OVER", center=(400, 200), color=GREEN, fontsize=80)
        screen.draw.text("Press R to play again", center=(400, 420), color=GREEN, fontsize=40)
```

## Stop everything at game over

- Change the start of `update()` so it looks like this. There's a new `global` line, and four new lines under it:

```python
def update():
    global player_angle, player_x, player_z, radar_sweep, explosion_time
    global crack_time
    if crack_time > 0:
        crack_time -= 1
    if game_over:
        return
    move_enemy()
```

The rest of `update()` stays the same.

## Play again

- Change the start of `on_key_down()` so it looks like this. Pressing **R** after game over starts a new game:

```python
def on_key_down(key):
    global shell_alive, shell_x, shell_z, shell_angle, shell_time
    global lives, score, game_over
    if game_over:
        if key == keys.R:
            lives = 3
            score = 0
            game_over = False
            place_enemy()
        return
    if key == keys.SPACE and not shell_alive:
```

The rest of `on_key_down()` stays the same.

## A moment to recover

Being hit again straight away isn't much fun. Let's stop the enemy firing while your screen is cracked.

- In `move_enemy()`, change the `if abs(turn)` line so it has `and crack_time == 0` on the end:

```python
    if abs(turn) < 0.1 and close and not enemy_shell_alive and crack_time == 0:
```

- Press **Play**. You now have a whole game. Well done!

<img src="/python-battle-tanks/part-4/game-over.webp" alt="A cracked screen with GAME OVER written on it" style="width:400px;"/>

**What's going on?**

- When you're hit, `crack_time` is set to 90. `update()` counts it down by 1 each time, and while it's more than 0, `draw()` draws the cracks. 90 updates is one and a half seconds.
- When the game is over, `return` stops `update()` early, so nothing moves. The crack still counts down first, so it disappears even after the game is over.
- `j % 2 == 0` is true when `j` is an even number (0, 2, 4). So the crack bends one way on even steps, and the other way on odd steps. That makes the zig-zag.
- In `on_key_down()`, the `return` at the end of the `if game_over:` part means no other keys work at game over. You can't fire when you're out of lives!

*Can you change the cracks? Try more cracks, longer lines, or bigger bends.*
