
ROWS = 6
COLS = 7
board = []

#ساخت لیست دو بعدی ۶ در ۷ با خانه های خالی (.)
for i in range(ROWS):
    row = []
    for j in range(COLS):
        row.append('.')
    board.append(row)

def show_board():                          #نمایش شماره ستون ها و وضعیت فعلی صفحه
    print("\n0 1 2 3 4 5 6")
    print("_" * 13)
    for row in board:
        print(" ".join(row))
    print()


def drop(col, piece):
    # بررسی از‍‍ ‍ااخرین سطر ۵ به بالا ۰ برای یافتن اولین خانه خالی
    for r in range(ROWS-1, -1, -1):
        if board[r][col] == ".":
            board[r][col] = piece
            return True
    return False

def has_won(p):
    #بررسی برد در جهت افقی
    for r in range(ROWS):
        for c in range(COLS - 3):
            if board[r][c] == board[r][c + 1] == board[r][c + 2] == board[r][c + 3] == p:
                return True

#بررسی برد در جهت عمودی 
    for r in range(ROWS - 3):
        for c in range(COLS):
            if board[r][c] == board[r + 1][c] == board[r + 2][c] == board[r + 3][c] == p:
                return True

#بررسی برد در جهت مورب نزولی
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if board[r][c] == board[r + 1][c + 1] == board[r +  2][c + 2] == board[r + 3][c + 3] == p:
                return True

#بررسی برد در جهت مورب صعودی
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if board[r][c] == board[r - 1][c + 1] == board[r - 2][c + 2] == board[r - 3][c + 3] == p:
                return True
    return False

p1 = input("Enter player 1 name (X):")
p2 = input("Enter player 2 name(O): ")
players = [(p1, "X"), (p2, "O")]

turn = 0
while True:
    name, piece = players[turn % 2]
    show_board()

#گرفتن ورودی عددی معتبر و بررسی وضعیت ستون
    while True:
        try:
            col = int(input(f"{name} turn ({piece}) - choose column (0 to 6): "))
            if 0 <= col < COLS and drop(col, piece):
                break
            print("Invalid column or column is full")
        except ValueError:
            print("Please enter a valid number")

#بررسی برد بعد هر حرکت 
    if has_won(piece):
        show_board()
        print(f"cangratuation {name} ({piece}) you win")
        break

#بررسی مساوی بعد کامل شدن کل صفحه
    if all(cell != "." for  row in board for cell in row):
        show_board()
        print("it is a draw the board is full")
        break

    turn += 1