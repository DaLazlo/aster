import pygame, sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField

def main():
    print(f"Starting Asteroids with pygame version: { pygame.version.ver }")
    print(f"Screen width: { SCREEN_WIDTH }")
    print(f"Screen height: { SCREEN_HEIGHT }")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    aclock = pygame.time.Clock()
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    
    plyr = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    afield = AsteroidField()

    while(True):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        #plyr.draw(screen)
        #plyr.update(dt)
        updatable.update(dt)
        for asteroid in asteroids:
            if plyr.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for drw in drawable:
            drw.draw(screen)
        pygame.display.flip()
        dt = aclock.tick(60) / 1000
        #print(f"tick: { dt }")

if __name__ == "__main__":
    main()
