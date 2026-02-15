import random

def print_board(board):
    for row in board:
        print('|', end='')
        for index, item in enumerate(row):
            if index == len(row) - 1:
                print(item, end='')
            else:
                print(item, end=' ')
        print('|')

def get_empty_slot(board):
    available_rows = []

    for index, row in enumerate(board):
        if 0 in row:
            available_rows.append(index)


    if available_rows:
        empty_slots = []
        random_row = random.choice(available_rows)
        for index, slot in enumerate(board[random_row]):
            if slot == 0:
                empty_slots.append(index)

        random_column = random.choice(empty_slots)
        return (random_row, random_column)
    else:
        return

def compress(row):
    new_row = []

    for number in row:
        if number != 0:
            new_row.append(number)

    new_row += [0] * (len(row) - len(new_row))

    return new_row

def merge(row):
    for i in range(len(row) - 1):
        if row[i] != 0 and row[i] == row[i + 1]:
            row[i] *= 2
            row[i + 1] = 0
    return(row)

def move_horisontal(row):
    row = compress(row)
    row = merge(row)
    row = compress(row)

    return row

def transpose(board):
    new_board = []

    for row in zip(*board):
        new_board.append(list(row))

    return new_board

def go_left(board):
    new_board = []

    for row in board:       
        new_board.append(move_horisontal(row))

    return new_board

def go_right(board):
    new_board = []
    
    for row in board:
        row.reverse()
        row = move_horisontal(row)
        row.reverse()
        new_board.append(row)

    return new_board

def go_down(board):
    board = transpose(board)
    board = go_right(board)
    board = transpose(board)

    return board

def go_up(board):
    board = transpose(board)
    board = go_left(board)
    board = transpose(board)

    return board

if __name__ == '__main__':
    board_size = 4
    board = []

    for i in range(board_size):
        board.append([0] * board_size)

    while True:
        empty_slot = get_empty_slot(board)

        board[empty_slot[0]][empty_slot[1]] = 2
        
        for row in board:
            print(row)
        key = input()
        
        match key:
            case "a":
                board = go_left(board)
            case "d":
                board = go_right(board)
            case "w":
                board = go_up(board)
            case "s":
                board = go_down(board)

        
