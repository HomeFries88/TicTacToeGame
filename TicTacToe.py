import pygame
import sys


pygame.init()

width = 300
height = 300

WHITE = (255,255,255)
BLACK = (0,0,0)
X_COLOR = (220,0,0)
O_COLOR = (0,0,220)

line_width = 10

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("TICTACTOE!!!")
screen.fill(WHITE)

def draw_grid():
    for i in range(1, 3): #repeat code 2 times
        pygame.draw.line(screen, BLACK, (i * width // 3, 0), (i * width // 3, height), line_width) # i is range, draw vertical
        pygame.draw.line(screen, BLACK, (0, i * height // 3), (width, i * height // 3), line_width) # draws horizontal


def draw_symbol(x, y, player):
    if player:
        pygame.draw.line(screen, X_COLOR, (x * width // 3 + 20, y * height // 3 + 20), ((x + 1) * width // 3 - 20, (y + 1) * height // 3 - 20), line_width) # first X slash
        pygame.draw.line(screen, X_COLOR, ((x + 1) * width // 3 - 20, y * height // 3 + 20), (x * width // 3 + 20, (y + 1) * height // 3 - 20), line_width) # second X slash
    else:
        pygame.draw.circle(screen, O_COLOR, (x * width // 3 + width // 6, y * height // 3 + height // 6), width // 6 - 20, line_width) # draws O


game_state = [[None, None, None] for _ in range(3)]
player_turn = True


def check_win(player):
    symbol = "X" if player else "O" # if player "X" if not player "O"
    for row in game_state:
        if all(s == symbol for s in row):
            return True
    
    for col in range(3):
        if all(game_state[row][col] == symbol for row in range(3)):
            return True

    if all(game_state[i][i] == symbol for i in range(3)):
        return True
    
    if all(game_state[i][2 - i] == symbol for i in range(3)):
        return True
    
    return False

def check_draw():
    return all(all(cell is not None for cell in row) for row in game_state)

def reset_game():
    global game_state, player_turn
    game_state = [[None, None, None] for _ in range(3)]
    player_turn = True
    screen.fill(WHITE)
    draw_grid()




draw_grid()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            grid_x, grid_y = x // (width // 3), y // (height // 3)
            if game_state[grid_y][grid_x] is None:
                game_state[grid_y][grid_x] = "X" if player_turn else "O"
                draw_symbol(grid_x, grid_y, player_turn)

                pygame.display.update()
                
                if check_win(player_turn):
                    print("Player", "X" if player_turn else "O", "WINS!!! :)")
                    pygame.time.delay(2000)

                    reset_game()
                
                elif check_draw():
                    print("DRAW :|")
                    pygame.time.delay(2000)

                    reset_game()

                else:
                    player_turn = not player_turn


    pygame.display.update()


pygame.quit()
sys.exit()