import pygame

class Box:
    def __init__(self, pos, size, outline_size, outline_color, fill_color, border_radii=(0, 0, 0, 0, 0), ):
        self.pos = pos
        self.size = size
        self.outline_size = outline_size
        self.outline_color = outline_color
        self.fill_color = fill_color
        self.border_radius = border_radii[0]
        self.border_tlr = border_radii[1]
        self.border_trr = border_radii[2]
        self.border_blr = border_radii[3]
        self.border_brr = border_radii[4]

        self.outline_rect = pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])

        inner_left = self.pos[0] + self.outline_size
        inner_top = self.pos[1] + self.outline_size
        inner_width = self.size[0] - (2 * self.outline_size)
        inner_height = self.size[1]  - (2 * self.outline_size)

        self.inner_rect = pygame.Rect(inner_left, inner_top, inner_width, inner_height)
    
    def draw(self, screen):
        pygame.draw.rect(screen, self.outline_color, self.outline_rect, self.outline_size, self.border_radius, self.border_tlr, self.border_trr, self.border_blr, self.border_brr)
        pygame.draw.rect(screen, self.fill_color, self.inner_rect, 0, self.border_radius, self.border_tlr, self.border_trr, self.border_blr, self.border_brr)