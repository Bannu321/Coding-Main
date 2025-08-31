import math
import pygame

pygame.init()

Width, Height = 1000, 800
screen = pygame.display.set_mode((Width,Height))
pygame.display.set_caption("Planet Simulation")
clock = pygame.time.Clock()

G = 6.67430e-11
Scale = 8e-10 # Zoom out
Zoom_Scale = 1e-10 # Zoom in
DT = 86400

Zoomed = False

class Body:
    def __init__(self, x , y , vx  ,vy  , mass , radius , color):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.mass = mass
        self.radius = radius
        self.color = color
        self.trail = []

    # The physics simulator logic

    def update_position(self, bodies):
        fx = fy = 0

        for other in bodies:
            if other != self:
                dx = other.x - self.x
                dy = other.y - self.y
                r = math.sqrt((dx ** 2 ) + ( dy ** 2 ) )
                if r > 0:

                    # F = G * ( m1 * m2 ) / r^2

                    f = G*self.mass*other.mass/ (r**2)
                    fx += f * dx / r # cos@
                    fy += f * dy / r # sin@

        # F = ma --> a = F / m
        ax = fx / self.mass
        ay = fy / self.mass

        self.vx += ax * DT
        self.vy += ay * DT

        self.x += self.vx * DT
        self.y += self.vy * DT

        current_Scaling = Zoom_Scale if Zoomed else Scale

        self.trail.append((int(self.x * current_Scaling + Width // 2 ) , int(self.y * current_Scaling + Height // 2)))

        if len(self.trail) > 800:
            self.trail.pop(0)

    def draw(self, screen):
        if len(self.trail) > 1:
            pygame.draw.lines(screen, ( 50, 50, 50 ), False, self.trail, 1 )

        current_Scale = Zoom_Scale if Zoomed else Scale

        screen_x = int(self.x * current_Scale + Width // 2)
        screen_y = int(self.y * current_Scale + Height // 2)

        pygame.draw.circle(screen, self.color, (screen_x, screen_y), self.radius )

    
bodies = [
    Body(0, 0, 0, 0, 1.989e30, 10, (255, 255, 0)),  # Sun  (1.989e30 kg, 8 pixel radius (not used in calculations, just visual))
    Body(5.79e10, 0, 0, 47360, 3.301e23, 4, (222, 221, 216)),  # Mercury
    Body(1.082e11, 0, 0, 35020, 4.867e24, 5, (255, 87, 14)),  # Venus
    Body(1.496e11, 0, 0, 29780, 5.972e24, 6, (27, 121, 255)),  # Earth
    # Body((1.496e11 + 20000000), 0, 0, 29850, 7.347e22, 3, (255, 255, 255)),  # Moon
    Body(2.79e11, 0, 0, 24077, 6.39e23, 5, (255, 108, 28)),  # Mars
    Body(7.786e11, 0, 0, 13070, 1.898e27, 8, (224, 204, 163)),  # Jupiter
    Body(1.432e12, 0, 0, 9680, 5.683e26, 7, (189, 173, 142)),  # Saturn
    Body(2.867e12, 0, 0, 6810, 8.681e25, 6, (112, 174, 221)),  # Uranus
    Body(4.515e12, 0, 0, 5430, 1.024e26, 6, (0, 0, 255)),  # Neptune
    Body(5.906e12, 0, 0, 4670, 1.309e22, 4, (150, 100, 50)),  # Pluto
]
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                Zoomed = not Zoomed

            for body in bodies:
                body.trail = []

    screen.fill((0,0,0))

    for body in bodies:
        body.update_position(bodies)
        body.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()