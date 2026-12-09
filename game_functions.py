import sys
import pygame

from bullet import Bullet
from enemy import Alien

def check_keydown_events(event, game_settings, screen, ship, bullets):
    if event.key == pygame.K_RIGHT:
        ship.moving_right = True

    if event.key == pygame.K_LEFT:
        ship.moving_left = True
    elif event.key == pygame.K_SPACE:
        fire_bullet(game_settings, screen, ship, bullets)
    elif event.key == pygame.K_q:
        sys.exit()


def fire_bullet(game_settings, screen, ship, bullets):
    if len(bullets) < game_settings.bullet_allowed:
        new_bullet = Bullet(game_settings, screen, ship)
        bullets.add(new_bullet)


def check_keyup_events(event, ship):
    if event.key == pygame.K_RIGHT:
        ship.moving_right = False
    if event.key == pygame.K_LEFT:
        ship.moving_left = False

def check_events(game_settings, screen, ship, bullets):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            check_keydown_events(event, game_settings, screen, ship, bullets)

        elif event.type == pygame.KEYUP:
            check_keyup_events(event, ship)

def get_number_enemy_x(game_settings, enemy_width):
    available_space_x = game_settings.screen_width - 2 * enemy_width
    number_enemy_x = int(available_space_x / (2 * enemy_width))
    return number_enemy_x

def get_number_rows(game_settings, ship_height, enemy_height):
    available_space_y = (game_settings.screen_height - (3 * enemy_height) - ship_height )
    number_rows = int(available_space_y / (2 * enemy_height))
    return number_rows

def create_enemy(game_settings, screen, enemies, enemy_number, row_number):
    enemy = Alien(game_settings, screen)
    enemy_width = enemy.rect.width
    enemy.x = enemy_width + 2 * enemy_width * enemy_number
    enemy.rect.x = enemy.x
    enemy.rect.y = enemy.rect.height + 2 * enemy.rect.height * row_number
    enemies.add(enemy)

def create_fleet(game_settings, screen, ship, enemies):
    enemy = Alien(game_settings, screen)
    enemy_width = enemy.rect.width
    number_enemy_x = get_number_enemy_x(game_settings, enemy_width)
    number_rows = get_number_rows(game_settings, ship.rect.height, enemy.rect.height)

    for number_row in range(number_rows):
        for enemy_number in range(number_enemy_x):
          create_enemy(game_settings, screen, enemies, enemy_number, number_row)

def update_screen(game_settings, screen, ship, enemies, bullets):
    screen.fill(game_settings.bg_color)
    for bullet in bullets.sprites():
        bullet.draw_bullet()
    ship.blitme()
    enemies.draw(screen)

    pygame.display.flip()

def update_bullets(bullets):
    bullets.update()
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)
