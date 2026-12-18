---
title: High Score
weight: 4
---

# Part 5 - {{< param "title" >}}

Let's remember your best score, so you have something to beat next time.

- Add this line under `score = 0`

```python
high_score = 0
```

- In `move_enemy_shell()`, add `high_score` to the end of the second `global` line:

```python
    global lives, crack_time, game_over, high_score
```

- And add two lines under `game_over = True` at the end of `move_enemy_shell()`

```python
        if lives == 0:
            game_over = True
            if score > high_score:
                high_score = score
```

- Show the high score in `draw()`, by adding this line under the `SCORE` line:

```python
    screen.draw.text("HIGH " + str(high_score), (20, 60), color=GREEN, fontsize=30)
```

- Press **Play**. When the game is over, press **R** and try to beat your high score.

**What's going on?**

- When the game ends, we check whether this score is better than the high score. If it is, it becomes the new high score.
- Pressing **R** sets `score` back to 0, but it doesn't touch `high_score`, so your best score stays on the screen.
- The high score is forgotten when you press **Stop** in Mu, because it only lives in the computer's memory while the game is running.

*Can you show "NEW HIGH SCORE!" on the game over screen when you beat it?*
