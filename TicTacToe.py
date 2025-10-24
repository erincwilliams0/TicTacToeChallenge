# Game Grid and Player Model
class GridModel:
    game_grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    def display_grid(self):
        print('\n'.join([str(row) for row in self.game_grid]))


class PlayerModel:
    def __init__(self, name, player_mark):
        self.name = name
        self.player_mark = player_mark


# Game Messages
app_greeting_msg = "Welcome to my Tic Tac Toe challenge"

player_register_msg = "Player {} Please enter your name:\n"

valid_name_msg = "Please enter a valid name:\n"

start_player_turn_msg = "{} please select a location to place an {}:\n"

game_over_msg = "Game Over"

start_over_msg = "Type y if you would like to start the game over:\n"

# Game Methods
def validate_grid_mark(grid, gridSpot):
    output = False
    spotTakenMsg = "That spot is already taken try another spot"
    noMatchMsg = "That is not a valid spot on the grid"

    match gridSpot:
        case "1":
            if grid.game_grid[0][0] == "X" or grid.game_grid[0][0] == "O":
                print(spotTakenMsg)
            else:
                output = True
        case "2":
            if grid.game_grid[0][1] == "X" or grid.game_grid[0][1] == "O":
                print(spotTakenMsg)
            else:
                output = True
        case "3":
            if grid.game_grid[0][2] == "X" or grid.game_grid[0][2] == "O":
                print(spotTakenMsg)
            else:
                output = True
        case "4":
            if grid.game_grid[1][0] == "X" or grid.game_grid[1][0] == "O":
                print(spotTakenMsg)
            else:
                output = True
        case "5":
            if grid.game_grid[1][1] == "X" or grid.game_grid[1][1] == "O":
                print(spotTakenMsg)
            else:
                output = True
        case "6":
            if grid.game_grid[1][2] == "X" or grid.game_grid[1][2] == "O":
                print(spotTakenMsg)
            else:
                output = True
        case "7":
            if grid.game_grid[2][0] == "X" or grid.game_grid[2][0] == "O":
                print(spotTakenMsg)
            else:
                output = True
        case "8":
            if grid.game_grid[2][1] == "X" or grid.game_grid[2][1] == "O":
                print(spotTakenMsg)
            else:
                output = True
        case "9":
            if grid.game_grid[2][2] == "X" or grid.game_grid[2][2] == "O":
                print(spotTakenMsg)
            else:
                output = True
        case _:
            print(noMatchMsg)
        
    return output


def mark_grid(grid, gridSpot, playerMark):

    match gridSpot:
        case "1":
            grid.game_grid[0][0] = playerMark
        case "2":
            grid.game_grid[0][1] = playerMark
        case "3":
            grid.game_grid[0][2] = playerMark
        case "4":
            grid.game_grid[1][0] = playerMark
        case "5":
            grid.game_grid[1][1] = playerMark
        case "6":
            grid.game_grid[1][2] = playerMark
        case "7":
            grid.game_grid[2][0] = playerMark
        case "8":
            grid.game_grid[2][1] = playerMark
        case "9":
            grid.game_grid[2][2] = playerMark


def check_horizontal_win(grid, playerMark):
    output = False

    if grid.game_grid[0][0] == playerMark and grid.game_grid[0][1] == playerMark and grid.game_grid[0][2] == playerMark:
        output = True
    elif grid.game_grid[1][0] == playerMark and grid.game_grid[1][1] == playerMark and grid.game_grid[1][2] == playerMark:
        output = True
    elif grid.game_grid[2][0] == playerMark and grid.game_grid[2][1] == playerMark and grid.game_grid[2][2] == playerMark:
        output = True
    
    return output


def check_vertical_win(grid, playerMark):
    output = False

    if grid.game_grid[0][0] == playerMark and grid.game_grid[1][0] == playerMark and grid.game_grid[2][0] == playerMark:
        output = True
    elif grid.game_grid[0][1] == playerMark and grid.game_grid[1][1] == playerMark and grid.game_grid[2][1] == playerMark:
        output = True
    elif grid.game_grid[0][2] == playerMark and grid.game_grid[1][2] == playerMark and grid.game_grid[2][2] == playerMark:
        output = True
    
    return output


def check_diagonal_win(grid, playerMark):
    output = False

    if grid.game_grid[0][0] == playerMark and grid.game_grid[1][1] == playerMark and grid.game_grid[2][2] == playerMark:
        output = True
    elif grid.game_grid[0][2] == playerMark and grid.game_grid[1][1] == playerMark and grid.game_grid[2][0] == playerMark:
        output = True
    
    return output


def check_if_no_moves_left(grid):
    output = True

    for x in range(len(grid.game_grid)):
        for y in range(len(grid.game_grid[x])):
            if grid.game_grid[x][y] != "X" and grid.game_grid[x][y] != "O":
                output = False
    
    return output


def check_win_conditions(grid, playerMark):
    if check_horizontal_win(grid, playerMark):
        return True
    if check_diagonal_win(grid, playerMark):
        return True
    if check_vertical_win(grid, playerMark):
        return True
    if check_if_no_moves_left(grid):
        return True

    return False


def record_player_turns(grid, player1, player2):
    
    is_valid_placement = False


    while is_valid_placement == False:
        grid.display_grid()
        player1Input = input(start_player_turn_msg.format(player1.name, player1.player_mark))

        if validate_grid_mark(grid, player1Input) == True:
            mark_grid(grid, player1Input, player1.player_mark)
            is_valid_placement = True

    if check_win_conditions(grid, player1.player_mark) == True:
        return True
    
    is_valid_placement = False

    while is_valid_placement == False:
        grid.display_grid()
        player2Input = input(start_player_turn_msg.format(player2.name, player2.player_mark))

        if validate_grid_mark(grid, player2Input) == True:
            mark_grid(grid, player2Input, player2.player_mark)
            is_valid_placement = True

    if check_win_conditions(grid, player2.player_mark) == True:
        return True

    return False


def register_player(player_number, player_mark):
    player_name = input(player_register_msg.format(player_number))

    while player_name.strip() == "":
        player_name = input(valid_name_msg)
    
    return PlayerModel(player_name, player_mark)


def start_game_over():
    start_over = input(start_over_msg)

    if start_over == "y" or start_over == "Y":
        return True
    else:
        return False

# Main 
print(app_greeting_msg)
grid = GridModel()
game_over = False
start_new_game = True

player1 = register_player(1, "X")
player2 = register_player(2, "O")

while start_new_game == True:
    while game_over == False:
        game_over = record_player_turns(grid, player1, player2)

    print(game_over_msg)
    grid.display_grid()

    grid.game_grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    game_over = False
    start_new_game = start_game_over()