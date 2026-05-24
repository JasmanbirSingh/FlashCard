import pygame
from game import Game
from states.menu import Menu
from states.selection import Selection
from states.gameplay import Gameplay
from states.end import End

pygame.init()

# Screen Stuff
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("FlashCard")

# States
states = {
    "MENU": Menu(),
    "SELECTION": Selection(),
    "GAMEPLAY": Gameplay(),
    "END": End()
}

# The Entire Game
game = Game(screen, states, "MENU")
game.run()

pygame.quit()