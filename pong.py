import pygame

WIDTH, HEIGHT = 800, 600
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PADDLE_SPEED = 8

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 72)

left = pygame.Rect(30, 260, 10, 80)
right = pygame.Rect(760, 260, 10, 80)
ball = pygame.Rect(394, 294, 12, 12)
ball_x, ball_y = 5, 4  # ball speed in pixels per frame
left_score = 0
right_score = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move the paddles and keep them on the screen
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        left.y -= PADDLE_SPEED
    if keys[pygame.K_s]:
        left.y += PADDLE_SPEED
    if keys[pygame.K_UP]:
        right.y -= PADDLE_SPEED
    if keys[pygame.K_DOWN]:
        right.y += PADDLE_SPEED
    left.clamp_ip(screen.get_rect())
    right.clamp_ip(screen.get_rect())

    # Move the ball and bounce it off the walls and paddles
    ball.x += ball_x
    ball.y += ball_y
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_y = -ball_y
    if ball.colliderect(left):
        ball_x = 5
    if ball.colliderect(right):
        ball_x = -5

    # Score a point and start again from the middle
    if ball.right < 0 or ball.left > WIDTH:
        if ball.right < 0:
            right_score += 1
        else:
            left_score += 1
        ball.center = (WIDTH // 2, HEIGHT // 2)
        ball_x = -ball_x

    # Draw everything
    screen.fill(BLACK)
    pygame.draw.line(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))
    pygame.draw.rect(screen, WHITE, left)
    pygame.draw.rect(screen, WHITE, right)
    pygame.draw.rect(screen, WHITE, ball)
    score = font.render(f"{left_score}   {right_score}", True, WHITE)
    screen.blit(score, score.get_rect(center=(WIDTH // 2, 50)))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
