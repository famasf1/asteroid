import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(fr'''
          Starting Asteroids with pygame version: {pygame.version.ver}
        Screen width: {SCREEN_WIDTH}
        Screen height: {SCREEN_HEIGHT}
''')
    
    # Group Player
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    player_x = SCREEN_WIDTH / 2
    player_y = SCREEN_HEIGHT / 2
    Player.containers = (updatable, drawable)
    player = Player(player_x, player_y, PLAYER_RADIUS)

    # Group Asteroids
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    AsteroidField()

    # Delta Time
    clock = pygame.time.Clock()
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # setup screen
        screen.fill("black")

        # draw player
        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for draw in drawable:
            draw.draw(screen)

        _tick = clock.tick(60)
        dt = _tick / 1000

        pygame.display.flip()
        

if __name__ == "__main__":
    main()
