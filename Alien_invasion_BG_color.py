# code for alien invasion project (Background color):
# project:
import pygame
import sys

class AlienInvasion:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((900, 800))
        pygame.display.set_caption("Alien Invasion")

        self.clock = pygame.time.Clock() # creating instance/object of class clock from pygame to control the fps rate
        self.bg_color = (169, 218, 242) #setting BG color

    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
            self.screen.fill(self.bg_color)
            pygame.display.flip()


            self.clock.tick(120) # this 60 means running the window on 60fps

if __name__ == "__main__":
    alien = AlienInvasion()
    alien.run_game()
