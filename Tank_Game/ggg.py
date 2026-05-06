import pygame
import random
import time

pygame.init()

WIDTH, HEIGHT = 600, 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("T-9 Aegis")

clock = pygame.time.Clock()

# Culori
WHITE = (255,255,255)
RED = (255,50,50)
GREEN = (50,255,50)
BLUE = (50,150,255)
BLACK = (0,0,0)
YELLOW = (255,255,0)
GRAY = (120,120,120)
CYAN = (0,200,255)
LIGHT_BLUE = (80,180,255)

# Fonturi
font = pygame.font.SysFont(None, 24)
big_font = pygame.font.SysFont(None, 28)

# Sunete (asigură-te că fișierele există în folder)
shoot_sound = pygame.mixer.Sound("shoot.wav")

pygame.mixer.music.load("music.mp3")
pygame.mixer.music.play(-1)

# Fundal cu stele
stars = []
for _ in range(80):
    stars.append([random.randint(0, WIDTH), random.randint(0, HEIGHT), random.randint(1,3)])

def draw_stars():
    for s in stars:
        pygame.draw.circle(screen, WHITE, (s[0], s[1]), s[2])
        s[1] += s[2]
        if s[1] > HEIGHT:
            s[0] = random.randint(0, WIDTH)
            s[1] = 0

