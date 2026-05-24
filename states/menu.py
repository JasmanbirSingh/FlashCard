import pygame
from states.base import BaseState
from objects.button import Button
from globals import *

class Menu(BaseState):
    def __init__(self):
        super().__init__()

        self.buttons = [
            Button((550, 250), self.font, "Play", (0, 0, 128), (0, 128, 255)),
            Button((550, 310), self.font, "Quit", (128, 0, 0), (255, 0, 128)),
        ]
        self.active_index = -1
    
    def draw(self, screen):
        screen.fill(WHITE)

        for button in self.buttons:
            button.draw(screen)
    
    def update(self, dt):
        mouse_pos = pygame.mouse.get_pos()
        self.active_index = -1

        for index, button in enumerate(self.buttons):
            if (button.update(mouse_pos)):
                self.active_index = index
    
    def get_event(self, event):
        if (event.type == pygame.MOUSEBUTTONUP):
            if (self.active_index == 0):
                self.done = True
                self.next_state = "SELECTION"
            elif (self.active_index == 1):
                self.quit = True
