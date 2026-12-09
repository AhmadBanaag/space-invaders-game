import pygame

class Ship:

    def __init__(self, screen, game_settings):
        self.screen = screen
        self.game_settings = game_settings

        self.image = pygame.image.load('spacecraft.bmp')
        self.image = pygame.transform.scale_by(self.image, 0.3) # Shrink size
        self.rect = self.image.get_rect()
        self.screen_rect = self.screen.get_rect()

        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

        self.center = float(self.rect.centerx)

        self.moving_right = False
        self.moving_left = False

    def update(self):
        if self.moving_right and self.rect.right <  self.screen_rect.right:
            self.center += self.game_settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.center -= self.game_settings.ship_speed

        self.rect.centerx = self.center

    def blitme(self):
        self.screen.blit(self.image, self.rect)