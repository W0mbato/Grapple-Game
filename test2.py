'''
Created on Sep 10, 2025

@author: blake
'''
import pygame
import math

pygame.init()

screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Point to Mouse")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

player_original_image = pygame.Surface((50, 50), pygame.SRCALPHA)
player_original_image.fill(BLUE)
player_original_image.set_colorkey((0,0,0))
pygame.draw.polygon(player_original_image, WHITE, [(0, 50), (25, 0), (50, 50)])

player_rect = player_original_image.get_rect(center=(screen_width // 2, screen_height // 2))
player_image = player_original_image.copy()

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    mouse_pos = pygame.mouse.get_pos()
    player_pos = player_rect.center

    rel_x, rel_y = mouse_pos[0] - player_pos[0], mouse_pos[1] - player_pos[1]
    angle = math.degrees(math.atan2(-rel_y, rel_x))

    player_image = pygame.transform.rotate(player_original_image, angle)
    player_rect = player_image.get_rect(center=player_rect.center)

    screen.fill((0, 0, 0))
    screen.blit(player_image, player_rect)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
