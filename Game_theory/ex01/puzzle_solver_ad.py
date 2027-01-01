import argparse
import random


GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def generate_puzzle():
    puzzle = list(GOAL)
    random.shuffle(puzzle)
    while not is_solvable(puzzle):
        random.shuffle(puzzle)
    return tuple(puzzle)


def is_solvable(puzzle):
    tiles = [tile for tile in puzzle if tile != 0]
    inversions = sum(
        1
        for i in range(len(tiles))
        for j in range(i + 1, len(tiles))
        if tiles[i] > tiles[j]
    )
    return inversions % 2 == 0


def neighbors(state):
    blank = state.index(0)
    row, column = divmod(blank, 3)
    for new_row, new_column in (
        (row - 1, column),
        (row + 1, column),
        (row, column - 1),
        (row, column + 1),
    ):
        if 0 <= new_row < 3 and 0 <= new_column < 3:
            other = new_row * 3 + new_column
            next_state = list(state)
            next_state[blank], next_state[other] = next_state[other], next_state[blank]
            yield tuple(next_state)


def solve(start):
    shortest_depth = None
    shortest_path = None
    reported_depths = set()
    path = [start]
    on_path = {start}

    def search(state):
        nonlocal shortest_depth, shortest_path

        if state == GOAL:
            moves = len(path) - 1
            if moves not in reported_depths:
                reported_depths.add(moves)
                print(f"Solving in {moves} moves")
            if shortest_depth is None or moves < shortest_depth:
                shortest_depth = moves
                shortest_path = list(path)
            return

        for next_state in neighbors(state):
            if next_state in on_path:
                continue
            if shortest_depth is not None and len(path) >= shortest_depth:
                continue

            on_path.add(next_state)
            path.append(next_state)
            search(next_state)
            path.pop()
            on_path.remove(next_state)

    search(start)
    return shortest_depth, shortest_path


def parse_state(arguments):
    values = arguments.state if arguments.state else arguments.tiles
    if len(values) == 1:
        values = values[0].replace(",", " ").split()

    if len(values) != 9:
        raise argparse.ArgumentTypeError("The puzzle must contain exactly 9 values.")

    try:
        state = tuple(int(value) for value in values)
    except ValueError as error:
        raise argparse.ArgumentTypeError("All puzzle values must be integers.") from error

    if set(state) != set(range(9)):
        raise argparse.ArgumentTypeError("Puzzle values must be exactly 0 through 8.")

    return state


def print_puzzle(state):
    for row in range(3):
        print(" ".join(str(value) for value in state[row * 3:row * 3 + 3]))


def main():
    parser = argparse.ArgumentParser(description="Find the shortest solution to a 3x3 sliding puzzle.")
    parser.add_argument(
        "--state",
        nargs="+",
        help="Initial state, as nine integers separated by spaces or commas.",
    )
    parser.add_argument("tiles", nargs="*", help="Optional initial state as nine integers.")
    arguments = parser.parse_args()

    try:
        initial = parse_state(arguments) if arguments.state or arguments.tiles else generate_puzzle()
    except argparse.ArgumentTypeError as error:
        parser.error(str(error))

    print("Initial state of the puzzle:")
    print_puzzle(initial)
    print("\nSolving the puzzle...")

    if not is_solvable(initial):
        print("\nPuzzle is unsolvable!")
        return

    moves, path = solve(initial)
    if moves is None:
        print("\nPuzzle is unsolvable!")
        return

    print(f"\nShortest path found: {moves} moves")
    for step_number, state in enumerate(path[1:], start=1):
        print(f"\nStep {step_number}:")
        print_puzzle(state)


if __name__ == "__main__":
    main()
