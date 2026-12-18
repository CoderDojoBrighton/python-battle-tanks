---
title: Mountains
weight: 2
---

# Part 1 - {{< param "title" >}}

A battlefield needs some mountains in the distance. We keep a list of 40 random heights and join them up with lines.

- Add this code just **above** `def draw():`

```python
# Make a list of 40 random mountain heights
mountains = []
for i in range(40):
    mountains.append(random.randint(10, 70))


def draw_mountains():
    for i in range(40):
        x = i * 80 - 80
        next_peak = (i + 1) % 40
        start = (x, HORIZON - mountains[i])
        end = (x + 80, HORIZON - mountains[next_peak])
        screen.draw.line(start, end, GREEN)
```

- Then call it from `draw()` by adding one line at the end, so `draw()` looks like this:

```python
def draw():
    screen.clear()
    screen.draw.line((0, HORIZON), (WIDTH, HORIZON), GREEN)
    draw_mountains()
```

- Press **Play** a few times.

<img src="/python-battle-tanks/part-1/mountains.webp" alt="A green line of mountains above the horizon" style="width:400px;"/>

The mountains are different each time, because they are random.

**What's going on?**

- `mountains = []` makes an empty **list**. The `for` loop runs 40 times, and each time `append` adds a random number between 10 and 70 to the end of the list. These are the heights of our mountain peaks.
- `draw_mountains` draws a line from each peak to the next one. Each peak is 80 pixels further to the right than the one before.
- `HORIZON - mountains[i]` takes the height away from 300. Remember y goes **down**, so taking away moves the peak **up** the screen.
- `mountains[i]` means "item number `i` in the list". Python starts counting at 0, so the first mountain is `mountains[0]` and the last is `mountains[39]`.

**Why 40 mountains when only 10 fit on the screen?** The other 30 are round the back of you! On the Turning the Tank page you'll turn round and see them. `% 40` means "the remainder after dividing by 40", so after peak 39 the next peak is peak 0 again, and the mountains join up in a full circle.

*Can you make the mountains taller? Try changing the 70 to 120.*
