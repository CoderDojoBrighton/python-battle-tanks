import math
import random

WIDTH = 800
HEIGHT = 600
TITLE = "Battle Tanks"
HORIZON = 300
GREEN = (0, 255, 0)
RED = (255, 0, 0)
TURN_SPEED = 0.03
MOVE_SPEED = 2
SCALE = 400
EYE = 15
ENEMY_SPEED = 1
ENEMY_TURN = 0.02
SHELL_SPEED = 8
ENEMY_SHELL_SPEED = 6

player_angle = 0
player_x = 0
player_z = 0

enemy_x = 0
enemy_z = 300
enemy_angle = 0

radar_sweep = 0

score = 0
high_score = 0
tanks = 0
level = 1

shell_alive = False
shell_x = 0
shell_z = 0
shell_angle = 0
shell_time = 0

explosion_time = 0
explosion_x = 0
explosion_z = 0

lives = 3
crack_time = 0
game_over = False

enemy_shell_alive = False
enemy_shell_x = 0
enemy_shell_z = 0
enemy_shell_angle = 0
enemy_shell_time = 0

super_tank = False
enemy_hits = 1


# Make a list of 40 random mountain heights
mountains = []
for i in range(40):
    mountains.append(random.randint(10, 70))

PYRAMID = [
    ((-30, 0, -30), (30, 0, -30)),
    ((30, 0, -30), (30, 0, 30)),
    ((30, 0, 30), (-30, 0, 30)),
    ((-30, 0, 30), (-30, 0, -30)),
    ((-30, 0, -30), (0, 60, 0)),
    ((30, 0, -30), (0, 60, 0)),
    ((30, 0, 30), (0, 60, 0)),
    ((-30, 0, 30), (0, 60, 0)),
]

TANK = [
    # bottom of the body
    ((-20, 0, -30), (20, 0, -30)),
    ((20, 0, -30), (20, 0, 30)),
    ((20, 0, 30), (-20, 0, 30)),
    ((-20, 0, 30), (-20, 0, -30)),
    # top of the body (a bit bigger)
    ((-25, 10, -35), (25, 10, -35)),
    ((25, 10, -35), (25, 10, 35)),
    ((25, 10, 35), (-25, 10, 35)),
    ((-25, 10, 35), (-25, 10, -35)),
    # sides joining bottom to top
    ((-20, 0, -30), (-25, 10, -35)),
    ((20, 0, -30), (25, 10, -35)),
    ((20, 0, 30), (25, 10, 35)),
    ((-20, 0, 30), (-25, 10, 35)),
    # turret top
    ((-12, 20, -15), (12, 20, -15)),
    ((12, 20, -15), (12, 20, 5)),
    ((12, 20, 5), (-12, 20, 5)),
    ((-12, 20, 5), (-12, 20, -15)),
    # turret sides, sloping down to the body
    ((-12, 20, -15), (-18, 10, -25)),
    ((12, 20, -15), (18, 10, -25)),
    ((12, 20, 5), (18, 10, 15)),
    ((-12, 20, 5), (-18, 10, 15)),
    # gun barrel
    ((-2, 16, 5), (-2, 16, 50)),
    ((2, 16, 5), (2, 16, 50)),
    ((-2, 16, 50), (2, 16, 50)),
]

# The Super Tank is the normal tank with some extra lines
SUPER_TANK = TANK + [
    # two more gun barrels
    ((-9, 16, 5), (-9, 16, 45)),
    ((-6, 16, 5), (-6, 16, 45)),
    ((-9, 16, 45), (-6, 16, 45)),
    ((6, 16, 5), (6, 16, 45)),
    ((9, 16, 5), (9, 16, 45)),
    ((6, 16, 45), (9, 16, 45)),
    # radio aerial
    ((8, 20, -12), (8, 45, -12)),
    ((4, 45, -12), (12, 45, -12)),
]

SHELL = [
    ((-3, 8, 0), (3, 8, 0)),
    ((0, 5, 0), (0, 11, 0)),
    ((0, 8, -6), (0, 8, 6)),
]


def distance(x1, z1, x2, z2):
    return math.sqrt((x1 - x2) ** 2 + (z1 - z2) ** 2)


# Scatter 15 pyramids around, but not on top of the player
pyramids = []
while len(pyramids) < 15:
    x = random.randint(-800, 800)
    z = random.randint(-800, 800)
    if distance(x, z, 0, 0) > 100:
        pyramids.append((x, z))


def hit_pyramid(x, z):
    for (px, pz) in pyramids:
        if distance(x, z, px, pz) < 40:
            return True
    return False


def to_screen(x, y, z):
    # How far is the point from the player?
    dx = x - player_x
    dz = z - player_z
    # Turn it round so it's measured from where the player is looking
    s = math.sin(player_angle)
    c = math.cos(player_angle)
    across = dx * c - dz * s
    ahead = dx * s + dz * c
    # Behind us (or too close)? Don't draw it
    if ahead < 5:
        return None
    # Far away things are smaller and closer to the middle
    screen_x = WIDTH / 2 + across * SCALE / ahead
    screen_y = HORIZON - (y - EYE) * SCALE / ahead
    return (screen_x, screen_y)


