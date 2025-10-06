import pygame
import math

screen = pygame.display.set_mode((500, 500))

grapple = pygame.image.load("grapple.png")
grapple = pygame.transform.scale(grapple, (60, 40))
grapple_rect = grapple.get_rect(center=(250, 250))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    mouse_x, mouse_y = pygame.mouse.get_pos()
    
    grapple_rot = pygame.transform.rotate(grapple, math.atan2(mouse_x - grapple_rect.centerx, mouse_y-grapple_rect.centery)*180/math.pi+260)
    grapple_rect = grapple_rot.get_rect(center=(grapple_rect.center))
    
    screen.fill("white")
    screen.blit(grapple_rot, grapple_rect)
    print("Rot: "+str(grapple_rot)+'\n'+"Rect: "+ str(grapple_rect))
    
    pygame.display.flip()
    
pygame.quit()