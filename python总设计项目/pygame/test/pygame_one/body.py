import pygame
import sys
from setting import Setting
from ship import Ship
class Main:
    def __init__(self):
        pygame.init()
        self.setting=Setting()
        self.screen=pygame.display.set_mode((self.setting.screen_width,self.setting.screen_longth))
        pygame.display.set_caption('ship game')
        self.clock=pygame.time.Clock()
        self.ship=Ship(self)
        self.moving_right=False
        self.moving_left=False

    def updata(self):
        if self.moving_right and self.ship.image_rect.x < 1148:
                self.ship.image_rect.x += self.setting.ship_speed
        if self.moving_left and self.ship.image_rect.x > 0:
                self.ship.image_rect.x -= self.setting.ship_speed
        
    def _check_event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_KEYDOWN_event(event)
            elif event.type == pygame.KEYUP:
                self._check_KEYUP_event(event)

    def _check_KEYDOWN_event(self,event):
        if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
            self.moving_right=True
        if event.key == pygame.K_a or event.key == pygame.K_LEFT:
            self.moving_left=True
        if event.key == pygame.K_q:
             sys.exit()
   
    def _check_KEYUP_event(self,event):
        if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
            self.moving_right=False
        if event.key == pygame.K_a or event.key == pygame.K_LEFT:
            self.moving_left=False
        
    
        

    def _updata_screen(self):
        self.screen.fill(self.setting.bg_color)
        self.ship.blited()
        pygame.display.flip()

    def run_game(self):
        while True:
            self._check_event()
            self.updata()
            self._updata_screen()
            self.clock.tick(60)

if __name__ == "__main__":
    ai=Main()
    ai.run_game()