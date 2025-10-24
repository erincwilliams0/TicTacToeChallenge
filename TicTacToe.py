# Game Grid Model
class GridModel:
    game_grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    def display_grid(self):
        print('\n'.join([str(row) for row in self.game_grid]))

# Game Messages
appGreetingMsg = "Welcome to my Tic Tac Toe challenge"

startPlayer1TurnMsg = "Player 1 please select a location to place an X\n"

startPlayer2TurnMsg = "Player 2 please select a location to place an O\n"

gameOverMsg = "Game Over"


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


def record_player_turns(grid):
    
    is_valid_placement = False


    while is_valid_placement == False:
        grid.display_grid()
        player1Input = input(startPlayer1TurnMsg)

        if validate_grid_mark(grid, player1Input) == True:
            mark_grid(grid, player1Input, "X")
            is_valid_placement = True

    if check_win_conditions(grid, "X") == True:
        return True
    
    is_valid_placement = False

    while is_valid_placement == False:
        grid.display_grid()
        player2Input = input(startPlayer2TurnMsg)

        if validate_grid_mark(grid, player2Input) == True:
            mark_grid(grid, player2Input, "O")
            is_valid_placement = True

    if check_win_conditions(grid, "O") == True:
        return True

    return False






# Main 
print(appGreetingMsg)
grid = GridModel()
game_over = False

while game_over == False:
    game_over = record_player_turns(grid)

print(gameOverMsg)
grid.display_grid()