def place(point, x, z, angle):
    (px, py, pz) = point
    s = math.sin(angle)
    c = math.cos(angle)
    world_x = x + px * c + pz * s
    world_z = z - px * s + pz * c
    return to_screen(world_x, py, world_z)


def draw_model(model, x, z, angle, colour=GREEN):
    for (start, end) in model:
        a = place(start, x, z, angle)
        b = place(end, x, z, angle)
        if a and b:
            screen.draw.line(a, b, colour)


def move_enemy():
    global enemy_x, enemy_z, enemy_angle
    global enemy_shell_alive, enemy_shell_x, enemy_shell_z
    global enemy_shell_angle, enemy_shell_time
    # Higher levels make the enemy faster and better at turning
    speed = ENEMY_SPEED + (level - 1) * 0.25
    turning = ENEMY_TURN + (level - 1) * 0.003
    if super_tank:
        speed = speed * 1.5
    # Which way is the player from the enemy?
    target = math.atan2(player_x - enemy_x, player_z - enemy_z)
    # Magic line: how far to turn, the shortest way round
    turn = (target - enemy_angle + math.pi) % (2 * math.pi) - math.pi
    if turn > 0.05:
        enemy_angle += turning
    if turn < -0.05:
        enemy_angle -= turning
    # Drive forwards, but don't crash into the player
    if distance(enemy_x, enemy_z, player_x, player_z) > 120:
        enemy_x += math.sin(enemy_angle) * speed
        enemy_z += math.cos(enemy_angle) * speed
    # Pointing at the player? Sometimes fire!
    close = distance(enemy_x, enemy_z, player_x, player_z) < 600
    chance = level + 1
    if super_tank:
        chance = chance + 2
    if abs(turn) < 0.1 and close and not enemy_shell_alive and crack_time == 0:
        if random.randint(1, 200) <= chance:
            enemy_shell_alive = True
            enemy_shell_x = enemy_x
            enemy_shell_z = enemy_z
            enemy_shell_angle = enemy_angle
            enemy_shell_time = 120
            beep("E2", 0.15)


def draw_radar():
    screen.draw.circle((400, 70), 50, GREEN)
    # The sweeping line
    end_x = 400 + math.cos(radar_sweep) * 50
    end_y = 70 + math.sin(radar_sweep) * 50
    screen.draw.line((400, 70), (end_x, end_y), GREEN)
    # Where is the enemy, compared to where we are looking?
    dx = enemy_x - player_x
    dz = enemy_z - player_z
    s = math.sin(player_angle)
    c = math.cos(player_angle)
    across = dx * c - dz * s
    ahead = dx * s + dz * c
    if distance(enemy_x, enemy_z, player_x, player_z) < 750:
        screen.draw.filled_circle((400 + across / 15, 70 - ahead / 15), 3, GREEN)


def on_key_down(key):
    global shell_alive, shell_x, shell_z, shell_angle, shell_time
    global lives, score, game_over, tanks, level
    if game_over:
        if key == keys.R:
            lives = 3
            score = 0
            tanks = 0
            level = 1
            game_over = False
            place_enemy()
        return
    if key == keys.SPACE and not shell_alive:
        shell_alive = True
        shell_x = player_x
        shell_z = player_z
        shell_angle = player_angle
        shell_time = 90
        beep("C3", 0.2)


