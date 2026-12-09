import sys
import pygame

from settings import Settings
from ship import Ship
import game_functions as gf
from pygame.sprite import Group
from enemy import Alien

def run_game():
    pygame.init()
    game_settings = Settings()
    screen = pygame.display.set_mode((game_settings.screen_width, game_settings.screen_height))
    ship = Ship(screen, game_settings)
    enemy = Alien(game_settings, screen)
    bullets = Group()
    enemies = Group()
    pygame.display.set_caption('Game ni Ahmad')

    gf.create_fleet(game_settings, screen, ship, enemies)

    while True:
        gf.check_events(game_settings, screen, ship, bullets)
        ship.update()
        gf.update_bullets(bullets)
        gf.update_screen(game_settings, screen, ship, enemies, bullets)
run_game()