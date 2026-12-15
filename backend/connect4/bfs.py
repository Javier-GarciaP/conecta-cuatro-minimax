from collections import deque


def bfs_levels(board, max_depth):
    counts = [0] * (max_depth + 1)
    queue = deque([(board, 0)])
    while queue:
        node, depth = queue.popleft()
        counts[depth] += 1
        if depth == max_depth or node.winner():
            continue
        for col in node.legal_moves():
            queue.append((node.drop(col), depth + 1))
    return counts
