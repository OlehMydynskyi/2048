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
        print(f"Checking empty slots in row {index + 1}...")
        if 0 in row:
            print(f"Empty slots in row {index + 1} has been found.")
            available_rows.append(index)
        else:
            print(f"No empty slots in row {index + 1}.")

    if available_rows:
        empty_slots = []
        random_row = random.choice(available_rows)
        print(f"Random row {random_row + 1} chosen")
        for index, slot in enumerate(board[random_row]):
            print(f"Checking if slot {index + 1} is empty...")
            if slot == 0:
                print(f"Slot {index + 1} is empty.")
                empty_slots.append(index)

        random_column = random.choice(empty_slots)
        print(f"Slot ({random_row + 1}, {random_column + 1}) have been chosen")
        return (random_row, random_column)
    else:
        return

if __name__ == '__main__':

    board = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]

    while True:
        empty_slot = get_empty_slot(board)

        if empty_slot:
            board[empty_slot[0]][empty_slot[1]] = 2
            print_board(board)
        else:
            print("No empty slots left")
            break