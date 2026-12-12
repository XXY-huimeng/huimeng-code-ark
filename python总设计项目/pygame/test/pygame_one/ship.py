import pygame
import sys
class Ship():
    def __init__(self,ai_game):
        self.screen=ai_game.screen
        self.screen_rect=ai_game.screen.get_rect()
        self.image=pygame.image.load(r'D:\python总设计项目\pygame\test\pygame_one\png\ship.png')
        self.image_rect=self.image.get_rect()
        self.image_rect.midbottom=self.screen_rect.midbottom
        

   
    

    def blited(self):
        self.screen.blit(self.image,self.image_rect)