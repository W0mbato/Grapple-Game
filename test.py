import sys, pygame, math;
from pygame.locals import *;
spaceship = pygame.image.load("pentagon1.png")
space_ship = pygame.transform.scale(spaceship, (100, 100))

pygame.init()
screen = pygame.display.set_mode((800, 600))

clock = pygame.time.Clock()
while True:
    screen.fill("white")
    
    
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            
            
    pos = pygame.mouse.get_pos()
    
    
    angle = 360-math.atan2(pos[1]-300,pos[0]-400)*180/math.pi
    
    
    rotimage = pygame.transform.rotate(space_ship,angle)
    
    
    rect = rotimage.get_rect(center=(400,300))
    
    
    screen.blit(rotimage,rect) #I need space_ship to rotate towards my cursor
    
    
    pygame.display.update()
