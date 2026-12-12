import os

# Translate a maze row into a binary string: open cells become '1', walls '0'.
_TABLE = bytes.maketrans(b".#SE", b"1011")


def solve(data):
    tokens = data.split()
    t = int(tokens[0])
    answers = []
    append = answers.append
    i = 1
    for _ in range(t):
        rows = int(tokens[i])
        cols = int(tokens[i + 1])
        i += 2
        width = cols + 2
        open_cells = 0
        start = -1
        target = -1
        for r in range(rows):
            row = tokens[i]
            i += 1
            open_cells |= int(row.translate(_TABLE), 2) << (r * width + 1)
            c = row.find(83)  # 'S'
            if c >= 0:
                start = r * width + cols - c
            c = row.find(69)  # 'E'
            if c >= 0:
                target = r * width + cols - c
        # Bitset BFS: the frontier is one big integer, so each layer expands
        # with a few C-level shifts/ands. The padded width leaves a zero
        # border column on both sides, so horizontal shifts never wrap.
        frontier = 1 << start
        goal_bit = 1 << target
        unvisited = open_cells & ~frontier
        steps = 0
        answer = -1
        while frontier:
            frontier = (
                (frontier << 1)
                | (frontier >> 1)
                | (frontier << width)
                | (frontier >> width)
            ) & unvisited
            steps += 1
            if frontier & goal_bit:
                answer = steps
                break
            unvisited ^= frontier
        append(str(answer))
    return "\n".join(answers)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(in_dir) if n.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
