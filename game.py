import pygame

class Game:
    def __init__(self, screen, states, startState):
        self.done = False
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.fps = 60
        self.states = states
        self.state_name = startState
        self.state = self.states[self.state_name]
    
    def event_loop(self):
        for event in pygame.event.get():
            self.state.get_event(event)
    
    def flip_state(self):
        self.state.done = False
        self.state_name = self.state.next_state
        persistent = self.state.persist
        self.state = self.states[self.state_name]
        self.state.startup(persistent)
    
    def update(self, dt):
        if self.state.quit:
            self.done = True
        elif self.state.done:
            self.flip_state()
        
        self.state.update(dt)

    def draw(self):
        self.state.draw(self.screen)

    def run(self):
        while not self.done:
            dt = self.clock.tick(self.fps)
            self.event_loop()
            self.update(dt)
            self.draw()
            pygame.display.update()