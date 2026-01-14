import pygame
import random
pygame.init()
SPRITE_COLOR_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_EVENT = pygame.USEREVENT + 2
magenta = pygame.Color("purple")
blue = pygame.Color("cyan")
gold = pygame.Color("gold")
green = pygame.Color("lime")
orange = pygame.Color("orange")
brown = pygame.Color("salmon")
white = pygame.Color("teal")
Width, Height = 500, 400
screen = pygame.display.set_mode((Width, Height))
pygame.display.set_caption("double trouble")
bg_color = magenta
class AutoSprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-2, 2]), random.choice([-2, 2])]
    def update(self):
        self.rect.move_ip(self.velocity)
        hit_wall = False
        if self.rect.left <= 0 or self.rect.right >= Width:
            self.velocity[0] *= -1
            hit_wall = True
        if self.rect.top <= 0 or self.rect.bottom >= Height:
            self.velocity[1] *= -1
            hit_wall = True
        if hit_wall:
            pygame.event.post(pygame.event.Event(SPRITE_COLOR_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_EVENT))
    def change_color(self):
        self.image.fill(random.choice([green, orange, brown, white]))
class PlayerSprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(250, 200))
        self.speed = 5
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed
        self.rect.clamp_ip(screen.get_rect())
def change_background_color():
    global bg_color
    bg_color = random.choice([magenta, blue, gold])
all_sprites = pygame.sprite.Group()
auto_sprite = AutoSprite(white, 30, 20)
auto_sprite.rect.topleft = (50, 50)
player_sprite = PlayerSprite(green, 30, 30)
all_sprites.add(auto_sprite, player_sprite)
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == SPRITE_COLOR_EVENT:
            auto_sprite.change_color()
        elif event.type == BACKGROUND_COLOR_EVENT:
            change_background_color()
    all_sprites.update()
    screen.fill(bg_color)
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()