# INTRO
def intro_screen():
    running_intro = True
    text_lines = [
        "În anul 2149, Pământul este atacat de o civilizație",
        "extraterestră necunoscută. Singura unitate capabilă",
        "să reziste primei lovituri este Brigada de Oțel,",
        "o divizie experimentală de tancuri avansate.",
        "",
        "Tu ești comandantul prototipului T-9 Aegis,",
        "un tanc hibrid cu tehnologie umană și extraterestra capturată."
    ]

    while running_intro:
        screen.fill(BLACK)
        draw_stars()

        total_height = len(text_lines) * 32
        start_y = HEIGHT // 2 - total_height // 2 - 40

        y_offset = start_y
        for line in text_lines:
            text = big_font.render(line, True, WHITE)
            screen.blit(text, (WIDTH//2 - text.get_width()//2, y_offset))
            y_offset += 32

        press_text = font.render("Apasă ENTER pentru a începe", True, YELLOW)
        screen.blit(press_text, (WIDTH//2 - press_text.get_width()//2, y_offset + 40))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                return

# GAME OVER
def game_over_screen(final_score):
    running_over = True
    while running_over:
        screen.fill(BLACK)
        draw_stars()

        text1 = big_font.render("Ai pierdut!", True, RED)
        text2 = font.render(f"Scor: {final_score}", True, WHITE)
        text3 = font.render("Apasă ENTER pentru a reîncepe", True, YELLOW)

        screen.blit(text1, (WIDTH//2 - text1.get_width()//2, HEIGHT//2 - 60))
        screen.blit(text2, (WIDTH//2 - text2.get_width()//2, HEIGHT//2 - 20))
        screen.blit(text3, (WIDTH//2 - text3.get_width()//2, HEIGHT//2 + 20))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                return

# PAUZĂ
def pause_screen():
    paused = True

    resume_btn = pygame.Rect(WIDTH//2 - 150, HEIGHT//2 - 40, 120, 60)
    restart_btn = pygame.Rect(WIDTH//2 + 30, HEIGHT//2 - 40, 120, 60)

    while paused:
        screen.fill(BLACK)
        draw_stars()

        title = big_font.render("Pauză", True, WHITE)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//2 - 120))

        pygame.draw.rect(screen, GREEN, resume_btn)
        txt = font.render("Reia", True, BLACK)
        screen.blit(txt, (resume_btn.x + 30, resume_btn.y + 20))

        pygame.draw.rect(screen, RED, restart_btn)
        txt2 = font.render("Restart", True, BLACK)
        screen.blit(txt2, (restart_btn.x + 20, restart_btn.y + 20))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos

                if resume_btn.collidepoint(mx, my):
                    return "resume"

                if restart_btn.collidepoint(mx, my):
                    return "restart"

# TANC DETALIAT + PROPULSOARE
def draw_tank(x, y):
    # UMBRĂ
    pygame.draw.ellipse(screen, (30, 30, 30), (x - 10, y + 50, 80, 30))

    # PROPULSOARE STÂNGA
    pygame.draw.rect(screen, (50, 50, 50), (x - 15, y + 40, 10, 20), border_radius=4)
    pygame.draw.polygon(screen, LIGHT_BLUE, [(x - 10, y + 60), (x - 20, y + 80), (x, y + 80)])

    # PROPULSOARE DREAPTA
    pygame.draw.rect(screen, (50, 50, 50), (x + 65, y + 40, 10, 20), border_radius=4)
    pygame.draw.polygon(screen, LIGHT_BLUE, [(x + 70, y + 60), (x + 60, y + 80), (x + 80, y + 80)])

    # ȘENILE STÂNGA
    pygame.draw.rect(screen, (40, 40, 40), (x - 10, y + 20, 20, 60), border_radius=5)
    for i in range(5):
        pygame.draw.rect(screen, (80, 80, 80), (x - 8, y + 25 + i*10, 16, 6), border_radius=3)

    # ȘENILE DREAPTA
    pygame.draw.rect(screen, (40, 40, 40), (x + 50, y + 20, 20, 60), border_radius=5)
    for i in range(5):
        pygame.draw.rect(screen, (80, 80, 80), (x + 52, y + 25 + i*10, 16, 6), border_radius=3)

    # CARCASĂ
    pygame.draw.rect(screen, (0, 150, 0), (x, y + 20, 60, 60), border_radius=10)
    pygame.draw.rect(screen, (0, 100, 0), (x, y + 20, 60, 60), 3, border_radius=10)

    # TURETĂ
    pygame.draw.circle(screen, (0, 180, 0), (x + 30, y + 40), 22)
    pygame.draw.circle(screen, (0, 100, 0), (x + 30, y + 40), 22, 3)

    # ȚEAVĂ
    pygame.draw.rect(screen, (200, 200, 200), (x + 26, y - 10, 8, 35), border_radius=3)
    pygame.draw.rect(screen, (100, 100, 100), (x + 26, y - 10, 8, 35), 2, border_radius=3)

    # FARURI
    pygame.draw.circle(screen, (255, 255, 100), (x + 10, y + 25), 5)
    pygame.draw.circle(screen, (255, 255, 100), (x + 50, y + 25), 5)

# Progresie
tank = pygame.Rect(WIDTH//2 - 30, HEIGHT - 120, 60, 80)
tank_speed = 7
tank_hp = 50

current_level = 1
max_level = 100
score = 0

aliens = []
alien_bullets = []
bullets = []
explosions = []

bullet_speed = 12
alien_bullet_speed = 7

def create_explosion(x, y):
    explosions.append([x, y, 30])

def draw_alien(alien):
    rect = alien["rect"]
    x, y = rect.x, rect.y
    pygame.draw.ellipse(screen, BLUE, (x, y, 60, 40))
    pygame.draw.ellipse(screen, WHITE, (x+20, y+5, 20, 15))
    pygame.draw.polygon(screen, BLUE, [(x, y+20), (x-20, y+40), (x, y+30)])
    pygame.draw.polygon(screen, BLUE, [(x+60, y+20), (x+80, y+40), (x+60, y+30)])

def draw_boss(boss):
    rect = boss["rect"]
    x, y = rect.x, rect.y
    pygame.draw.rect(screen, RED, rect, border_radius=20)
    pygame.draw.rect(screen, YELLOW, (x+40, y+20, 80, 20))
    pygame.draw.rect(screen, WHITE, (x+80, y, 10, 20))

def spawn_level(level):
    aliens.clear()
    alien_bullets.clear()
    bullets.clear()

    base_aliens = 2 + level // 3
    max_aliens = 10
    count = min(base_aliens, max_aliens)

    if level % 5 == 0:
        boss_hp = 60 + level * 2
        boss = {
            "rect": pygame.Rect(WIDTH//2 - 100, -200, 200, 150),
            "speed_y": 2,
            "hp": boss_hp,
            "cooldown": 0,
            "cooldown_max": max(20, 60 - level),
            "visible": False,
            "boss": True
        }
        aliens.append(boss)
    else:
        for _ in range(count):
            x = random.randint(50, WIDTH - 100)
            y = random.randint(-1200, -200)
            alien = {
                "rect": pygame.Rect(x, y, 60, 40),
                "speed_y": 2 + level * 0.05,
                "hp": 2,
                "cooldown": 0,
                "cooldown_max": 60,
                "visible": False
            }
            aliens.append(alien)

def draw_hud():
    screen.fill(BLACK)
    draw_stars()

    hp_text = font.render(f"HP: {tank_hp}", True, GREEN)
    level_text = font.render(f"Nivel: {current_level}", True, WHITE)
    score_text = font.render(f"Scor: {score}", True, YELLOW)

    screen.blit(hp_text, (20, 20))
    screen.blit(level_text, (20, 60))
    screen.blit(score_text, (20, 100))

    pause_btn = pygame.Rect(WIDTH - 120, 20, 100, 40)
    pygame.draw.rect(screen, GRAY, pause_btn)
    txt = font.render("Pauză", True, BLACK)
    screen.blit(txt, (pause_btn.x + 20, pause_btn.y + 10))

    draw_tank(tank.x, tank.y)

    for alien in aliens:
        if "boss" in alien:
            draw_boss(alien)
        else:
            draw_alien(alien)

    for b in bullets:
        pygame.draw.rect(screen, WHITE, b)

    for ab in alien_bullets:
        pygame.draw.rect(screen, RED, ab)

    for e in explosions[:]:
        pygame.draw.circle(screen, YELLOW, (e[0], e[1]), e[2])
        e[2] -= 1
        if e[2] <= 0:
            explosions.remove(e)

    pygame.display.update()
    return pause_btn

def get_tank_shots(level):
    shots = 1 + (level - 1) // 2
    return min(shots, 5)

def get_boss_shots(level):
    shots = 1 + level // 3
    return min(shots, 7)

def get_boss_damage(level):
    return 3 if level > 50 else 2

# Start
intro_screen()
running = True
spawn_level(current_level)

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            shots = get_tank_shots(current_level)
            spacing = 12
            center_x = tank.x + tank.width // 2
            total_width = (shots - 1) * spacing
            start_x = center_x - total_width // 2
            for i in range(shots):
                bx = start_x + i * spacing
                bullets.append(pygame.Rect(bx - 3, tank.y - 10, 6, 12))
            shoot_sound.play()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and tank.x > 0:
        tank.x -= tank_speed
    if keys[pygame.K_RIGHT] and tank.x < WIDTH - tank.width:
        tank.x += tank_speed

    # Mișcare inamici
    for alien in aliens[:]:
        rect = alien["rect"]

        if "boss" in alien:
            if rect.y < 50:
                rect.y += alien["speed_y"]
            else:
                alien["speed_y"] = 0
        else:
            rect.y += alien["speed_y"]

        if rect.y > 0:
            alien["visible"] = True

        alien["cooldown"] -= 1
        if alien["cooldown"] < 0:
            alien["cooldown"] = 0

        if alien["visible"] and alien["cooldown"] == 0:
            if "boss" in alien:
                if random.randint(1, 40) == 1:
                    shots = get_boss_shots(current_level)
                    spacing = 20
                    center_x = rect.x + rect.width // 2
                    total_width = (shots - 1) * spacing
                    start_x = center_x - total_width // 2
                    for i in range(shots):
                        bx = start_x + i * spacing
                        ab = pygame.Rect(bx - 3, rect.y + rect.height, 6, 12)
                        alien_bullets.append(ab)

                    alien["cooldown"] = alien["cooldown_max"]
            else:
                if random.randint(1, 80) == 1:
                    ab = pygame.Rect(rect.x + rect.width//2, rect.y + rect.height, 6, 12)
                    alien_bullets.append(ab)

                    alien["cooldown"] = alien["cooldown_max"]

        if rect.y > HEIGHT:
            tank_hp -= 3
            aliens.remove(alien)
            continue

    # Mișcare proiectile tanc
    for b in bullets[:]:
        b.y -= bullet_speed
        if b.y < 0:
            bullets.remove(b)
            continue

        hit = False
        for alien in aliens[:]:
            if b.colliderect(alien["rect"]):
                alien["hp"] -= 1
                create_explosion(b.x, b.y)
                bullets.remove(b)
                hit = True
                if alien["hp"] <= 0:
                    create_explosion(alien["rect"].centerx, alien["rect"].centery)
                    aliens.remove(alien)
                break
        if hit:
            continue

    # Mișcare proiectile inamici
    for ab in alien_bullets[:]:
        ab.y += alien_bullet_speed
        if ab.y > HEIGHT:
            alien_bullets.remove(ab)
            continue

        if ab.colliderect(tank):
            boss_present = any("boss" in a for a in aliens)
            if boss_present:
                damage = get_boss_damage(current_level)
            else:
                damage = 3
            tank_hp -= damage
            create_explosion(ab.x, ab.y)
            alien_bullets.remove(ab)

    # GAME OVER
    if tank_hp <= 0:
        game_over_screen(score)
        tank_hp = 50
        current_level = 1
        score = 0
        spawn_level(current_level)

    # Nivel complet
    if len(aliens) == 0:
        score += 50 + current_level * 10
        current_level += 1
        if current_level > max_level:
            print("Ai câștigat toate cele 100 de niveluri!")
            running = False
        else:
            spawn_level(current_level)

    # DESEN + BUTON PAUZĂ (ACUM LA FINAL)
    pause_btn = draw_hud()

    # Evenimente de mouse pentru pauză (după desen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            if pause_btn.collidepoint(mx, my):
                action = pause_screen()
                if action == "restart":
                    tank_hp = 50
                    current_level = 1
                    score = 0
                    spawn_level(current_level)

pygame.quit()