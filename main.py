import pygame, sys 

from game import *
from config import *

pygame.display.set_caption('Space Invaders')
clock = pygame.time.Clock()
g = Game()

while True:
    if g.running == True:
        if g.prepare == True:
            g.play()
        else:
            g.prepare_to_play()
            g.prepare = True
    else:
        g.menu()
    
    for event in pygame.event.get():
        #print(event)
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if g.cheat == False:
                if g.stop == False:
                    if event.key == pygame.K_RIGHT:
                        g.player.move_right = True
                    
                    if event.key == pygame.K_LEFT:
                        g.player.move_left = True
                    
                    if event.key == pygame.K_SPACE and g.recharge == True:
                        if g.rafale == False:
                            g.recharge = False
                            g.spawn_projectile()
                        else:
                            g.rafale_shoot = True
                    
                    if event.key == pygame.K_ESCAPE:
                        g.reset()
                        g.running = False
                        
                    
                    
                if g.running == False:
                    if event.key == pygame.K_SPACE:
                        g.running = True
                    if event.key == 1073742048:
                        g.cheat = True
            else:
                if event.key == 1073742048:
                    g.cheat = False

                elif event.unicode == '' and event.key != 1073742049 and event.key != 1073741881:
                    g.name_cheat += '_'

                elif event.key == pygame.K_RETURN:
                    g.verif_cheat()
                
                elif event.key == pygame.K_BACKSPACE:
                    g.name_cheat = g.name_cheat[:-1]
                else:
                    g.name_cheat += event.unicode
            
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                g.player.move_right = False
            
            if event.key == pygame.K_LEFT:
                g.player.move_left = False

            if event.key == pygame.K_SPACE and g.recharge == True:
                if g.rafale == True:
                    g.rafale_shoot = False

    clock.tick(FPS)
    pygame.display.flip()