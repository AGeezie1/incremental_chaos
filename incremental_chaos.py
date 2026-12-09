import pygame

w, h = 800, 600
fps = 60
title = "incremental chaos"

black = (0, 0, 0)
white = (255, 255, 255)
grey = (178, 190, 181)
darker_grey = (138, 150, 141)
green = (0,155,0)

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

grid = Grid(100,0,600,600,grey)

class Cell:
    def __init__(self,x,y,width,height,action,name):
        self.rect = pygame.Rect(x,y,width,height)
        self.name = name
        self.action = "none"

    def draw(self):
        if self.action == "none":
            pass


cells = []

for i in range(1,7):
    for j in range(1,7): 
        cells.append( Cell(j*100, i*100,100,100,"none",(j,i)) )

"""
for cell in cells:
    print(cell.rect.x,cell.rect.y,cell.name)
"""
class Player:
    def __init__(self,x,y,width,hight,color,moving,dashing):
        self.x = x
        self.y = y
        self.color = color
        self.rect = pygame.Rect(x,y,width,hight)
        self.moving = []
        self.dashing = False

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)

    def move(self):
        if self.moving and self.dashing == False:
            if "left" in self.moving:
                self.rect.x -= 4
            if "right" in self.moving:
                self.rect.x += 4
            if "up" in self.moving:
                self.rect.y -= 4
            if "down" in self.moving:
                self.rect.y += 4

player = Player(400,300,20,20,green, False,False)
#classes


#loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player.moving.append("left")
            if event.key == pygame.K_RIGHT:
                player.moving.append("right")
            if event.key == pygame.K_UP:
                player.moving.append("up")
            if event.key == pygame.K_DOWN:
                player.moving.append("down")
                        
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                player.moving.remove("left")
            if event.key == pygame.K_RIGHT:
                player.moving.remove("right")
            if event.key == pygame.K_UP:
                player.moving.remove("up")
            if event.key == pygame.K_DOWN:
                player.moving.remove("down")


    screen.fill(black)
    grid.draw()   


    player.draw()
    player.move()
    pygame.display.flip()
    clock.tick(fps)

# --- Cleanup ---
pygame.quit()
