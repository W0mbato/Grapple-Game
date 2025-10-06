import asyncio
import pygame
pygame.init()

screen = pygame.display.set_mode((1000, 900))
pygame.display.set_caption("Shapeshifters - Level Editor")

circle1 = pygame.image.load("circle1.png")
circle1 = pygame.transform.scale(circle1, (70, 70))
circle_fit1 = pygame.image.load("circle_fit1.png")
circle_fit1 = pygame.transform.scale(circle_fit1, (70, 70))
pentagon1 = pygame.image.load("pentagon1.png")
pentagon1 = pygame.transform.scale(pentagon1, (90, 90))

class Part:
    def __init__(self, type, x, y):
        self.type = type
        self.x = x
        self.y = y
        
        

length = input("Segments Long: ")
with open("level1.txt", "w") as file:
    file.write(length + '\n')
        

async def main():
    global length
    length = int(length)
    
    running = True 
    while running:
        if not length == 0:
            length = length - 1
            addit = input("What Block(nothing, wall_one, wall_two, wall_three, wall_four, wall_five, circle_detector, circle_door, jump_pad, pentagon_detector, pentagon_door, riddle: ")
            if addit == "nothing" or addit == "exit" or addit == "wall_one" or addit == "wall_two" or addit == "wall_three" or addit == "wall_four" or addit == "wall_five" or addit == "circle_detector" or addit == "circle_door" or addit == "jump_pad" or addit == "pentagon_detector" or addit == "pentagon_door" or addit == "riddle":
                with open("level1.txt", "a") as file:
                    if addit == "nothing":
                        file.write("0" + '\n')
                    
                    if addit == "exit":
                        running = False
                    if addit == "wall_one":
                        file.write("w1" + '\n')
                    if addit == "wall_two":
                        file.write("w2" + '\n')
                    if addit == "wall_three":
                        file.write("w3" + '\n')
                    if addit == "wall_four":
                        file.write("w4" + '\n')        
                    if addit == "wall_five":
                        file.write("w5" + '\n')    
                          
                    if addit == "circle_detector":
                        file.write("c1" + '\n')       
                    if addit == "circle_door":
                        file.write("c2" + '\n')       
                    if addit == "jump_pad":
                        file.write("b1" + '\n')       
                    if addit == "pentagon_detector":
                        file.write("p1" + '\n')       
                    if addit == "pentagon_door":
                        file.write("p2" + '\n')    
                    if addit == "riddle":
                        file.write("r1" + '\n')                            
                

            else:
                addit = input("That is not a Valid Block, Try Again(wall_one, wall_two, wall_three, wall_four, wall_five, circle_detector, circle_door, jump_pad, pentagon_detector, pentagon_door, riddle: ")
        
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            pass
        if keys[pygame.K_LEFT]:
            pass
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()
        await asyncio.sleep(0)
                
if __name__ == "__main__":
    asyncio.run(main())
    