def win(b, p):
    for i in range(3):
        if all(b[i][j] == p for j in range(3)) or \
           all(b[j][i] == p for j in range(3)):
            return True
    return (all(b[i][i] == p for i in range(3)) or
            all(b[i][2-i] == p for i in range(3)))

def minimax(b, isMax):
    if win(b, 'O'): return 1
    if win(b, 'X'): return -1
    if all(c != ' ' for row in b for c in row): return 0

    scores = []
    for i in range(3):
        for j in range(3):
            if b[i][j] == ' ':
                b[i][j] = 'O' if isMax else 'X'
                scores.append(minimax(b, not isMax))
                b[i][j] = ' '
    return max(scores) if isMax else min(scores)

b = [[' ']*3 for _ in range(3)]

while True:
    for row in b: print(row)

    r, c = map(int, input("Enter row and column: ").split())
    if not (0 <= r < 3 and 0 <= c < 3) or b[r][c] != ' ':
        print("Invalid move!")
        continue

    b[r][c] = 'X'

    if win(b, 'X'):
        print("You Win!")
        break

    if all(c != ' ' for row in b for c in row):
        print("Draw!")
        break

    best, move = -float('inf'), None
    for i in range(3):
        for j in range(3):
            if b[i][j] == ' ':
                b[i][j] = 'O'
                score = minimax(b, False)
                b[i][j] = ' '
                if score > best:
                    best, move = score, (i, j)

    r, c = move
    b[r][c] = 'O'

    if win(b, 'O'):
        print("AI Wins!")
        break