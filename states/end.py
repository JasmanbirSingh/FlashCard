import pygame
from states.base import BaseState
from objects.button import Button
from globals import *

class End(BaseState):
    def __init__(self):
        super().__init__()

        self.buttons = [
            Button((540, 400), self.font, "Play Again", (0, 0, 128), (0, 128, 255)),
            Button((590, 460), self.font, "Quit", (128, 0, 0), (255, 0, 128)),
        ]

        self.score = 0
        self.max_score = 0
    
    def startup(self, persistent):
        self.score = persistent[0]
        self.max_score = persistent[1]

        self.score_text = self.font.render("SCORE: " + str(self.score), True, BLACK)
        self.score_text_rect = self.score_text.get_rect()
        self.score_text_rect.topleft = ((1280 - self.score_text_rect.width) / 2, 720 / 3)

        self.percent_text = self.font.render(str(self.score * 100 // self.max_score) + "%", True, BLACK)
        self.percent_text_rect = self.percent_text.get_rect()
        self.percent_text_rect.topleft = ((1280 - self.percent_text_rect.width) / 2, 720 / 3 + 50)

    
    def update(self, dt):
        mouse_pos = pygame.mouse.get_pos()
        self.active_index = -1

        for index, button in enumerate(self.buttons):
            if (button.update(mouse_pos)):
                self.active_index = index
    
    def draw(self, screen):
        screen.fill(WHITE)

        screen.blit(self.score_text, self.score_text_rect)
        screen.blit(self.percent_text, self.percent_text_rect)

        for button in self.buttons:
            button.draw(screen)
    
    def get_event(self, event):
        if (event.type == pygame.MOUSEBUTTONUP):
            if (self.active_index == 0):
                self.done = True
                self.next_state = "SELECTION"
            elif (self.active_index == 1):
                self.quit = True