import pygame
import random

# Initialisation
pygame.init()
WIDTH, HEIGHT = 600, 480
win = pygame.display.set_mode((WIDTH, HEIGHT))
game_over = False
clock = pygame.time.Clock()

# Couleurs
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Paramètres du serpent
snake_pos = [[100, 50]]
snake_dir = 'RIGHT'
snake_speed = 15
block_size = 10

# Pomme
apple_pos = [random.randrange(1, WIDTH//block_size) * block_size,
             random.randrange(1, HEIGHT//block_size) * block_size]

# le serpent se mord
def self_eaten(pos_list):
    head = pos_list[0]
    body = []
    if len(pos_list) > 2:
        for i in range(1, len(pos_list)):
            body.append(pos_list[i])

    if head in body:
        return True
    else:
        return False

def move_snake(direction, pos):
    x, y = pos[0]
    if direction == 'UP':
        y -= block_size
    elif direction == 'DOWN':
        y += block_size
    elif direction == 'LEFT':
        x -= block_size
    elif direction == 'RIGHT':
        x += block_size
    return [[x, y]] + pos[:-1]

def grow_snake(pos):
    return pos + [pos[-1]]

# les différents types de collisions
def check_collision(pos):
    
    head = pos[0]
    global game_over

    # le serpent se colle aux bordures(la fenêtre)
    if head[0] < 0 or head[0]>= WIDTH or head[1] < 0 or head[1]>= HEIGHT:
        print("collision avec les bords")
        game_over = True

    # le serpent se mord 
    elif self_eaten(snake_pos):
        print("le serpent s'est mangé lui même !!!")
        game_over = True

    else:
        game_over = False
    return game_over

# Boucle principale
running = True
while running:
    clock.tick(snake_speed)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake_dir!= 'DOWN':
                snake_dir = 'UP'
            elif event.key == pygame.K_DOWN and snake_dir!= 'UP':
                snake_dir = 'DOWN'
            elif event.key == pygame.K_LEFT and snake_dir!= 'RIGHT':
                snake_dir = 'LEFT'
            elif event.key == pygame.K_RIGHT and snake_dir!= 'LEFT':
                snake_dir = 'RIGHT'

    snake_pos = move_snake(snake_dir, snake_pos)



    # Manger la pomme
    if snake_pos[0] == apple_pos:
        snake_pos = grow_snake(snake_pos)
        print("pas de panique, il mange juste la pomme")
        apple_pos = [random.randrange(1, WIDTH//block_size) * block_size,
                     random.randrange(1, HEIGHT//block_size) * block_size]
        
    # Collision
    if check_collision(snake_pos):
       running = False
       print("GAME OVER!")

    # Affichage
    win.fill(WHITE)
    for block in snake_pos:
        pygame.draw.rect(win, GREEN, pygame.Rect(block[0], block[1], block_size, block_size))
    pygame.draw.rect(win, RED, pygame.Rect(apple_pos[0], apple_pos[1], block_size, block_size))
    pygame.display.update()

pygame.quit()
