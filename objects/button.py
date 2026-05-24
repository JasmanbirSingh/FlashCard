import pygame

class Button:
    def __init__(self, pos, font, text, inactive_color, active_color, background_color=None):
        # Basic information
        self.current_color = inactive_color
        self.inactive_color = inactive_color
        self.background_color = background_color
        self.active_color = active_color
        self.words = text
        self.font = font
        self.pos = pos

        # Text surface
        self.text = font.render(text, True, inactive_color, self.background_color)
        self.width, self.height = self.text.get_size()
        self.textRect = self.text.get_rect()
        self.textRect.topleft = self.pos
    
    def draw(self, screen):
        self.text = self.font.render(self.words, True, self.current_color, self.background_color)
        screen.blit(self.text, self.textRect)

    def update(self, mousePos):
        if (mousePos[0] >= self.pos[0] and mousePos[0] <= self.pos[0] + self.width and mousePos[1] >= self.pos[1] and mousePos[1] <= self.pos[1] + self.height):
            self.current_color = self.active_color
            return True
        else:
            self.current_color = self.inactive_color
            return False
