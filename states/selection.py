import pygame
from states.base import BaseState
from objects.button import Button
import glob
import os
from globals import *

class Selection(BaseState):
    def __init__(self):
        super().__init__()

        self.levels = {}

        for fp in glob.glob("sets/*.csv"):
            with open(fp, "r") as f:
                level_name = os.path.basename(fp).split(".")[0]
                items = {}

                for line in f.read().split("\n"):
                    a, b = line.split(",")
                    items[a] = b

                self.levels[level_name.capitalize()] = items

        self.buttons = []
        self.active_index = -1

        for index, level in enumerate(self.levels):
            self.buttons.append(Button((200, 200 + 60 * index), self.font, level, GREY, WHITE))
    
    def update(self, dt):
        mouse_pos = pygame.mouse.get_pos()
        self.active_index = -1
        
        for index, button in enumerate(self.buttons):
            if (button.update(mouse_pos)):
                self.active_index = index
    
    def get_event(self, event):
        if (event.type == pygame.MOUSEBUTTONUP):
            if (self.active_index != -1):
                self.persist = self.levels[self.buttons[self.active_index].words]
                self.done = True
                self.next_state = "GAMEPLAY"
    
    def draw(self, screen):
        screen.fill(BLACK)

        for button in self.buttons:
            button.draw(screen)
        