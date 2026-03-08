from monster import Monster
import pygame
from config import *

class Projectile(pygame.sprite.Sprite):
    def __init__(self, game, player):
        super().__init__()
        self.speed = 4
        self.delay = 0

        self.game = game
        self.player = player

        self.image = pygame.image.load('sprites/projectile.png')
        self.image = pygame.transform.scale(self.image, (self.image.get_width() * 2, self.image.get_height() * 2))
        self.rect = self.image.get_rect()
        self.rect.y = screen_height - self.image.get_height() - 10
        self.rect.x = self.player.rect.x + self.player.image.get_width() / 2
    
    def shoot(self):
        self.rect.y -= self.speed
        for monster in self.game.all_monsters:
            if pygame.sprite.collide_rect(monster, self):
                monster.degat()
                self.game.all_projectiles.remove(self)
        if self.rect.y < 20:
            self.game.all_projectiles.remove(self)