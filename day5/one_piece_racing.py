 1i mport pygame
 import random

pygame.init()

WIDTH = 900
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("One Piece Grand Race")

clock = pygame.time.Clock()

# Player variables
player_x = 100
player_y = HEIGHT // 3
player_size = 40
player_base_speed = 5
player_speed = player_base_speed

# CPU Opponent variables
cpu_x = 100
cpu_y = (HEIGHT // 3) * 2
cpu_speed = 4

# Devil Fruit Power-up variables
fruit_size = 30
fruit_x = random.randint(200, WIDTH - 100)
fruit_y = random.randint(50, HEIGHT - 50)
fruit_active = True

# Power-up timer variables
powerup_timer = 0
powerup_duration = 180  # Lasts for 3 seconds at 60 FPS

font = pygame.font.SysFont(None, 36)

running = True

while running:

    # 1. Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Player Movement (Arrow Keys)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed
    if keys[pygame.K_UP] and player_y > 0:
        player_y -= player_speed
    if keys[pygame.K_DOWN] and player_y < HEIGHT - player_size:
        player_y += player_speed

    # 3. CPU Movement Logic
    cpu_x += cpu_speed
    if cpu_x > WIDTH:
        cpu_x = -player_size

    # 4. Collision Detection (Player collecting Devil Fruit)
    if fruit_active:
        # Simple bounding-box collision check between player and fruit
        if (player_x < fruit_x + fruit_size and
            player_x + player_size > fruit_x and
            player_y < fruit_y + fruit_size and
            player_y + player_size > fruit_y):
            
            # Power up the player (e.g., Gomu Gomu Speed Boost!)
            player_speed = player_base_speed * 2
            fruit_active = False
            powerup_timer = powerup_duration

    # Handle Power-up Expiration Timer
    if powerup_timer > 0:
        powerup_timer -= 1
        if powerup_timer == 0:
            player_speed = player_base_speed # Reset speed back to normal
            # Respawn fruit somewhere else on the map
            fruit_x = random.randint(200, WIDTH - 100)
            fruit_y = random.randint(50, HEIGHT - 50)
            fruit_active = True

    # 5. Drawing / Rendering
    screen.fill((50, 150, 255))

    # Draw Player (Red)
    pygame.draw.rect(screen, (255, 50, 50), (player_x, player_y, player_size, player_size))

    # Draw CPU Opponent (Green)
    pygame.draw.rect(screen, (50, 255, 50), (cpu_x, cpu_y, player_size, player_size))

    # Draw Devil Fruit Power-up (Purple circle) if active
    if fruit_active:
        pygame.draw.circle(screen, (180, 50, 220), (fruit_x + fruit_size // 2, fruit_y + fruit_size // 2), fruit_size // 2)

    # Render Instructions / Status
    status_text = f"Speed Boost Active: {powerup_timer > 0}"
    text = font.render(status_text, True, (255, 255, 255))
    screen.blit(text, (20, 20))

    # 6. Update Display
    pygame.display.update()
    clock.tick(60)

pygame.quit()