"""Draw the name as a large pixel wordmark in light and dark SVGs."""
GLYPHS = {
    "s": [".....", ".....", ".####", "#....", ".###.", "....#", "####.", ".....", "....."],
    "e": [".....", ".....", ".###.", "#...#", "#####", "#....", ".####", ".....", "....."],
    "p": [".....", ".....", "####.", "#...#", "#...#", "#...#", "####.", "#....", "#...."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###.", ".....", "....."],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####.", ".....", "....."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####", ".....", "....."],
}
THEMES = {"wordmark.svg": "#1f2328", "wordmark-dark.svg": "#f0f6fc"}
TEXT, CELL, STEP = "sep132", 14, 17


def draw(color):
    cells = []
    for index, char in enumerate(TEXT):
        for y, row in enumerate(GLYPHS[char]):
            for x, pixel in enumerate(row):
                if pixel == "#":
                    column = index * 6 + x
                    delay = column * 0.035 + (y * 7 + x * 3) % 5 * 0.05
                    cells.append(
                        f'<rect x="{column * STEP}" y="{y * STEP}" width="{CELL}" height="{CELL}" '
                        f'rx="2" style="animation-delay:{delay:.2f}s"/>'
                    )
    cursor_x = len(TEXT) * 6 * STEP
    width, height = cursor_x + 3 * STEP, 9 * STEP
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="{color}"><title>{TEXT}</title><style>'
        "rect{animation:on .4s ease-out backwards}"
        ".cursor{animation:blink 1.2s steps(1) 2s infinite}"
        "@keyframes on{from{opacity:0}}"
        "@keyframes blink{50%{opacity:0}}"
        "@media(prefers-reduced-motion:reduce){rect,.cursor{animation:none}}"
        f'</style>{"".join(cells)}'
        f'<rect class="cursor" x="{cursor_x}" y="{6 * STEP}" width="{2 * STEP + CELL}" height="{CELL}" rx="2"/></svg>\n'
    )


if __name__ == "__main__":
    for name, color in THEMES.items():
        with open(name, "w") as file:
            file.write(draw(color))
