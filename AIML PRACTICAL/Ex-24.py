def minimax(d, n, maxp, v):
    if d == 3:
        return v[n]
    if maxp:
        return max(minimax(d+1, n*2+i, False, v) for i in range(2))
    return min(minimax(d+1, n*2+i, True, v) for i in range(2))

def alphabeta(d, n, a, b, maxp, v):
    if d == 3:
        return v[n]

    if maxp:
        best = -999
        for i in range(2):
            best = max(best, alphabeta(d+1, n*2+i, a, b, False, v))
            a = max(a, best)
            if b <= a:
                break
        return best
    else:
        best = 999
        for i in range(2):
            best = min(best, alphabeta(d+1, n*2+i, a, b, True, v))
            b = min(b, best)
            if b <= a:
                break
        return best

v = [3, 5, 6, 9, 1, 2, 0, -1]

print("Minimax:", minimax(0, 0, True, v))
print("Alpha-Beta:", alphabeta(0, 0, -999, 999, True, v))