from math import inf


def alpha_beta(leaves, start, end, alpha, beta, maximizing, visited):
    if end - start == 1:
        visited.append(start + 1)
        return leaves[start]

    middle = (start + end) // 2
    best = -inf if maximizing else inf
    for first, last in ((start, middle), (middle, end)):
        score = alpha_beta(leaves, first, last, alpha, beta, not maximizing, visited)
        if maximizing:
            best = max(best, score)
            alpha = max(alpha, best)
        else:
            best = min(best, score)
            beta = min(beta, best)
        if alpha >= beta:
            break
    return best


if __name__ == "__main__":
    print("Enter leaf scores left to right for a complete binary game tree.")
    try:
        leaves = list(map(int, input("Leaf scores: ").split()))
        count = len(leaves)
        if not count or count & (count - 1):
            raise ValueError
        visited = []
        value = alpha_beta(leaves, 0, count, -inf, inf, True, visited)
        pruned = [index for index in range(1, count + 1) if index not in visited]
        print("Minimax value:", value)
        print("Visited leaf positions:", visited)
        print("Pruned leaf positions:", pruned)
    except ValueError:
        print("Enter a power-of-two number of integer scores.")
