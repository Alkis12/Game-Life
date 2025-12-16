import pygame

pygame.init()


class Cell:
    def __init__(self, x, y, status=False):
        self.x, self.y = x, y
        self.alive = status

    """
    self.condition = 0, 1, 2
    self.update()
    """

    def draw(self):
        pygame.draw.rect(screen, (black if self.alive else white), (self.x * size_x, self.y * size_y, size_x, size_y))

    def update(self):
        c = 0
        for x_i in (-1, 0, 1):
            for y_i in (-1, 0, 1):
                if x_i == 0 and y_i == 0:
                    continue
                xx = self.x + x_i
                yy = self.y + y_i
                if xx == -1: xx = N - 1
                if xx == N: xx = 0
                if yy == -1: yy = M - 1
                if yy == M: yy = 0
                if field[yy][xx].alive:
                    c += 1
        if self.alive:
            return c in (2, 3)
        else:
            return c == 3


width = 640
height = 640
fps = 60
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("life")
N = 16
M = 16
size_x = width // N
size_y = height // M

black = (0, 0, 0)
white = (255, 255, 255)
pink = (255, 192, 203)
blue = (0, 0, 255)
red = (255, 0, 0)
grey = (155, 155, 155)
purple = (255, 0, 255)
font = pygame.font.SysFont("Comic Sans", 35)

field = [[Cell(x, y) for x in range(N)] for y in range(M)]
game = False
last_time = pygame.time.get_ticks()
DELAY = 100
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        if event.type == pygame.MOUSEMOTION:
            x, y = pygame.mouse.get_pos()
            if x > width or x < 0 or y > height or y < 0: continue
            if event.buttons[0]:
                field[y // size_y][x // size_x].alive = True
            if event.buttons[2]:
                field[y // size_y][x // size_x].alive = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game = not game

    now = pygame.time.get_ticks()
    if now - last_time >= DELAY:
        last_time = now
        if game:
            field2 = []
            for i in field:
                field2.append([])
                for j in i:
                    new = j.update()
                    field2[-1].append(Cell(j.x, j.y, new))
            field = field2

    screen.fill(black)
    for i in field:
        for j in i:
            j.draw()

    pygame.display.update()
    pygame.time.Clock().tick(fps)
