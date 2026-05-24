import pygame

class BaseState:
    def __init__(self):
        self.done = False
        self.quit = False
        self.next_state = None
        self.persist = []
        self.screen_rect = pygame.display.get_surface().get_rect()
        self.font = pygame.font.Font("m6x11plusplus.ttf", 48)
    
    def get_event(self, event):
        pass
    
    def draw(self, screen):
        pass

    def update(self, dt):
        pass

    def startup(self, persistent):
        pass