def move_shell():
    global shell_alive, shell_x, shell_z, shell_time
    global score, explosion_time, explosion_x, explosion_z
    global tanks, level, enemy_hits, lives
    if not shell_alive:
        return
    shell_x += math.sin(shell_angle) * SHELL_SPEED
    shell_z += math.cos(shell_angle) * SHELL_SPEED
    shell_time -= 1
    if shell_time == 0 or hit_pyramid(shell_x, shell_z):
        shell_alive = False
    elif distance(shell_x, shell_z, enemy_x, enemy_z) < 30:
        shell_alive = False
        explosion_x = enemy_x
        explosion_z = enemy_z
        explosion_time = 40
        enemy_hits -= 1
        if enemy_hits > 0:
            # A Super Tank hit, but not destroyed yet
            beep("G4", 0.1)
            return
        if super_tank:
            score += 500
            if lives < 5:
                lives += 1
        else:
            score += 100
        beep("A1", 0.6)
        tanks += 1
        level = min(1 + tanks // 3, 8)
        place_enemy()


def place_enemy():
    global enemy_x, enemy_z, enemy_angle, super_tank, enemy_hits
    # Put the enemy 500 steps away in a random direction
    direction = random.uniform(0, 2 * math.pi)
    enemy_x = player_x + math.sin(direction) * 500
    enemy_z = player_z + math.cos(direction) * 500
    enemy_angle = random.uniform(0, 2 * math.pi)
    # Every fifth tank is a Super Tank
    if tanks % 5 == 4:
        super_tank = True
        enemy_hits = 3
        beep("A4", 0.5)
    else:
        super_tank = False
        enemy_hits = 1


def draw_explosion():
    size = (40 - explosion_time) * 3
    for i in range(8):
        a = i * math.pi / 4
        start = to_screen(explosion_x + math.sin(a) * size, 5,
                          explosion_z + math.cos(a) * size)
        end = to_screen(explosion_x + math.sin(a) * (size + 15), 10 + size / 2,
                        explosion_z + math.cos(a) * (size + 15))
        if start and end:
            screen.draw.line(start, end, GREEN)


def move_enemy_shell():
    global enemy_shell_alive, enemy_shell_x, enemy_shell_z, enemy_shell_time
    global lives, crack_time, game_over, high_score
    if not enemy_shell_alive:
        return
    enemy_shell_x += math.sin(enemy_shell_angle) * ENEMY_SHELL_SPEED
    enemy_shell_z += math.cos(enemy_shell_angle) * ENEMY_SHELL_SPEED
    enemy_shell_time -= 1
    if enemy_shell_time == 0 or hit_pyramid(enemy_shell_x, enemy_shell_z):
        enemy_shell_alive = False
    elif distance(enemy_shell_x, enemy_shell_z, player_x, player_z) < 20:
        enemy_shell_alive = False
        lives -= 1
        crack_time = 90
        beep("C1", 0.8)
        if lives == 0:
            game_over = True
            if score > high_score:
                high_score = score


def draw_crack():
    for i in range(7):
        angle = i * 0.9
        x = WIDTH / 2
        y = HORIZON
        for j in range(5):
            if j % 2 == 0:
                angle += 0.5
            else:
                angle -= 0.5
            new_x = x + math.cos(angle) * 70
            new_y = y + math.sin(angle) * 70
            screen.draw.line((x, y), (new_x, new_y), GREEN)
            x = new_x
            y = new_y


def beep(note, length):
    try:
        tone.play(note, length)
    except Exception:
        pass  # no sound on this computer - that's OK!


def draw_mountains():
    shift = player_angle * 3200 / (2 * math.pi)
    for i in range(40):
        x = (i * 80 - shift) % 3200 - 80
        next_peak = (i + 1) % 40
        start = (x, HORIZON - mountains[i])
        end = (x + 80, HORIZON - mountains[next_peak])
        screen.draw.line(start, end, GREEN)


def draw_crosshair():
    screen.draw.line((380, 260), (420, 260), GREEN)
    screen.draw.line((400, 260), (400, 285), GREEN)
    screen.draw.line((380, 340), (420, 340), GREEN)
    screen.draw.line((400, 315), (400, 340), GREEN)


def draw():
    screen.clear()
    screen.draw.line((0, HORIZON), (WIDTH, HORIZON), GREEN)
    draw_mountains()
    for (x, z) in pyramids:
        draw_model(PYRAMID, x, z, 0)
    if super_tank:
        draw_model(SUPER_TANK, enemy_x, enemy_z, enemy_angle, RED)
    else:
        draw_model(TANK, enemy_x, enemy_z, enemy_angle)
    if shell_alive:
        draw_model(SHELL, shell_x, shell_z, shell_angle)
    if explosion_time > 0:
        draw_explosion()
    if enemy_shell_alive:
        draw_model(SHELL, enemy_shell_x, enemy_shell_z, enemy_shell_angle)
    draw_crosshair()
    draw_radar()
    screen.draw.text("SCORE " + str(score), (20, 20), color=GREEN, fontsize=40)
    screen.draw.text("HIGH " + str(high_score), (20, 60), color=GREEN, fontsize=30)
    screen.draw.text("LIVES " + str(lives), (660, 20), color=GREEN, fontsize=40)
    screen.draw.text("LEVEL " + str(level), (660, 60), color=GREEN, fontsize=30)
    if super_tank:
        screen.draw.text("SUPER TANK " + str(enemy_hits), center=(400, 150), color=RED, fontsize=40)
    if crack_time > 0:
        draw_crack()
    if game_over:
        screen.draw.text("GAME OVER", center=(400, 200), color=GREEN, fontsize=80)
        screen.draw.text("Press R to play again", center=(400, 420), color=GREEN, fontsize=40)


def update():
    global player_angle, player_x, player_z, radar_sweep, explosion_time
    global crack_time
    if crack_time > 0:
        crack_time -= 1
    if game_over:
        return
    move_enemy()
    move_shell()
    move_enemy_shell()
    if explosion_time > 0:
        explosion_time -= 1
    radar_sweep += 0.05
    if radar_sweep > 2 * math.pi:
        radar_sweep -= 2 * math.pi
        beep("A5", 0.05)
    if keyboard.left:
        player_angle -= TURN_SPEED
    if keyboard.right:
        player_angle += TURN_SPEED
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
