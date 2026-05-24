import pygame
import random
from states.base import BaseState
from objects.timer import Timer
from objects.box import Box
from globals import *

class Gameplay(BaseState):
    def __init__(self):
        super().__init__()
        self.starter_time = 0
        self.score = 0
        self.timer_size = 1000
        self.background_color = GREY

        # Timer
        self.timer = Timer(10, ((1280 - self.timer_size) / 2, 50), (self.timer_size, 30))

        # User's input
        self.input = ""
        self.input_box = Box(((1280 - 700) / 2, 300), (700, 60), 5, BLACK, WHITE, (5, 5, 5, 5, 5))

        # Score
        self.score = 0
        self.score_text = self.font.render("SCORE: " + str(self.score), True, BLACK)
        self.score_text_rect = self.score_text.get_rect()
        self.score_text_rect.center = ((1100), 180)
    
    def startup(self, persistent):
        self.level = persistent
        self.keys = list(self.level.keys())
        self.max_score = len(self.keys) * POINTSPER
        self.current_key = random.choice(self.keys)
        
        # Stimulus text
        self.stim_text = self.font.render(self.current_key, True, BLACK)
        self.text_rect = self.stim_text.get_rect()
        self.text_rect.topleft = ((1280 - self.text_rect.width) / 2, 200)

        self.starter_time = pygame.time.get_ticks()
    
    def draw(self, screen):
        screen.fill(self.background_color)

        self.timer.draw(screen)
        self.input_box.draw(screen)
        screen.blit(self.input_text, self.input_text_rect)
        screen.blit(self.stim_text, self.text_rect)
        screen.blit(self.score_text, self.score_text_rect)
    
    def update(self, dt):
        self.timer.update(pygame.time.get_ticks() - self.starter_time)

        if (self.timer.is_done()):
            self.submit()
        
        # Input Text
        self.input_text = self.font.render(self.input, True, BLACK)
        self.input_text_rect = self.input_text.get_rect()
        self.input_text_rect.center = ((1280 - 700) / 2 + 350, 335)

    def submit(self):
        self.keys.remove(self.current_key)

        # Score stuff
        if (self.input == self.level[self.current_key]):
            if (self.timer.how_done() >= 0.8):
                self.score += POINTSPER
            else:
                self.score += int(POINTSPER * self.timer.how_done())
            
            self.score_text = self.font.render("SCORE: " + str(self.score), True, BLACK)
            self.score_text_rect = self.score_text.get_rect()
            self.score_text_rect.center = ((1100), 180)

        # Check if done
        if (not self.keys):
            self.persist = (self.score, self.max_score)
            self.input = ""
            self.score = 0
            self.score_text = self.font.render("SCORE: " + str(self.score), True, BLACK)
            self.score_text_rect = self.score_text.get_rect()
            self.score_text_rect.center = ((1100), 180)
            self.done = True
            self.next_state = "END"
            return 0

        # Reset timer and input text
        self.starter_time = pygame.time.get_ticks()
        self.timer = Timer(10, ((1280 - self.timer_size) / 2, 50), (self.timer_size, 30))
        self.input = ""

        # New key
        self.current_key = random.choice(self.keys)
        self.stim_text = self.font.render(self.current_key, True, BLACK)
        self.text_rect = self.stim_text.get_rect()
        self.text_rect.topleft = ((1280 - self.text_rect.width) / 2, 200)
    
    def get_event(self, event):
        if event.type == pygame.QUIT:
            self.quit = True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self.submit()
            elif event.key == pygame.K_BACKSPACE:
                self.input = self.input[:-1]
            else:
                self.input += event.unicode
