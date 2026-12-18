---
title: The Enemy Hunts
weight: 3
---

# Part 3 - {{< param "title" >}}

Let's give the enemy a brain. It has two jobs: turn to face the player, then drive towards them.

## Teach the enemy to hunt

- Add two settings under `EYE = 15`

```python
ENEMY_SPEED = 1
ENEMY_TURN = 0.02
```

- Add this function **above** `def draw_mountains():`

```python
def move_enemy():
    global enemy_x, enemy_z, enemy_angle
    # Which way is the player from the enemy?
    target = math.atan2(player_x - enemy_x, player_z - enemy_z)
    # Magic line: how far to turn, the shortest way round
    turn = (target - enemy_angle + math.pi) % (2 * math.pi) - math.pi
    if turn > 0.05:
        enemy_angle += ENEMY_TURN
    if turn < -0.05:
        enemy_angle -= ENEMY_TURN
    # Drive forwards, but don't crash into the player
    if distance(enemy_x, enemy_z, player_x, player_z) > 120:
        enemy_x += math.sin(enemy_angle) * ENEMY_SPEED
        enemy_z += math.cos(enemy_angle) * ENEMY_SPEED
```

## Switch the brain on

- In `update()`, **delete** the test line `enemy_angle += 0.01`, take `enemy_angle` off the `global` line, and call the brain instead:

```python
def update():
    global player_angle, player_x, player_z
    move_enemy()
```

The rest of `update()` stays the same.

- Press **Play**. Drive around and the enemy should follow you. It's quite slow on purpose. You can make it scarier later!

**What's going on?**

- `math.atan2` answers the question "what angle do I need to face, to look at that spot?" That's the angle the enemy wants to face, called `target`.
- The magic line works out whether turning left or right is quicker. Without it, the enemy sometimes spins the long way round, which looks silly.
- The enemy only turns if it's more than 0.05 away from the right direction. Otherwise it would wobble from side to side.
- The enemy stops when it gets within 120 steps of you, so it doesn't drive right into you.

*Make the enemy faster, or make it turn faster than you can. Can you still get away?*
