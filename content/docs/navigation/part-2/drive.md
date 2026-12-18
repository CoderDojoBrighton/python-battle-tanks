---
title: Drive!
weight: 4
---

# Part 2 - {{< param "title" >}}

Time to drive! The up arrow drives forwards and the down arrow drives backwards, in whichever direction the tank is facing.

## Up and down

- In `update()`, add `player_x` and `player_z` to the `global` line, and add the new lines at the bottom, so `update()` looks like this:

```python
def update():
    global player_angle, player_x, player_z
    if keyboard.left:
        player_angle -= TURN_SPEED
    if keyboard.right:
        player_angle += TURN_SPEED
    if keyboard.up:
        player_x += math.sin(player_angle) * MOVE_SPEED
        player_z += math.cos(player_angle) * MOVE_SPEED
    if keyboard.down:
        player_x -= math.sin(player_angle) * MOVE_SPEED
        player_z -= math.cos(player_angle) * MOVE_SPEED
```

- Press **Play** and drive around.

Notice that the mountains never get any closer. They are so far away that only turning moves them, just like real mountains.

## No driving through pyramids

At the moment, you can drive straight through the pyramids like a ghost. Let's stop that.

- Add this function under the `pyramids` loop. It answers the question "is this spot inside a pyramid?"

```python
def hit_pyramid(x, z):
    for (px, pz) in pyramids:
        if distance(x, z, px, pz) < 40:
            return True
    return False
```

- In `update()`, remember where you were **before** moving, and go back there if you've driven into a pyramid. Add the `old_x` and `old_z` lines just above `if keyboard.up:`, and the `if hit_pyramid` lines at the end:

```python
    old_x = player_x
    old_z = player_z
    if keyboard.up:
        player_x += math.sin(player_angle) * MOVE_SPEED
        player_z += math.cos(player_angle) * MOVE_SPEED
    if keyboard.down:
        player_x -= math.sin(player_angle) * MOVE_SPEED
        player_z -= math.cos(player_angle) * MOVE_SPEED
    if hit_pyramid(player_x, player_z):
        player_x = old_x
        player_z = old_z
```

- Press **Play** and try to drive into a pyramid.

**What's going on?**

- The tank faces along `(sin(angle), cos(angle))`, so adding those (times the speed) moves it forwards, and taking them away moves it backwards.
- `hit_pyramid` checks every pyramid. As soon as it finds one closer than 40 steps, it gives back `True`. If it gets to the end of the list without finding one, it gives back `False`.
- If the tank has moved into a pyramid, we just put it back where it was before the move. It looks like the pyramid is blocking the way!

*Can you design a cube to go with the pyramids? A cube has 8 corners and 12 edges.*
