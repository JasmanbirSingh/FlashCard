import pygame
from objects.box import Box
from globals import *

def clamp(value, min_val, max_val):
    return max(min_val, min(value, max_val))

class Timer:
    def __init__(self, total_time, pos, size):
        self.total_time = total_time
        self.pos = pos
        self.size = size
        self.outline_size = 3
        self.over = False

        self.box_one = Box(self.pos, (0, 0), self.outline_size, BLACK, WHITE, (20, 20, 0, 20, 0))
        self.box_two = Box(self.pos, self.size, self.outline_size, BLACK, GREEN, (20, 0, 20, 0, 20))

        self.colors = [GREEN, GREENYELLOW, YELLOW, ORANGE, RED]
        self.current_color = GREEN

        self.frac = 0
    
    def update(self, ticksElapsed):
        self.over = clamp((ticksElapsed / 1000) - self.total_time, 0, 1)
        self.frac = (self.total_time - ticksElapsed / 1000) / self.total_time

        if (self.over):
            return 0

        # Set current color based on how far into the timer we are
        self.current_color = self.colors[clamp(int((ticksElapsed / 1000) / (self.total_time / 5)), 0, len(self.colors))]
        
        # Calculate fraction of bar that should be elapsed
        fraction = (ticksElapsed / 1000) / self.total_time
        elapsed = fraction * self.size[0]

        self.box_one = Box(self.pos, (elapsed, self.size[1]), self.outline_size, BLACK, WHITE, (20, 20, 0, 20, 0))
        self.box_two = Box((self.pos[0] + elapsed + 1, self.pos[1]), (self.size[0] - elapsed, self.size[1]), self.outline_size, BLACK, self.current_color, (20, 0, 20, 0, 20))
    
    def draw(self, screen):
        self.box_one.draw(screen)
        self.box_two.draw(screen)
    
    def how_done(self):
        return self.frac
    
    def is_done(self):
        return self.over