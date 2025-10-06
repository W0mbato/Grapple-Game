import asyncio
import pygame
import math
from random import randint
import json
pygame.init()

screen = pygame.display.set_mode((1000, 900))
pygame.display.set_caption("Shapeshifters - Entry")

intro = pygame.image.load("speech1.png").convert_alpha()
player = pygame.image.load("player.png").convert_alpha()
player = pygame.transform.scale(player, (100, 200))
player_mask = pygame.mask.from_surface(player)
lever = pygame.image.load("lever.png").convert_alpha()
lever = pygame.image.load("lever.png").convert_alpha()
lever = pygame.transform.scale(lever, (115, 150))
flipped_lever = pygame.image.load("lever_flipped.png")
flipped_lever = pygame.transform.scale(flipped_lever, (115, 150))
lever_mask = pygame.mask.from_surface(lever)
circle_door = pygame.image.load("circle_door.png").convert_alpha()
circle_door = pygame.transform.scale(circle_door, (400, 400))
circle_door_mask = pygame.mask.from_surface(circle_door)
pentagon1 = pygame.image.load("pentagon1.png").convert_alpha()
pentagon1 = pygame.transform.scale(pentagon1, (90, 90))
ground = pygame.image.load("ground.png").convert_alpha()
ground = pygame.transform.scale(ground, (1000, 550))
credits = pygame.image.load("credits.png").convert_alpha()
credits = pygame.transform.scale(credits, (1000, 900))
enemy_lev1 = pygame.image.load("enemy.png")
enemy_lev1 = pygame.transform.scale(enemy_lev1, (100, 100))
lava = pygame.image.load("chase_ball.png")
lava = pygame.transform.scale(lava, (600, 600))
game_over = pygame.image.load("gameover.png")
exit_door = pygame.image.load("closed_door.png")
exit_door = pygame.transform.scale(exit_door, (200, 200))
exit_door_mask = pygame.mask.from_surface(exit_door)
grapple = pygame.image.load("grapple.png")
grapple = pygame.transform.scale(grapple, (110, 90))
grapple_rect = grapple.get_rect(center=(110, 750))
grap = pygame.image.load("grapple_plat.png")
grap_mask = pygame.mask.from_surface(grap)
cursor = pygame.image.load("crosshair.png")
cursor = pygame.transform.scale(cursor, (60, 60))
cursor_mask = pygame.mask.from_surface(cursor)
pygame.mouse.set_visible(0)
end = pygame.image.load("end.png")
end = pygame.transform.scale(end, (1000, 500))
#grapple = grapple.get_rect(center=(6, 690))
pygame.mixer.music.load('crazy.ogg')
pygame.mixer.music.play(-1)

clock = pygame.time.Clock()

player_coords = [6, 690]
player_form = "circle"
mouse_offset = pygame.mouse.get_pos()
appendages = []
level = 1
jump_height = 21
jump_amount = jump_height - 1

intro_animation_frame = 1
intro_multiplier = 1
grappling = False

blocks = []
enemies = []
background_segments = []
open_links = []
no_load = False

r = 180
b = 250
g = 250
day = True
over = True
credits_transpar = 0
lava_coords = [-1000, 300]

class Background:
    def __init__(self, type, x, spread):
        self.type = type
        self.x = x
        self.spread = spread
    def move(self, speed):
        self.x = self.x + speed
        if self.x < -40:
            if self.spread == False:
                self.spread = True
                background = Background("grass", 960, False)
                background_segments.append(background)
    def draw(self):
        mouse_offset = pygame.mouse.get_pos()
        if self.type == "grass":
            screen.blit(ground, (self.x+100-mouse_offset[0]/5, 500+100-mouse_offset[1]/5))

class Block:
    def __init__(self, type, name, x, y, link, state, rect):
        self.type = type
        self.name = name
        self.x = x
        self.y = y
        self.link = link
        self.state = state
        self.rect = rect
    def react(self):
        global lever, circle_door
        if self.link in open_links:
            if self.name == "circle_lever":
                self.state = "flipped"
            if self.name == "circle_door":
                self.y = self.y - 5
                if self.y < 0:
                    blocks.remove(self)
                    self.link = 0
    def draw(self):
        mouse_offset = pygame.mouse.get_pos()
        if self.type == "block":
            if self.name == "circle_lever":
                if self.state == "unflipped":
                    screen.blit(lever, (self.x+100-mouse_offset[0]/5, self.y+100-mouse_offset[1]/5))
                else:
                    screen.blit(flipped_lever, (self.x+100-mouse_offset[0]/5, self.y+100-mouse_offset[1]/5))
            if self.name == "circle_door":
                screen.blit(circle_door, (self.x+100-mouse_offset[0]/5, self.y+100-mouse_offset[1]/5))
            if self.name == "exit_door":
                screen.blit(exit_door, (self.x+100-mouse_offset[0]/5, self.y+100-mouse_offset[1]/5))
            if self.name == "grap":
                screen.blit(grap, (self.x+100-mouse_offset[0]/5, self.y+100-mouse_offset[1]/5))
                self.rect = grap.get_rect(topleft=(self.x,self.y))
            if self.name == "win":
                screen.blit(end, (50, 100))
    def broadcast(self):
        if not self.link in open_links:
            open_links.append(self.link)
            
