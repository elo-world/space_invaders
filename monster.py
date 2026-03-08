
import pygame, random

from config import *

class Image(pygame.sprite.Sprite):
    def __init__(self, name):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(f'sprites/{name}.png'), (30, 30))

class Monster(Image):
    def __init__(self, game, posy, posx, name):
        super().__init__(name)
        self.game = game
        self.posx = posx
        self.posy = posy

        self.delay_to_shoot = 0
        self.max_delay_to_shoot = random.randint(10, 30)
        self.delay = 0
        self.max_delay = 5

        self.rect = self.image.get_rect()
        self.rect.x = self.posx
        self.rect.y = self.posy

        self.speed_x = (self.image.get_width() + 10) / 2
        self.speed_y = self.image.get_height() / 2
    
    def degat(self):
        self.health -= 1
        if self.health == 0:
            self.game.score += self.name
            self.game.all_monsters.remove(self)
    
    def movement(self):
        self.delay += 0.1

        if self.delay >= self.max_delay:
            self.delay = 0
            self.rect.x += self.speed_x

    def check_border_screen_width(self):
        if self.rect.x + self.image.get_width() >= screen_width or self.rect.x <= 0:
            for monster in self.game.all_monsters:
                monster.change_direction()
    
    def check_border_screen_height(self):
        if self.rect.y + self.image.get_height() * 2 >= screen_height or pygame.sprite.collide_rect(self, self.game.player):
            self.game.stop = True

    def change_direction(self):
        self.rect.y += self.speed_y
        self.speed_x = - self.speed_x
        self.rect.x += self.speed_x

class Monster_basic(Monster):
    def __init__(self, game, posy, posx, name):
        super().__init__(game, posy, posx, name)
        self.health = 1
        self.name = 1
        self.shoot_active = False

class Monster_boss(Monster):
    def __init__(self, game, posy, posx, name):
        super().__init__(game, posy, posx, name)
        self.health = 2
        self.name = 2
        self.shoot_active = False

class Monster_boss_3(Monster):
    def __init__(self, game, posy, posx, name):
        super().__init__(game, posy, posx, name)
        self.health = 1
        self.name = 3
        self.shoot_active = True
    
    def shoot(self):
        self.game.spawn_projectiles_monsters(self)

class Monster_boss_4(Monster):
    def __init__(self, game, posy, posx, name):
        super().__init__(game, posy, posx, name)
        self.health = 2
        self.name = 3
        self.shoot_active = True
    
    def shoot(self):
        self.game.spawn_projectiles_monsters(self)