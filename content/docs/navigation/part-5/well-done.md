---
title: Well Done!
weight: 7
---

# Part 5 - {{< param "title" >}}

You've built a whole 3D tank game, with no pictures at all, just lines and maths! You have:

- a battlefield with mountains all the way round you
- a magic camera that turns a 3D world into a picture on the screen
- pyramids to drive round and hide behind
- an enemy tank that hunts you down and fires back
- radar, explosions, a cracked screen and sound effects
- levels that get harder and harder, and a high score
- a Super Tank that takes 3 hits to beat

The finished game is on [GitHub](https://github.com/CoderDojoBrighton/python-battle-tanks/blob/main/code/tanks.py) if you want to compare it with yours.

## Ideas to try next

They are roughly easiest first.

1. **"Enemy in range" warning.** In `draw()`, if the enemy is closer than 400 steps, show `ENEMY IN RANGE` near the top of the screen.
2. **Pause.** Press **P** to pause and unpause the game. You'll need a `paused` variable, and `update()` can `return` early while it's `True`, like it does at game over.
3. **Different scenery.** Add cubes or tall towers as well as pyramids. Design them on squared paper, like the tank.
4. **A smarter enemy.** Stop the enemy driving through pyramids, using `hit_pyramid()` the same way the player does. When it's blocked, make it turn away for a bit.
5. **Your own enemy.** Design a third kind of enemy, like a fast little scout car that can't shoot but rams you. Pick which enemy comes next in `place_enemy()`.
6. **Night mode.** Press **N** to swap all the green for another colour. You'll need a variable instead of `GREEN` everywhere!

*Show your game to a friend and see if they can beat your high score!*
