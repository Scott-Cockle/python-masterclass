import pygame
import sys
import os
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH = 800
HEIGHT = 600
FPS = 60
PLAYER_SPEED = 5
BACKGROUND_SCROLL_SPEED = 8
BULLET_SPEED = 15

# Colours
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)

# Create a Pygame window and set its dimensions
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Set the window title
pygame.display.set_caption("Space Attack")

clock = pygame.time.Clock()

# Background
background = pygame.image.load(os.path.join("assets", "images", "space_bg.png")).convert()
background_rect_one = background.get_rect()
background_rect_one.x = 0
background_rect_two = background.get_rect()
background_rect_two.x = 800

# Player
player = pygame.image.load(os.path.join("assets", "images", "spaceship_pl.png")).convert()
player_rect = player.get_rect()
player_rect.midleft = (25, HEIGHT // 2)

# Bullets
bullet = pygame.image.load(os.path.join("assets", "images", "bullet.png")).convert_alpha()
bullet_cooldown = 400
last_bullet_time = 0
bullets = []

# Score
spaceship = pygame.image.load(os.path.join("assets", "images", "spaceship.png")).convert_alpha()
spaceship_rect = spaceship.get_rect()
spaceship_rect.topleft = (25, 25)
score = 0
info_font = pygame.font.Font(os.path.join("assets", "fonts", "LuckiestGuy-Regular.ttf"), 32)

# Lives
heart_frame_one = pygame.image.load(os.path.join("assets", "images", "hearts", "frame-1.png")).convert_alpha()
heart_frame_two = pygame.image.load(os.path.join("assets", "images", "hearts", "frame-2.png")).convert_alpha()
heart_frame_three = pygame.image.load(os.path.join("assets", "images", "hearts", "frame-3.png")).convert_alpha()
heart_frame_four = pygame.image.load(os.path.join("assets", "images", "hearts", "frame-4.png")).convert_alpha()
heart_frame_five = pygame.image.load(os.path.join("assets", "images", "hearts", "frame-5.png")).convert_alpha()
heart_frame_six = pygame.image.load(os.path.join("assets", "images", "hearts", "frame-6.png")).convert_alpha()
heart_frame_seven = pygame.image.load(os.path.join("assets", "images", "hearts", "frame-7.png")).convert_alpha()
heart_frame_eight = pygame.image.load(os.path.join("assets", "images", "hearts", "frame-8.png")).convert_alpha()
heart_frames = [heart_frame_one, heart_frame_two, heart_frame_three, heart_frame_four, heart_frame_five, heart_frame_six, heart_frame_seven, heart_frame_eight]
heart_rect = heart_frame_one.get_rect()
heart_rect.bottomleft = (25, 575)
current_frame = 0
frame_delay = 200
last_frame_time = 0
lives = 3

# Enemies
enemy_one = pygame.image.load(os.path.join("assets", "images", "spaceship_en_one.png")).convert_alpha()
enemy_two = pygame.image.load(os.path.join("assets", "images", "spaceship_en_two.png")).convert_alpha()
enemy_three = pygame.image.load(os.path.join("assets", "images", "spaceship_en_three.png")).convert_alpha()
enemy_four = pygame.image.load(os.path.join("assets", "images", "spaceship_en_four.png")).convert_alpha()
enemy_five = pygame.image.load(os.path.join("assets", "images", "spaceship_en_five.png")).convert_alpha()
enemy_images = [enemy_one, enemy_two, enemy_three, enemy_four, enemy_five]
enemy_speed = 5
spawn_time = 3000
last_enemy_spawn_time = 0
enemies = []

# Powerups
invincible = pygame.image.load(os.path.join("assets", "images", "rock4.png")).convert_alpha()
rapid_fire = pygame.image.load(os.path.join("assets", "images", "rock2.png")).convert_alpha()
extra_life = pygame.image.load(os.path.join("assets", "images", "lifeup.png")).convert_alpha()
powerup_images = [invincible, rapid_fire, extra_life]
active_powerups = []
powerup_speed = 5
spawn_time_powerup = 10000
last_powerup_time = 0

# Title Screen
title_font = pygame.font.Font(os.path.join("assets", "fonts", "LuckiestGuy-Regular.ttf"), 72)
inst_font = pygame.font.Font(os.path.join("assets", "fonts", "LuckiestGuy-Regular.ttf"), 32)
title_text = "SPACE ATTACK!"
inst_text = "Press ENTER to blast off"
title_text = title_font.render(title_text, True, "white")
title_text_rect = title_text.get_rect()
title_text_rect.center = (WIDTH // 2, 120)
inst_text = inst_font.render(inst_text, True, "white")
inst_text_rect = inst_text.get_rect()
inst_text_rect.center = ((WIDTH // 2), 480)
title_image = player
title_image_rect = player.get_rect()
title_image_rect.center = (WIDTH // 2, HEIGHT // 2)

# Sounds
boom = pygame.mixer.Sound(os.path.join("assets", "sounds", "boom.mp3"))
boom.set_volume(0.2)
shoot = pygame.mixer.Sound(os.path.join("assets", "sounds", "shoot.mp3"))
shoot.set_volume(0.2)
pygame.mixer.music.load(os.path.join("assets", "sounds", "theme.mp3"))
pygame.mixer.music.set_volume(0.2)
pygame.mixer.music.play()

# Main game loop
game_over = True
running = True
while running:
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Game logic
    if not game_over:
        current_time = pygame.time.get_ticks()

        # Background Scroll
        if background_rect_one.x < -800:
            background_rect_one.x = 800
        if background_rect_two.x < -800:
            background_rect_two.x = 800

        background_rect_one.x -= BACKGROUND_SCROLL_SPEED
        background_rect_two.x -= BACKGROUND_SCROLL_SPEED

        # Move player
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and player_rect.top > 0:
            player_rect.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] and player_rect.bottom < HEIGHT:
            player_rect.y += PLAYER_SPEED
        if keys[pygame.K_RIGHT] and player_rect.right < WIDTH:
            player_rect.x += PLAYER_SPEED
        if keys[pygame.K_LEFT] and player_rect.left > 0:
            player_rect.x -= PLAYER_SPEED

        # Create bullets
        if keys[pygame.K_SPACE] and current_time - last_bullet_time >= bullet_cooldown:
            bullet_image = bullet
            bullet_rect = bullet_image.get_rect()
            bullet_rect.center = player_rect.center
            bullets.append((bullet_image, bullet_rect))
            last_bullet_time = current_time
            shoot.play()

        # Move and remove bullets
        for bullet_image, bullet_rect in bullets:
            bullet_rect.x += BULLET_SPEED
        bullets = [(bullet_image, bullet_rect)
                   for bullet_image, bullet_rect in bullets if bullet_rect.right < 800]
        
        # Move and remove off screen enemies
        for enemy_image, enemy_rect in enemies:
                enemy_rect.x -= enemy_speed
        enemies = [(enemy_image, enemy_rect)
                    for enemy_image, enemy_rect in enemies if enemy_rect.right > 0]

        # Move and remove off screen powerups
        for powerup_image, powerup_rect in active_powerups:
            powerup_rect.x -= powerup_speed
        active_powerups = [(pi, pr) for pi, pr in active_powerups if pr.right > 0]

        # Spawn Enemies
        if current_time - last_enemy_spawn_time >= spawn_time:
            enemy_image = random.choice(enemy_images)
            enemy_rect = enemy_image.get_rect()
            enemy_rect.x = (WIDTH + enemy_rect.width)
            lane = random.randint(1, 3)
            if lane == 1:
                enemy_rect.y = 0
            elif lane == 2:
                enemy_rect.y = (HEIGHT // 2 - (enemy_rect.height // 2))
            else:
                enemy_rect.y = (HEIGHT - (enemy_rect.height))
            enemies.append((enemy_image, enemy_rect))
            last_enemy_spawn_time = current_time
            print(enemies)

        # Spawn Powerups
        if current_time - last_powerup_time >= spawn_time_powerup:
            powerup_image = random.choice(powerup_images)
            powerup_rect = powerup_image.get_rect()
            powerup_rect.x = WIDTH + powerup_rect.width
            powerup_rect.y = random.randint(0, HEIGHT - powerup_rect.height)
            active_powerups.append((powerup_image, powerup_rect))
            last_powerup_time = current_time

        # Update score
        score_text = info_font.render(f"{score}", True, "white")
        if lives < 1:
            game_over = True

        # Update Lives and Level up
        lives_text = info_font.render(f"{lives}", True, 'white')
        if score > 5 and current_level == 1:
            current_level = 2
            spawn_time = 2500
            BACKGROUND_SCROLL_SPEED = 12
            pygame.mixer.music.load(os.path.join("assets", "sounds", "level_2.mp3"))
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play()
        if score > 10 and current_level == 2:
            current_level = 3
            spawn_time = 2000
            BACKGROUND_SCROLL_SPEED = 16
            pygame.mixer.music.load(os.path.join("assets", "sounds", "level_3.mp3"))
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play()
        if score > 15 and current_level == 3:
            current_level = 4
            spawn_time = 1500
            BACKGROUND_SCROLL_SPEED = 20
            pygame.mixer.music.load(os.path.join("assets", "sounds", "level_4.mp3"))
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play()
        if score > 20 and current_level == 4:
            current_level = 5
            spawn_time = 1000
            BACKGROUND_SCROLL_SPEED = 24
            pygame.mixer.music.load(os.path.join("assets", "sounds", "level_5.mp3"))
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play()

        # Update the heart animation
        if current_time - last_frame_time >= frame_delay:
            current_frame = (current_frame + 1) % len(heart_frames)
            last_frame_time = current_time

        # Draw surfaces 
        screen.blit(background, background_rect_one)
        screen.blit(background, background_rect_two)
        screen.blit(player, player_rect)
        for bullet_image, bullet_rect in bullets:
            screen.blit(bullet_image, bullet_rect)
        for enemy_image, enemy_rect in enemies:
            screen.blit(enemy_image, enemy_rect)
        for powerup_image, powerup_rect in active_powerups:
            screen.blit(powerup_image, powerup_rect)
        screen.blit(spaceship, spaceship_rect)
        screen.blit(score_text, (80, 40))
        screen.blit(heart_frames[current_frame], heart_rect)
        screen.blit(lives_text, (80, 540))

        # Collision detection
        for enemy_image, enemy_rect in enemies:
            if enemy_rect.colliderect(player_rect):
                lives -= 1
                boom.play()
                enemies.remove((enemy_image, enemy_rect))
                break
            for bullet_image, bullet_rect in bullets:
                    if enemy_rect.colliderect(bullet_rect) and enemy_rect.right < 800:
                        score += 1
                        enemies.remove((enemy_image, enemy_rect))
                        bullets.remove((bullet_image, bullet_rect))

        # Powerup collision
        for powerup_image, powerup_rect in active_powerups:
            if powerup_rect.colliderect(player_rect):
                if powerup_image == extra_life:
                    lives += 1
                elif powerup_image == rapid_fire:
                    bullet_cooldown = 200
                elif powerup_image == invincible:
                    lives += 3
                active_powerups.remove((powerup_image, powerup_rect))
                break
    
    else:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            game_over = False
        screen.fill("black")
        enemies.clear()
        active_powerups.clear()
        bullet_cooldown = 400
        spawn_time = 3000
        current_level = 1
        lives = 3
        score = 0
        player_rect.midleft = (25, HEIGHT // 2)
        screen.blit(background, (0, 0))
        screen.blit(title_text, title_text_rect)
        screen.blit(title_image, title_image_rect)
        screen.blit(inst_text, inst_text_rect)

    # Update dispay
    pygame.display.update()
    clock.tick(FPS)

# Quit Pygame
pygame.quit()
sys.exit()

