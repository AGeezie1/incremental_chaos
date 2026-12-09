import pygame

w, h = 800, 600
fps = 60
title = "incremental chaos"

black = (0, 0, 0)
white = (255, 255, 255)
grey = (178, 190, 181)
darker_grey = (138, 150, 141)
pygame.init()
screen = pygame.display.set_mode((w, h))
pygame.display.set_caption(title)
clock = pygame.time.Clock()



v_lines = []
h_lines = []

for i in range(7):
    v_lines.append( (i * 100, 0) )

for i in range(7):
    h_lines.append( (0, i * 100) )



print(v_lines)
print(h_lines)

class Grid:
    def __init__(self,x,y,width,height,color):
        self.color = color
        self.rect = pygame.Rect(x,y,width,height)
        
                

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)

        # Vertical lines
        for x, y in v_lines:
            pygame.draw.rect(screen, darker_grey, (x, y, 2, 600))

        # Horizontal lines
        for x, y in h_lines:
            pygame.draw.rect(screen, darker_grey, (100, y, 600, 2))

class Cell:
    def __init__(self,x,y,width,height):
        self.x = "bro idk yet"

        
            


class Player:
    def __init__(self,x,y,width,hight,color):
        self.x = x
        self.y = y
        self.color = color
        self.rect = pygame.Rect(x,y,width,hight)


#classes
grid = Grid(100,0,600,600,grey)

#loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(black)

    
    grid.draw()   


    pygame.display.flip()
    clock.tick(fps)

# --- Cleanup ---
pygame.quit()
