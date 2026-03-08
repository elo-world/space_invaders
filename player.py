import pygame

from config import *

class Player(pygame.sprite.Sprite):
    def __init__(self):
        self.max_health = 3
        self.health = self.max_health

        self.move_right = False
        self.move_left = False

        self.speed = 4

        self.image = pygame.transform.scale(pygame.image.load('sprites/player.png'), (30,30))
        self.rect = self.image.get_rect()
        self.rect.y = screen_height - self.image.get_height() - 10
        self.rect.x = screen_width / 2 - self.image.get_width() / 2
    
    def degat(self):
        self.health -= 1

    def move_player(self):
        if self.move_right == True:
            self.rect.x += self.speed
        
        if self.move_left == True:
            self.rect.x += - self.speed
        
        if self.rect.x + self.image.get_width() >= screen_width:
            self.rect.x += - self.speed
        
        if self.rect.x <= 0:
            self.rect.x += self.speed