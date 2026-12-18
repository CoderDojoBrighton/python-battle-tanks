---
title: Turning the Tank
weight: 4
---

# Part 1 - {{< param "title" >}}

Now let's make the left and right arrow keys turn the tank. When you turn a real tank, the mountains seem to slide past the other way.

## Which way are we facing?

- Add these lines under `GREEN = (0, 255, 0)`

```python
TURN_SPEED = 0.03

player_angle = 0
```

`player_angle` is the direction the tank is facing. Python measures angles in **radians**, not degrees. A full turn is about 6.28 radians (that's 2 × pi), so 0.03 is just a small nudge.

## Read the keyboard

- Add a new function at the very **bottom** of your program:

```python
def update():
    global player_angle
    if keyboard.left:
        player_angle -= TURN_SPEED
    if keyboard.right:
        player_angle += TURN_SPEED
```

`update` is another special function. Pygame Zero runs it about 60 times every second, just before it runs `draw`. It's where we move things.

**Why `global`?** It tells Python we want to change the `player_angle` at the top of the program, not make a new one inside this function. Forgetting `global` is the most common mistake in this game!

## Make the mountains slide

- Press **Play** and try the arrow keys. Nothing moves yet, because the mountains don't know about `player_angle`.
- Change the first lines of `draw_mountains()` so they read like this. There's one new line, and the `x =` line has changed:

```python
def draw_mountains():
    shift = player_angle * 3200 / (2 * math.pi)
    for i in range(40):
        x = (i * 80 - shift) % 3200 - 80
```

The rest of `draw_mountains()` stays the same.

- Press **Play** and turn right all the way round. After a full circle, you see the same mountains you started with.

**What's going on?**

- 40 mountains × 80 pixels = 3200 pixels. That's a whole circle of scenery all the way round the tank.
- Turning a whole circle (2 × pi radians) slides the mountains 3200 pixels. `shift` works out how far to slide them for the way we're facing now.
- `% 3200` wraps the mountains round, so the ones that slide off one side of the screen come back on the other side. It's like a long picture with its two ends joined together.

*Change `TURN_SPEED`. What feels best for driving a big heavy tank?*