class Enemy:
    def __init__(self, type, name, x, y):
        self.type = type
        self.name = name
        self.x = x
        self.y = y
    def draw(self):
        mouse_offset = pygame.mouse.get_pos()
        if self.type == "enemy":
            if self.name == "lev1":
                screen.blit(enemy_lev1, (self.x+100-mouse_offset[0]/5, self.y+100-mouse_offset[1]/5))

class Appendage:
    def __init__(self, type, anim, inventory):
        self.type = type
        self.anim = anim
        self.inventory = inventory
    def attack(self):
        pass
    def draw(self):
        pass
    
left_hand = Appendage("hand_l", "punch", "empty")
right_hand = Appendage("hand_r", "punch", "empty")
left_foot = Appendage("foot_l", "kick", "empty")
right_foot = Appendage("foot_r", "kick", "empty")

with open("level1.json", "r") as file:
        # p = block(line, 0)
        # blocks.append(p)
    data = json.load(file)
    for piece in data["blocks"]:
        p = Block(piece["type"], piece["name"], piece["x"], piece["y"], piece["link"], piece["state"], None)
        blocks.append(p)
exit = Block("block", "exit_door", 4000, 500, 0, "closed", None)
blocks.append(exit)
background = Background("grass", 0, False)
background_segments.append(background)

def load_level_two():
    global no_load, player_coords, open_links, blocks, enemies, background_segments
    open_links = []
    blocks.clear()
    enemies.clear()
    background_segments.clear()
    with open("level2.json", "r") as file:
        data = json.load(file)
    for piece in data["blocks"]:
        p = Block(piece["type"], piece["name"], piece["x"], piece["y"], piece["link"], piece["state"], None)
        blocks.append(p)
    exit = Block("block", "exit_door", 2000, 500, 0, "closed", None)
    blocks.append(exit)
    background = Background("grass", 0, False)
    background_segments.append(background)
    player_coords[0] = 6
    no_load = False
    exit_door_mask = pygame.mask.from_surface(exit_door)
    player_mask = pygame.mask.from_surface(player)

def load_level_three():
    global player_coords, open_links, blocks, enemies, background_segments
    open_links = []
    blocks.clear()
    enemies.clear()
    background_segments.clear()
    with open("level3.json", "r") as file:
        data = json.load(file)
    for piece in data["blocks"]:
        p = Block(piece["type"], piece["name"], piece["x"], piece["y"], piece["link"], piece["state"], None)
        blocks.append(p)
    background = Background("grass", 0, False)
    background_segments.append(background)
    player_coords[0] = 6

