import time
import random
import sys
import shutil

# 트리 디자인
tree_design = [
    "",
    "",
    "",
    "",
    "",
    "★",
    "***",
    "*****",
    "*******",
    "*********",
    "***********",
    "*************",
    "***************",
    "|||",
    "",
    "𝓜𝓮𝓻𝓻𝔂 𝓒𝓱𝓻𝓲𝓼𝓽𝓶𝓪𝓼 💌"
]

TREE_HEIGHT = len(tree_design)
colors = ["\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m", "\033[96m"]
RESET = "\033[0m"
snow_chars = ["❄", "*", ".", "°"]
snowflakes = []  # (x, y, char)

def draw_frame():
    global snowflakes
    term_size = shutil.get_terminal_size()
    width = term_size.columns
    height = TREE_HEIGHT + 10

    sys.stdout.write(f"\033[{height}A")

    buffer = [list(" " * width) for _ in range(height)]

    if random.random() < 0.8:
        for _ in range(3):
            x = random.randint(0, width - 1)
            snowflakes.append([x, 0, random.choice(snow_chars)])

    new_snow = []
    for x, y, ch in snowflakes:
        if y + 1 < height:
            new_snow.append([x, y + 1, ch])
            buffer[y + 1][x] = ch
    snowflakes = new_snow

    for i, line in enumerate(tree_design):
        start_pos = (width - len(line)) // 2
        for j, ch in enumerate(line):
            target_x = start_pos + j
            if 0 <= target_x < width:
                if ch == "*":
                    buffer[i + 2][target_x] = random.choice(colors) + ch + RESET
                elif ch == "★":
                    buffer[i + 2][target_x] = "\033[93m★\033[0m"
                else:
                    buffer[i + 2][target_x] = ch

    output = []
    for line in buffer:
        output.append("".join(line))
    sys.stdout.write("\n".join(output) + "\n")

print("\n" * (TREE_HEIGHT + 10))

try:
    while True:
        draw_frame()
        time.sleep(0.2)
except KeyboardInterrupt:
    print("\n메리 크리스마스! 🎄")