---
title: A Field of Pyramids
weight: 3
---

# Part 2 - {{< param "title" >}}

One pyramid is lonely. Let's scatter 15 of them around the battlefield.

## Measuring distances

We will often need to know how far apart two things are on the floor.

- Add this function under the `PYRAMID` list:

```python
def distance(x1, z1, x2, z2):
    return math.sqrt((x1 - x2) ** 2 + (z1 - z2) ** 2)
```

## Scatter the pyramids

- Straight under the `distance` function, add this code to make a list of 15 pyramids, but never right on top of the player:

```python
# Scatter 15 pyramids around, but not on top of the player
pyramids = []
while len(pyramids) < 15:
    x = random.randint(-800, 800)
    z = random.randint(-800, 800)
    if distance(x, z, 0, 0) > 100:
        pyramids.append((x, z))
```

- In `draw()`, **replace** your test line `draw_model(PYRAMID, 0, 200, 0)` with a loop that draws them all:

```python
    for (x, z) in pyramids:
        draw_model(PYRAMID, x, z, 0)
```

- Press **Play** and turn round to find all the pyramids.

<img src="/python-battle-tanks/part-2/pyramids.webp" alt="Lots of green pyramids, near and far" style="width:400px;"/>

**What's going on?**

- `distance` uses Pythagoras' theorem to work out how far apart two spots are. `** 2` means "squared" (multiplied by itself), and `math.sqrt` means "square root".
- The `while` loop keeps going until the list has 15 pyramids. Each time, it picks a random spot. If the spot is more than 100 steps away from the player at `(0, 0)`, it's added to the list. If not, it's thrown away and the loop tries again.
- Each pyramid is stored as a pair of numbers: its `x` and its `z`. The `for (x, z) in pyramids:` loop takes each pair apart again to draw it.

*Can you make 30 pyramids? Or make them taller by changing the 60s in `PYRAMID`?*
