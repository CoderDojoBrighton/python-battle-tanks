---
title: Getting Started
weight: 1
---

# Part 1 - {{< param "title" >}}

## The battlefield

We are going to build a tank game where you sit **inside** the tank. Everything is drawn with thin green lines, like the arcade tank games from 1980. Let's start with an empty battlefield: a black sky, a black ground, and a green line where they meet. That line is called the **horizon**.

- Press the **New** button in Mu and type in this code:

```python
import math
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Battle Tanks"
HORIZON = 300
GREEN = (0, 255, 0)


def draw():
    screen.clear()
    screen.draw.line((0, HORIZON), (WIDTH, HORIZON), GREEN)
```

- Press **Save** and save the file as `tanks.py`
- Press **Play** to see what this code does.

<img src="/python-battle-tanks/part-1/horizon.webp" alt="A black window with a green line across the middle" style="width:400px;"/>

You should see a black window with one green line across the middle.

**What's going on?**

- `import math` and `import random` load two toolboxes we will need later: one for maths, and one for picking random numbers.
- `draw` is a special function. Pygame Zero runs it about 60 times every second to paint the screen, like the pages of a flip-book.
- The screen is a grid of dots called **pixels**. `(0, 300)` means 0 dots from the left and 300 dots down from the top. In computer graphics, **y goes down**, not up!
- `GREEN = (0, 255, 0)` mixes no red, full green and no blue. Every colour on a screen is a mix of red, green and blue, from 0 (none) to 255 (full).
- `screen.draw.line` draws a straight line from one point to another. Our line goes all the way from the left edge to the right edge.

Press the **Stop** button to end your program. You have to do this even if you closed the game window.

*Can you make the line a different colour? Try `(255, 255, 0)` for yellow.*
