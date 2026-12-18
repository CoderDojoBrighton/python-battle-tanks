---
title: Fire!
weight: 2
---

# Part 4 - {{< param "title" >}}

Time to fire the gun! Pressing **Space** fires a shell. A shell needs to remember where it is, which way it's going, and how long it has left before it fizzles out.

## The shell

- Add this setting under `ENEMY_TURN = 0.02`

```python
SHELL_SPEED = 8
```

- Add these lines under `radar_sweep = 0`

```python
shell_alive = False
shell_x = 0
shell_z = 0
shell_angle = 0
shell_time = 0
```

The shell is a tiny 3D shape: a little star made of three lines.

- Add this list under the `TANK` list:

```python
SHELL = [
    ((-3, 8, 0), (3, 8, 0)),
    ((0, 5, 0), (0, 11, 0)),
    ((0, 8, -6), (0, 8, 6)),
]
```

## Pull the trigger

- Add these two functions **above** `def draw_mountains():`

```python
def on_key_down(key):
    global shell_alive, shell_x, shell_z, shell_angle, shell_time
    if key == keys.SPACE and not shell_alive:
        shell_alive = True
        shell_x = player_x
        shell_z = player_z
        shell_angle = player_angle
        shell_time = 90


def move_shell():
    global shell_alive, shell_x, shell_z, shell_time
    if not shell_alive:
        return
    shell_x += math.sin(shell_angle) * SHELL_SPEED
    shell_z += math.cos(shell_angle) * SHELL_SPEED
    shell_time -= 1
    if shell_time == 0 or hit_pyramid(shell_x, shell_z):
        shell_alive = False
```

- In `draw()`, draw the shell just after the line that draws the `TANK`:

```python
    draw_model(TANK, enemy_x, enemy_z, enemy_angle)
    if shell_alive:
        draw_model(SHELL, shell_x, shell_z, shell_angle)
```

- In `update()`, add this line under `move_enemy()`

```python
    move_shell()
```

- Press **Play** and press **Space** to fire.

<img src="/python-battle-tanks/part-4/fire.webp" alt="A shell flying away from the tank towards the enemy" style="width:400px;"/>

**What's going on?**

- Pygame Zero calls `on_key_down()` once each time a key is pressed. That's better than `update()` for firing, because holding the key down won't fire a stream of shells.
- The shell starts where you are, and points the way you're pointing. `not shell_alive` means you can only have one shell at a time, so you have to aim carefully!
- Each time `move_shell()` runs, the shell moves forwards and `shell_time` counts down by 1. When it gets to 0 (after 90 updates, and 90 ÷ 60 = one and a half seconds), the shell fizzles out.
- `return` means "stop this function now". If there's no shell flying, there's nothing to move.
- Shells can't go through pyramids, so pyramids make good cover.

The shell goes straight through the enemy for now. Let's fix that on the next page!

*Make the shells faster, or make them go further by changing the 90. Does it make the game too easy?*
