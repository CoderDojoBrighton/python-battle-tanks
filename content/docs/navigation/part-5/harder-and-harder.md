---
title: Harder and Harder
weight: 3
---

# Part 5 - {{< param "title" >}}

Once you're good at the game, it gets a bit easy. Let's add **levels**. Every 3 tanks you destroy, you go up a level, and the enemy gets faster, turns quicker and fires more often.

## Counting tanks

- Add these lines under `score = 0`

```python
tanks = 0
level = 1
```

`tanks` counts how many enemy tanks you've destroyed.

## A smarter enemy

- Change `move_enemy()` so it looks like this. There are new lines near the top, `turning`, `speed` and `chance` are used instead of the old numbers, and the `random.randint` line has changed too:

```python
def move_enemy():
    global enemy_x, enemy_z, enemy_angle
    global enemy_shell_alive, enemy_shell_x, enemy_shell_z
    global enemy_shell_angle, enemy_shell_time
    # Higher levels make the enemy faster and better at turning
    speed = ENEMY_SPEED + (level - 1) * 0.25
    turning = ENEMY_TURN + (level - 1) * 0.003
    # Which way is the player from the enemy?
    target = math.atan2(player_x - enemy_x, player_z - enemy_z)
    # Magic line: how far to turn, the shortest way round
    turn = (target - enemy_angle + math.pi) % (2 * math.pi) - math.pi
    if turn > 0.05:
        enemy_angle += turning
    if turn < -0.05:
        enemy_angle -= turning
    # Drive forwards, but don't crash into the player
    if distance(enemy_x, enemy_z, player_x, player_z) > 120:
        enemy_x += math.sin(enemy_angle) * speed
        enemy_z += math.cos(enemy_angle) * speed
    # Pointing at the player? Sometimes fire!
    close = distance(enemy_x, enemy_z, player_x, player_z) < 600
    chance = level + 1
    if abs(turn) < 0.1 and close and not enemy_shell_alive and crack_time == 0:
        if random.randint(1, 200) <= chance:
            enemy_shell_alive = True
            enemy_shell_x = enemy_x
            enemy_shell_z = enemy_z
            enemy_shell_angle = enemy_angle
            enemy_shell_time = 120
            beep("E2", 0.15)
```

## Level up

- In `move_shell()`, add a third `global` line under the other two:

```python
    global shell_alive, shell_x, shell_z, shell_time
    global score, explosion_time, explosion_x, explosion_z
    global tanks, level
```

- And add two lines just above `place_enemy()` at the end of `move_shell()`

```python
        beep("A1", 0.6)
        tanks += 1
        level = min(1 + tanks // 3, 8)
        place_enemy()
```

- Show the level by adding this line in `draw()`, straight under the `LIVES` line and above `if crack_time > 0:`

```python
    screen.draw.text("LEVEL " + str(level), (660, 60), color=GREEN, fontsize=30)
```

## Start again at level 1

- In `on_key_down()`, add `tanks` and `level` to the second `global` line, and set them back to the start when you press **R**:

```python
    global lives, score, game_over, tanks, level
    if game_over:
        if key == keys.R:
            lives = 3
            score = 0
            tanks = 0
            level = 1
            game_over = False
            place_enemy()
        return
```

- Press **Play**. How high a level can you reach?

**What's going on?**

- At level 1, `(level - 1)` is 0, so the enemy has its normal speed. Each level after that adds 0.25 to its speed and a little bit to its turning.
- `//` divides and throws away the remainder. So `tanks // 3` is 0 for 0, 1 or 2 tanks, 1 for 3, 4 or 5 tanks, and so on. That's why you go up a level every 3 tanks.
- `min(..., 8)` picks whichever number is smaller, so the level never goes above 8. At level 8 the enemy is already very fast!
- `random.randint(1, 200) <= chance` is true `chance` times in every 200. At level 1 that's 2 in 200, which is the same as the old 1 in 100. At level 8 it's 9 in 200.

*Change the numbers to make the levels harder or easier. What would make it a fair game?*
