import pygame

from config import *
from player import *
from monster import *
from projectile import *
from projectile_monster import *

class Game():
    def __init__(self):
        pygame.init()
        self.font = pygame.font.Font('pixelpolice.ttf', 15)
        
        self.row = 3

        self.hard = False
        self.cheat = False
        self.name_cheat = ''
        self.cheat_liste = ['hard', '100life', 'not_delay']

        self.running = False
        self.prepare = False

        self.stop = False

        self.ajout = 0
        
        self.level = 11
        self.highscore = 0

        self.player_plus_health = False
        self.score = 0
        self.score_style = ''
        
        self.max_delay_to_recharge = 3
        self.delay_to_recharge = 0
        self.delay_to_level = 0
        self.delay_to_game_over = 0
        self.delay_to_shoot = 0

        self.verification = False

        self.rafale = False
        self.rafale_shoot = False
        self.recharge = False
        self.player = Player()
 
        self.all_projectiles = pygame.sprite.Group()
        self.all_monsters = pygame.sprite.Group()
        self.all_projectiles_monsters = pygame.sprite.Group()

    def verif_cheat(self):
        for cheat in self.cheat_liste:
            if self.name_cheat == self.cheat_liste[0]:
                self.hard = True
                self.verification = True
            elif self.name_cheat == self.cheat_liste[1]:
                self.player.health = 100
                self.player_plus_health = True
                self.verification = True
            elif self.name_cheat == self.cheat_liste[2]:
                self.rafale = True
                self.verification = True
            else:
                self.hard = False
                self.player.health = 3
                self.delay_to_recharge = 3
                self.verification = False

    def prepare_to_play(self):
        if self.level < 12:
            # SPAWN MONSTER
            if self.level > 8 and self.level < 11:
                self.row = 4
            if self.level == 11:
                self.row = 5

            for i in range(0, self.row):
                for j in range(0, COLUMN):
                    if tilemap[self.level][i][j] == 1:
                        self.spawn_monster(Monster_basic(self, i * 30 + 20, j * 30 + 10, 'monster_simple'))
                    elif tilemap[self.level][i][j] == 2:
                        self.spawn_monster(Monster_boss(self, i * 30 + 20, j * 30 + 10, 'monster_dure'))
                    elif tilemap[self.level][i][j] == 3:
                        self.spawn_monster(Monster_boss_3(self, i * 30 + 20, j * 30 + 10, 'monster_boss+'))
                    elif tilemap[self.level][i][j] == 4:
                        self.spawn_monster(Monster_boss_4(self, i * 30 + 20, j * 30 + 10, 'monster_boss++'))
                    else:
                        pass
        else:
            self.row = 3
            self.level = 1
            self.ajout += 1
            self.prepare_to_play()
        
        self.game_over = False
        
    def spawn_projectiles_monsters(self, monster):
        self.all_projectiles_monsters.add(Projectile_monster(self, monster))
    
    def spawn_monster(self, name):
        self.all_monsters.add(name)

    def spawn_projectile(self):
        self.all_projectiles.add(Projectile(self, self.player))

    def styliser_le_(self, nom_var):
        if len(str(nom_var)) == 1:
            self.score_style = '00'
        if len(str(nom_var)) == 2:
            self.score_style = '0'
        if len(str(nom_var)) >= 3:
            self.score_style = ''

    def reset(self):
        if self.score > self.highscore:
            self.highscore = self.score
        if self.hard == True and self.level >= 1:
            self.level = 1
            self.row = 3
        self.prepare = False
        self.stop = False
        if self.player_plus_health == False:
            self.player.health = 3
        else:
            self.player.health = 100
        self.delay_to_level = 0
        self.delay_to_game_over = 0
        
        for monster in self.all_monsters:
            self.all_monsters.remove(monster)
        for projectile in self.all_projectiles:
            self.all_projectiles.remove(projectile)
        for projectile_monster in self.all_projectiles_monsters:
            self.all_projectiles_monsters.remove(projectile_monster)
    
    def play(self):
        # BAGROUND
        screen.fill((0,0,0))

        # INFORMATION
            # LIGNE BLANCHE  
        pygame.draw.rect(screen, (255,255,255), (0, 20, screen_width, 3))
        
            # STYLISER LE SCORE
        self.styliser_le_(self.score)
        
            # SCORE
        self.score_surface = self.font.render(f'Score: {self.score_style}{self.score}', True, (255, 255, 255))
        screen.blit(self.score_surface, (screen_width - screen_width + 10, 2))
        
            # STYLISER LE HIGHSCORE
        self.styliser_le_(self.highscore)

            # HIGHSCORE
        self.highscore_surface = self.font.render(f'Highscore: {self.score_style}{self.highscore}', True, (255, 255, 255))
        screen.blit(self.highscore_surface, (screen_width - self.highscore_surface.get_width() - 10, 2))

        self.level_surface = self.font.render(f'Level: {self.ajout * 12 + self.level}', True, (255, 255, 255))
        screen.blit(self.level_surface, (screen_width / 2 - self.highscore_surface.get_width() / 2, 2))

            # LEVEL
        if self.delay_to_level < 20:
            self.delay_to_level += 0.1
            
            self.level_surface = self.font.render(f'Level: {self.ajout * 12 + self.level}', True, (255, 255, 255))
            screen.blit(self.level_surface, (screen_width / 2 - self.level_surface.get_width() /2, screen_height / 2 - self.level_surface.get_height() / 2))

            # GAME_OVER
        if self.delay_to_game_over <= 20 and self.stop == True:
            self.delay_to_game_over += 0.1
            self.game_over_surface = self.font.render(f'GAME OVER', True, (255, 255, 255))
            screen.blit(self.game_over_surface, (screen_width / 2 - self.game_over_surface.get_width() /2, screen_height / 2 - self.game_over_surface.get_height() / 2))
        
        if self.delay_to_game_over >= 20 and self.stop == True:
            self.game_over = True
            self.reset()
            self.running = False

        # PLAYER
        screen.blit(self.player.image, self.player.rect)
        if self.stop == False:
            self.player.move_player()
            if self.player.health <= 0:
                self.stop = True
                self.delay_to_game_over = 0
        if self.rafale_shoot == True:
            self.delay_to_shoot += 0.1
            if self.delay_to_shoot >= 3:
                self.delay_to_shoot = 0
                self.spawn_projectile()

        # Projectile
        if len(self.all_projectiles) > 0:
            if self.stop == False:
                for projectile in self.all_projectiles:
                    projectile.shoot()
            self.all_projectiles.draw(screen)

        # Projectile MONSTER
        if len(self.all_projectiles_monsters) > 0:
            if self.stop == False:
                for projectile in self.all_projectiles_monsters:
                    projectile.shoot()
            self.all_projectiles_monsters.draw(screen)

        if self.recharge == False:
            self.delay_to_recharge += 0.1
            if self.delay_to_recharge >= self.max_delay_to_recharge:
                self.delay_to_recharge = 0
                self.recharge = True

        # MONSTER
        if len(self.all_monsters) > 0:
            if self.stop == False:
                for monster in self.all_monsters:   
                    if self.ajout > 0:
                        monster.max_delay = 2
                    monster.movement()
                for monster in self.all_monsters:
                    monster.check_border_screen_width()
                    monster.check_border_screen_height()
                    if monster.shoot_active == True:
                        monster.delay_to_shoot += 0.1
                        if monster.delay_to_shoot >= monster.max_delay_to_shoot:
                            monster.max_delay_to_shoot = random.randint(10, 30)
                            monster.delay_to_shoot = 0
                            monster.shoot()
                self.all_monsters.draw(screen)
        else:
            if self.game_over == False:
                self.level += 1
                self.reset()
        
        rap = screen_main.get_height() / screen_height
        screen_transform = pygame.transform.scale(screen, (screen.get_width() * rap, screen.get_height() * rap))
        screen_main.blit(screen_transform, (screen_main.get_width() / 2 - screen_transform.get_width() / 2, screen_main.get_height() / 2 - screen_transform.get_height() / 2))
        pygame.draw.rect(screen_main, (255,255,255), (screen_main.get_width() / 2 - screen_transform.get_width() / 2, screen_main.get_height() / 2 - screen_transform.get_height() / 2, screen_transform.get_width(), screen_transform.get_height()), 2)

    def menu(self):
        # BAGROUND
        screen.fill((0,0,0))
        screen_main.fill((0,0,0))

        # INFORMATION
        self.information_surface = self.font.render(f'Press SPACE to start', True, (255, 255, 255))
        screen.blit(self.information_surface, (screen_width / 2 - self.information_surface.get_width() / 2, screen_height / 2))

        # CHEAT
        if self.cheat == True:
            if self.name_cheat != '':
                self.cheat_surface = self.font.render(f'{self.name_cheat}', True, (255, 255, 255))
                screen.blit(self.cheat_surface, (screen_width / 2 - self.cheat_surface.get_width() / 2, screen_height / 2 + 40))
            
            else:
                self.cheat_surface = self.font.render(f'write your cheat...', True, (255, 255, 255))
                screen.blit(self.cheat_surface, (screen_width / 2 - self.cheat_surface.get_width() / 2, screen_height / 2 + 40))
        
        if self.verification == True and self.cheat == False:
            self.cheat_surface = self.font.render(f'vérifié', True, (255, 255, 255))
            screen.blit(self.cheat_surface, (screen_width / 2 - self.cheat_surface.get_width() / 2, screen_height / 2 + 40))
        
        rap = screen_main.get_height() / screen_height
        screen_transform = pygame.transform.scale(screen, (screen.get_width() * rap, screen.get_height() * rap))
        screen_main.blit(screen_transform, (screen_main.get_width() / 2 - screen_transform.get_width() / 2,screen_main.get_height() / 2 - screen_transform.get_height() / 2))
        pygame.draw.rect(screen_main, (255,255,255), (screen_main.get_width() / 2 - screen_transform.get_width() / 2, screen_main.get_height() / 2 - screen_transform.get_height() / 2, screen_transform.get_width(), screen_transform.get_height()), 2)