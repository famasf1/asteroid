import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state
from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(fr'''
          Starting Asteroids with pygame version: {pygame.version.ver}
        Screen width: {SCREEN_WIDTH}
        Screen height: {SCREEN_HEIGHT}
''')
    
    # Player
    player_x = SCREEN_WIDTH / 2
    player_y = SCREEN_HEIGHT / 2
    player = Player(player_x, player_y, PLAYER_RADIUS)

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
        
        player.update(dt)
        player.draw(screen)
        
        _tick = clock.tick(60)
        dt = _tick / 1000

        pygame.display.flip()
        

if __name__ == "__main__":
    main()