async def main():
    global exit, no_load, grap_mask, cursor_mask, grappling, grapple_rect, grapple, clock, player_coords, jump_amount, intro_animation_frame, intro_multiplier, intro, day_frame, r, b, g, day, credits_transpar, move_effects, level_timer, level
    
    running = True 
    while running:
        
        deltatime = clock.tick(60) / 1000
        
        mouse_offset = pygame.mouse.get_pos()
        
        if day == True:
            r = r - 5 * deltatime
            b = b - 5 / 5 * deltatime
            g = g - 5 / 10 * deltatime
        else:
            r = r + 5 * deltatime
            b = b + 5 / 5 * deltatime
            g = g + 5 / 10 * deltatime
        
        if r < 5 or b < 5 or g < 5:
            day = False
        if r > 250 or b > 250 or g > 250:
            day = True
        
        if not intro_animation_frame > 10 * intro_multiplier and intro_multiplier:
            if intro_multiplier < 7:
                intro_animation_frame = intro_animation_frame + 3 * deltatime
        else:
            if intro_multiplier < 7:
                intro_multiplier = intro_multiplier + 1
            if intro_multiplier == 2:
                intro = pygame.image.load("speech1.png")
            if intro_multiplier == 3:
                intro = pygame.image.load("speech2.png")
            if intro_multiplier == 4:
                intro = pygame.image.load("speech3.png")
        noncollision_count = 0
                
        keys = pygame.key.get_pressed()
        if grappling == False:
            if keys[pygame.K_d]:
                for block in blocks:
                    if not player_mask.overlap(circle_door_mask, (block.x-player_coords[0], block.y-player_coords[1])) and block.name == "circle_door":
                        noncollision_count = noncollision_count + 1
                    if not block.name == "circle_door":
                        noncollision_count = noncollision_count + 1
                    
            if noncollision_count == len(blocks):
                for block in blocks:
                    block.x = block.x - 250 * deltatime
                for background in background_segments:
                    background.move(0 - 250 * deltatime)
                for enemy in enemies:
                    enemy.x = enemy.x - 250 * deltatime
                lava_coords[0] = lava_coords[0] - 250 * deltatime
            
        for block in blocks:
            if block.name == "exit_door":
                if player_mask.overlap(exit_door_mask, (block.x-player_coords[0], block.y-player_coords[1])):
                    if no_load == False:
                        level_timer = 0
                        level = level + 1
                        if level == 2:
                            load_level_two()
                        else:
                            load_level_three()
        

        if grappling == False:            
            if keys[pygame.K_a]:
                for block in blocks:
                    block.x = block.x + 250 * deltatime
                for background in background_segments:
                    background.move(250 * deltatime)
                for enemy in enemies:
                    enemy.x = enemy.x + 4
                lava_coords[0] = lava_coords[0] + 250 * deltatime
        if keys[pygame.K_w]:
            if jump_amount == 0-jump_height-1:
                jump_amount = jump_height-1
            
        if not jump_amount == 0 - jump_height -1:
            player_coords[1] = player_coords[1] - jump_amount
            jump_amount = jump_amount - 1
            if jump_amount == 0 - jump_height:
                jump_amount = 0 - jump_height -1
                
        for block in blocks:
            if keys[pygame.K_e]:
                if player_mask.overlap(lever_mask, (block.x-player_coords[0], block.y-player_coords[1])):
                    if block.name == "circle_lever":
                        block.broadcast()
            block.react()
        
        screen.fill((r, b, g))
        pygame.draw.rect(screen, (43, 166, 66), (0 - mouse_offset[0]/5, 700 - mouse_offset[1]/5, 1500, 500))
        
        mouse_pos = pygame.mouse.get_pos()
       # pygame.draw.rect(screen, (43, 166, 66), (100 - mouse_offset[0]/5, 700 - mouse_offset[1]/5, 1000, 300))
        grapple_rot = pygame.transform.rotate(grapple, math.atan2(mouse_pos[0] - grapple_rect.centerx, mouse_pos[1]-grapple_rect.centery)*180/math.pi+260)
        grapple_rect = grapple_rot.get_rect(center=(player_coords[0]+110,player_coords[1]+70))
     #   screen.blit(ground, (0, 500))
        for background in background_segments:
            background.draw()
        # screen.blit(speech1, (400, 400))
        
        for block in blocks:
            block.draw()
            
        for enemy in enemies:
            enemy.draw()
        #screen.blit(player, (6, 753))
        #screen.blit(pentagon1, (0, 810))
        #screen.blit(circle_fit1, (0, 0))
        screen.blit(intro, (250, -100))
                
        screen.blit(player, (player_coords[0]+100-mouse_offset[0]/5, player_coords[1]+100-mouse_offset[1]/5))
        screen.blit(grapple_rot, (grapple_rect.x+100-mouse_offset[0]/5,grapple_rect.y+100-mouse_offset[1]/5,))
        pygame.transform.rotate(lava, 1)
        if pygame.mouse.get_pressed()[0]:
            if not grappling:
                pygame.mixer.Sound.play(pygame.mixer.Sound("shoot.ogg"))
                pygame.draw.line(screen, (0,0,0), (100+grapple_rect.x+100-mouse_offset[0]/5,grapple_rect.y+100-mouse_offset[1]/5+60), mouse_pos, 5)
                for block in blocks:
                    if block.name == "grap":
                        if grap_mask.overlap(cursor_mask, (mouse_pos[0]-block.x, mouse_pos[1]-block.y-50)):
                            grapple_start = (100+grapple_rect.x+100-mouse_offset[0]/5,grapple_rect.y+100-mouse_offset[1]/5+100)
                            grapple_end = mouse_pos
                            grappling = True
    
        if grappling:
            if player_coords[0] > grapple_end[0]:
                player_coords[0] -= 14
            if player_coords[0] < grapple_end[0]:
                player_coords[0] += 14
            if player_coords[1] > grapple_end[1]:
                player_coords[1] -= 14
            if player_coords[1] < grapple_end[1]:
                player_coords[1] += 14
            if keys[pygame.K_w]:
                grappling = False
                
        else:
            if player_coords[1] < 520:
                player_coords[1] += 14
            
           # pygame.draw.line(screen, (0,0,0), grapple_start, grapple_end, 5)
       # pygame.draw.circle(screen, (0, 0, 0), (player_coords[0]-5, player_coords[1]+80), 16)
                
        screen.blit(credits, (0, 0))
        
        credits.set_alpha(255-credits_transpar)
        
        credits_transpar = credits_transpar + 1.2
        
        screen.blit(cursor, (mouse_pos[0]-30,mouse_pos[1]-30))
        
        if game_over == True:
            screen.blit(over, (0, 0))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
        await asyncio.sleep(0)
        no_load = False
    pygame.quit()
                
if __name__ == "__main__":
    asyncio.run(main())
    