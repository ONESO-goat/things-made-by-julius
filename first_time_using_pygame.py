import pygame
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Moving Square")

x, y = 400, 300

speed = 5
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: 
        x -= speed
    if keys[pygame.K_RIGHT]: 
        x += speed
    if keys[pygame.K_UP]:    
        y -= speed
    if keys[pygame.K_DOWN]: 
        y += speed

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (255, 200, 0), (x, y, 50, 50))
    pygame.display.flip()

    clock.tick(60)
pygame.quit()


