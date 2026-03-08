import pygame

from config import *

class Projectile_monster(pygame.sprite.Sprite):
    def __init__(self, game, monster):
        super().__init__()
        self.speed = 4
        self.delay = 0

        self.game = game
        self.monster = monster

        self.image = pygame.image.load('sprites/projectile_monster.png')
        self.image = pygame.transform.scale(self.image, (self.image.get_width() * 2, self.image.get_height() * 2))
        self.rect = self.image.get_rect()
        self.rect.y = self.monster.rect.y + self.monster.image.get_height()
        self.rect.x = self.monster.rect.x + self.monster.image.get_width() / 2
    
    def shoot(self):
        self.rect.y += self.speed
        if pygame.sprite.collide_rect(self.game.player, self):
            self.game.player.degat()
            self.game.all_projectiles_monsters.remove(self)
            
        if self.rect.y + self.image.get_height() > screen_height:
            self.game.all_projectiles_monsters.remove(self)