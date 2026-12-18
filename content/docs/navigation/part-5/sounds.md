---
title: Sounds
weight: 2
---

# Part 5 - {{< param "title" >}}

Let's add sound effects, with no sound files at all! Pygame Zero has a built-in `tone` that plays musical notes, like `"A4"`. That means the note A, in the 4th octave. Lower numbers are deeper notes, so `"A1"` is a deep rumble and `"A6"` is a high beep.

## A safe way to play a note

- Add this function **above** `def draw_mountains():`

```python
def beep(note, length):
    try:
        tone.play(note, length)
    except Exception:
        pass  # no sound on this computer - that's OK!
```

## Add the sound effects

- In `on_key_down()`, add this line at the end, under `shell_time = 90`

```python
        shell_time = 90
        beep("C3", 0.2)
```

- In `move_shell()`, add a big low **boom** just above `place_enemy()`

```python
        explosion_time = 40
        beep("A1", 0.6)
        place_enemy()
```

- In `move_enemy()`, add this line at the very end, under `enemy_shell_time = 120`. Watch the indenting: it lines up with `enemy_shell_time`

```python
            enemy_shell_time = 120
            beep("E2", 0.15)
```

- In `move_enemy_shell()`, add a very deep sound for when you get hit, under `crack_time = 90`

```python
        crack_time = 90
        beep("C1", 0.8)
```

## The radar ping

Real radars go **ping** each time the line sweeps round.

- In `update()`, add these lines under `radar_sweep += 0.05`

```python
    radar_sweep += 0.05
    if radar_sweep > 2 * math.pi:
        radar_sweep -= 2 * math.pi
        beep("A5", 0.05)
```

- Press **Play** and listen!

**What's going on?**

- `try:` and `except:` mean "try this, and if it goes wrong, don't crash". Some computers can't play sounds, so the game just stays quiet instead of stopping.
- `pass` means "do nothing".
- `2 * math.pi` is one whole turn of the radar. When the sweep gets past a whole turn, we take a whole turn away again and play the ping. The line is in the same place, but the number doesn't keep growing for ever.

*Can you change the notes to make your own sound effects? Try notes from `"C1"` (very deep) to `"C8"` (very high).*
