def show_grid(grid):
    print("\n     Col 0   Col 1   Col 2")
    print("   +-------+-------+-------+")
    for r in range(3):
        print(f" {r} |   {grid[r][0]}   |   {grid[r][1]}   |   {grid[r][2]}   |")
        print("   +-------+-------+-------+")

def is_win(grid, mark):
    for i in range(3):
        if grid[i][0] == mark and grid[i][1] == mark and grid[i][2] == mark:
            return True
        if grid[0][i] == mark and grid[1][i] == mark and grid[2][i] == mark:
            return True
    if grid[0][0] == mark and grid[1][1] == mark and grid[2][2] == mark:
        return True
    if grid[0][2] == mark and grid[1][1] == mark and grid[2][0] == mark:
        return True
    return False

def start_game():
    grid = [
        [".", ".", "."],
        [".", ".", "."],
        [".", ".", "."]
    ]
    turn = "X"
    steps = 0

    print("====================================")
    print("        TIC-TAC-TOE (X vs O)        ")
    print("====================================")
    print("Row aur Col (0, 1, ya 2) likhein.")
    print("Example: 1 1  ya  1,1\n")

    while True:
        show_grid(grid)
        if turn == "X":
            name = "Cross (X)"
        else:
            name = "Zero (O)"
        
        ans = input(f"\n[{name} ki baari] Row aur Col likhein: ").strip()
        
        if ans.lower() == "quit":
            print("Game band kar di gayi.")
            break

        nums = ans.replace(",", " ").split()

        if len(nums) != 2 or not (nums[0].isdigit() and nums[1].isdigit()):
            print("Ghalat format! Sirf do numbers likhein (jaise: 0 2 ya 0,2)")
            continue

        r = int(nums[0])
        c = int(nums[1])

        if r < 0 or r > 2 or c < 0 or c > 2:
            print("Number sirf 0, 1, ya 2 ho sakta hai!")
            continue

        if grid[r][c] != ".":
            print("Ye jagah pehle se bhari hui hai! Koi khali jagah chunein.")
            continue

        grid[r][c] = turn
        steps = steps + 1

        if is_win(grid, turn):
            show_grid(grid)
            print(f"\n*** MUBARAK HO! {name} JEET GAYA! ***")
            break

        if steps == 9:
            show_grid(grid)
            print("\n*** GAME DRAW! Koi nahi jeeta. ***")
            break

        if turn == "X":
            turn = "O"
        else:
            turn = "X"

start_game()
