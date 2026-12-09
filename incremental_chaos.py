import pygame

WIDTH, HEIGHT = 800, 600
fps = 60
title = "incremental chaos"

black = (0, 0, 0)
white = (255, 255, 255)
grey = (178, 190, 181)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(title)
clock = pygame.time.Clock()

class Grid:
    def __init__(width,hight):
        self.x = 1

class Player:
    def __init__(self,x,y,width,hight,color):
        self.x = x
        self.y = y
        self.color = color
        self.rect = pygame.Rect(x,y,width,hight)

#loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    
    screen.fill(black)    
    pygame.display.flip()
    clock.tick(fps)

# --- Cleanup ---
pygame.quit()
