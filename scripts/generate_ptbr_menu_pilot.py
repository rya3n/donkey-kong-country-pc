"""Generate private Rev 1 menu graphics for a separate experimental build.

Identified graphics/tilemaps and character messages change in a memory copy.
The input ROM and generated CPU translation units remain untouched.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct
from generate_ptbr_candy_pilot import make_candy_patch
from generate_ptbr_cast import make_cast_patches
from generate_ptbr_funky_pilot import make_funky_patch
from generate_ptbr_cranky_pilot import make_cranky_patch, make_cranky_tips_patch
from generate_ptbr_ship_credits import make_ship_credits_patch
from generate_ptbr_ending_credits import make_ending_credits_patches

ROOT = Path(__file__).resolve().parents[1]
MENU_GLYPH_FACE = 15

GAME_OVER_TILEMAP = 0x387728
GAME_OVER_GRAPHICS = 0x0468AA
GAME_OVER_TILEMAP_BYTES = 0x700
GAME_OVER_GRAPHICS_BYTES = 0x4400
EXIT_SIGN_GRAPHICS = 0x022D0C
SIGN_SPRITE_HEADER = bytes.fromhex("02060400000a10046e5d7e5d6f6d776d7f6d866d7b757c7d")
SIGN_TILES = (
    (0, 0), (8, 0), (16, 0), (24, 0),
    (1, 16), (9, 16), (17, 16), (24, 16), (13, 24), (14, 32),
    (0, 8), (8, 8), (16, 8), (24, 8),
)
SIGN_LETTERS = {
    "S": ("0111", "1000", "1000", "0110", "0001", "0001", "1110"),
    "A": ("0110", "1001", "1001", "1111", "1001", "1001", "1001"),
    "Í": ("001", "010", "000", "111", "010", "010", "010", "010", "010", "111"),
    "D": ("1110", "1001", "1001", "1001", "1001", "1001", "1110"),
}
STOP_GO_SPRITES = {
    "stop": (0x381428, "04030800000b1008715f716f7e5f7e6f747f7c7f847f"),
    "go": (0x227D18, "04030800000b10087e6f716f715f7e5f747f7c7f837f"),
}
BARREL_LETTERS = {
    "A": ("01110", "11011", "11011", "11111", "11111", "11011", "11011"),
    "E": ("11111", "11000", "11000", "11110", "11000", "11000", "11111"),
    "G": ("01111", "11000", "11000", "11011", "11011", "11011", "01111"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "P": ("11110", "11011", "11011", "11110", "11000", "11000", "11000"),
    "R": ("11110", "11011", "11011", "11110", "11100", "11010", "11011"),
    "S": ("01111", "11000", "11000", "01110", "00011", "00011", "11110"),
}
CAVE_SIGN_LETTERS = {
    "G": ("011", "100", "101", "101", "011"),
    "R": ("110", "101", "110", "101", "101"),
    "U": ("101", "101", "101", "101", "111"),
    "T": ("111", "010", "010", "010", "010"),
    "A": ("010", "101", "111", "101", "101"),
    "S": ("011", "100", "010", "001", "110"),
}
CHIMP_TILEMAP = 0x110000
CHIMP_GRAPHICS = 0x110701
CHIMP_EXIT_RIGHT_PAL_MAP = {1: 7, 2: 8, 11: 3, 12: 2, 13: 1, 14: 8}
CHIMP_SIGN_LETTERS = {
    "M": ("10001", "11011", "10101", "10001", "10001"),
    "I": ("111", "010", "010", "010", "111"),
    "Í": ("1", "1", "1", "1", "1"),
    "N": ("1001", "1101", "1011", "1001", "1001"),
    "A": ("010", "101", "111", "101", "101"),
    "A_WIDE": ("0110", "1001", "1111", "1001", "1001"),
    "S": ("011", "100", "010", "001", "110"),
    "D": ("110", "101", "101", "101", "110"),
    "R": ("110", "101", "110", "101", "101"),
}
# BG1 tilemap and graphics, paint surface (x, y, width, height, slope),
# lettering origin, size, and each palette's (new ink, old ink, wood) indices.
CAVE_SIGN_LAYOUTS = (
    (0x050912, 0x051012, (162, 158, 38, 14, 4), (167, 162), True,
     {7: (6, (5, 6, 7, 8, 9), (10, 11, 12, 13, 14)),
      0: (4, (4, 5), (9, 10)), 3: (8, (7, 8, 9, 10), (4, 5, 6))}),
    (0x040000, 0x370000, (27, 138, 35, 10, 15), (30, 141), True,
     {2: (8, (6, 7, 8, 9), (3, 4, 5))}),
    (0x320000, 0x320700, (52, 104, 28, 9, 0), (54, 106), False,
     {2: (13, (11, 12, 13), (8, 9, 10))}),
    (0x110000, 0x110701, (2, 57, 31, 9, 8), (6, 59), False,
     {2: (5, (5, 6, 7), (8, 9))}),
)
PIXEL_LETTERS = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "I": ("11111", "00100", "00100", "00100", "00100", "00100", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "G": ("01111", "10000", "10000", "10111", "10001", "10001", "01111"),
    "N": ("10001", "11001", "11001", "10101", "10011", "10011", "10001"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    " ": ("00000",) * 7,
}


def glyph(rom: bytes, offset: int, character: str) -> list[list[int]]:
    if character == " ":
        return [[0] * 8 for _ in range(16)]
    base = {"Ã": "A", "Ç": "C"}.get(character, character)
    if not 0x21 <= ord(base) <= 0x5f:
        raise ValueError(f"Unsupported pilot glyph: {character}")
    data = rom[offset + (ord(base) - 0x21) * 32:][:32]
    pixels = [[sum(((data[(plane//2)*16 + (y//2)*2 + plane%2] >> (7-x)) & 1) << plane
                   for plane in range(4)) for x in range(8)] for y in range(16)]
    if character == "Ã":
        # Preserve the entire A body inside the cell; reserve three rows for tilde.
        pixels = [[0]*8 for _ in range(3)] + [pixels[y*16//13][:] for y in range(13)]
        for x in (2,3,6): pixels[0][x] = MENU_GLYPH_FACE
        for x in (1,4,5): pixels[1][x] = MENU_GLYPH_FACE
    elif character == "Ç":
        pixels = [pixels[y*16//13][:] for y in range(13)] + [[0]*8 for _ in range(3)]
        pixels[13][4] = pixels[14][5] = pixels[15][3] = pixels[15][4] = MENU_GLYPH_FACE
    return pixels


def encode_tile(pixels: list[list[int]]) -> bytes:
    out = bytearray(32)
    for y, row in enumerate(pixels):
        for x, value in enumerate(row):
            for plane in range(4):
                out[(plane//2)*16 + y*2 + plane%2] |= ((value >> plane) & 1) << (7-x)
    return bytes(out)


def decode_tile(data: bytes) -> list[list[int]]:
    return [[sum(((data[y * 2 + plane // 2 * 16 + plane % 2] >> (7 - x)) & 1) << plane
                 for plane in range(4)) for x in range(8)] for y in range(8)]


def make_exit_sign(rom: bytes, spec: dict) -> tuple[int, bytes]:
    arrow, exit_sign = 0x022B34, EXIT_SIGN_GRAPHICS
    if any(rom[start - len(SIGN_SPRITE_HEADER):start] != SIGN_SPRITE_HEADER
           for start in (arrow, exit_sign)):
        raise ValueError("Rev 1 sign sprite header guard failed")
    label = spec["label"]
    if len(label) != 5 or any(letter not in SIGN_LETTERS for letter in label):
        raise ValueError("Exit sign requires five supported letters")
    boards = []
    for start in (arrow, exit_sign):
        panel = [[0] * 32 for _ in range(24)]
        for tile, (x0, y0) in reversed(list(enumerate(SIGN_TILES))):
            if y0 >= len(panel):
                continue
            for y, row in enumerate(decode_tile(rom[start + tile * 32:start + (tile + 1) * 32])):
                for x, value in enumerate(row):
                    if value:
                        panel[y0 + y][x0 + x] = value
        boards.append(panel)
    arrow_board, old_board = boards
    board = [row[:] for row in old_board]
    for y, row in enumerate(old_board[:20]):
        for x, color in enumerate(row):
            if color < 11:
                continue
            wood = arrow_board[y][x]
            if not 1 <= wood <= 7:
                # In the arrow itself, get the wood tone from the nearby sign pixels.
                adjacent = ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1), (x - 2, y), (x + 2, y))
                neighbors = (old_board[ny][nx] for nx, ny in adjacent if 0 <= nx < 32 and 0 <= ny < 24)
                wood = next((value for value in neighbors if 1 <= value <= 7), 4)
            board[y][x] = wood
    x0 = 5
    for letter in label:
        glyph_rows = SIGN_LETTERS[letter]
        top = 9 - (x0 - 5) // 5 - (len(glyph_rows) - 7)
        for y, row in enumerate(glyph_rows, top):
            for x, pixel in enumerate(row, x0):
                if pixel == "1":
                    if not old_board[y][x]:
                        raise ValueError("Exit lettering exceeds the wooden panel")
                    board[y][x] = 14
        x0 += len(glyph_rows[0]) + 1

    graphics = bytearray(rom[exit_sign:exit_sign + len(SIGN_TILES) * 32])
    for tile, (x0, y0) in enumerate(SIGN_TILES):
        if y0 >= len(board):
            continue
        start = tile * 32
        pixels = decode_tile(graphics[start:start + 32])
        for y, row in enumerate(pixels):
            for x, value in enumerate(row):
                if value and old_board[y0 + y][x0 + x] != board[y0 + y][x0 + x]:
                    row[x] = board[y0 + y][x0 + x]
        graphics[start:start + 32] = encode_tile(pixels)
    return exit_sign, bytes(graphics)


def write_glyph(graphics: bytearray, tiles: tuple[int, int], pixels: list[list[int]]) -> None:
    for tile, rows in zip(tiles, (pixels[:8], pixels[8:])):
        graphics[tile*32:tile*32+32] = encode_tile(rows)


def paint_pixel_text(
    pixels: list[bytearray], text: str, top: int, scale: int, face: int, shade: int, spacing: int = 1,
) -> None:
    advance = 5 + spacing
    x = (len(pixels[0]) - (advance * len(text) - spacing) * scale) // 2
    for character in text:
        glyph_rows = PIXEL_LETTERS[character]
        for y, row in enumerate(glyph_rows):
            for column, pixel in enumerate(row):
                if pixel == "1":
                    start = x + column * scale
                    at_bottom = y == len(glyph_rows) - 1 or glyph_rows[y + 1][column] == "0"
                    for dy in range(scale):
                        color = shade if at_bottom and dy == scale - 1 else face
                        row_y = top + y * scale + dy
                        pixels[row_y][start:start + scale] = bytes([color]) * scale
        x += advance * scale


def make_stop_go_barrel(rom: bytes, spec: dict) -> list[tuple[int, bytes]]:
    patches = []
    for state, (start, signature) in STOP_GO_SPRITES.items():
        header = bytes.fromhex(signature)
        if rom[start - len(header):start] != header:
            raise ValueError(f"Rev 1 {state} barrel sprite header guard failed")
        label = spec[state]
        if len(label) != 4 or any(letter not in BARREL_LETTERS for letter in label):
            raise ValueError("Barrel label requires four supported letters")

        # Four 16×16 objects followed by three 8×8 objects. The second row
        # of each large object is stored after the first eleven tiles.
        positions = [(x - 0x71, y - 0x5F) for x, y in struct.iter_unpack("BB", header[8:])]
        tiles = [(x + dx, y) for x, y in positions[:4] for dx in (0, 8)]
        tiles += positions[4:] + [(x, y + 8) for x, y in tiles]
        pixels = [decode_tile(rom[start + i * 32:start + (i + 1) * 32]) for i in range(len(tiles))]
        board = [[0] * 29 for _ in range(40)]
        for (x0, y0), tile in reversed(list(zip(tiles, pixels))):
            for y, row in enumerate(tile, y0):
                for x, color in enumerate(row, x0):
                    if color:
                        board[y][x] = color

        stop = state == "stop"
        top, ink_floor = (16, 13) if stop else (20, 11)
        first_row, last_row = (14, 32) if stop else (18, 29)
        row_heights = (2,) * 7 if stop else (2, 1, 1, 2, 1, 1, 2)
        lettering = zip(*(BARREL_LETTERS[letter] for letter in label))
        replacement = [row[:] for row in board]
        for y in range(first_row, last_row):
            for x, color in enumerate(board[y]):
                if color < ink_floor:
                    continue
                # Fill the removed paint using the closest visible wood tone.
                neighbors = ((nx, ny) for d in range(1, 10) for nx, ny in
                             ((x, y - d), (x, y + d), (x - d, y), (x + d, y))
                             if 0 <= nx < len(board[0]) and 0 <= ny < len(board))
                replacement[y][x] = next((board[ny][nx] for nx, ny in neighbors
                                          if 0 < board[ny][nx] < ink_floor), 4)
        for letters, height in zip(lettering, row_heights):
            for x, pixel in enumerate("0".join(letters), 3):
                if pixel == "1":
                    y = top - abs(x - 14) // 8
                    for dy in range(height):
                        if not board[y + dy][x]:
                            raise ValueError("Barrel lettering exceeds the wooden panel")
                        replacement[y + dy][x] = 15
            top += height

        for (x0, y0), tile in zip(tiles, pixels):
            for y, row in enumerate(tile):
                for x, color in enumerate(row):
                    bx, by = x0 + x, y0 + y
                    if color and board[by][bx] != replacement[by][bx]:
                        row[x] = replacement[by][bx]
        patches.append((start, b"".join(map(encode_tile, pixels))))
    return patches


def make_cave_signs(rom: bytes, spec: dict) -> list[tuple[int, bytes]]:
    label = spec["label"]
    if len(label) != 6 or any(letter not in CAVE_SIGN_LETTERS for letter in label):
        raise ValueError("Cave sign requires six supported letters")
    patches = []
    for tilemap, graphics, (left, top, width, height, slope), origin, large, paints in CAVE_SIGN_LAYOUTS:
        words = struct.unpack_from("<896H", rom, tilemap)
        tile_counts = Counter(word & 0x3ff for word in words)
        # A four-pixel margin supplies wood samples next to the old paint.
        offsets = {}
        palettes = {}
        pixels = {}
        for ty in range((top - 4) // 8, (top + height + width // (slope or width) + 4) // 8 + 1):
            for tx in range(max(0, left - 4) // 8, (left + width + 4) // 8 + 1):
                entry = words[ty * 32 + tx]
                offset = graphics + (entry & 0x3ff) * 32
                offsets[tx, ty] = offset
                tile = decode_tile(rom[offset:offset + 32])
                if entry & 0x4000:
                    tile = [row[::-1] for row in tile]
                if entry & 0x8000:
                    tile = tile[::-1]
                for y, row in enumerate(tile, ty * 8):
                    for x, color in enumerate(row, tx * 8):
                        pixels[x, y] = color
                        palettes[x, y] = (entry >> 10) & 7

        painted = pixels.copy()
        for x in range(left, left + width):
            start = top + ((x - left) // slope if slope else 0)
            for y in range(start, start + height):
                palette = palettes[x, y]
                if palette not in paints:
                    continue
                _, old_ink, wood = paints[palette]
                if pixels[x, y] not in old_ink:
                    continue
                nearby = ((nx, ny) for d in range(1, 5)
                          for nx, ny in ((x, y - d), (x, y + d), (x - d, y), (x + d, y))
                          if palettes.get((nx, ny)) == palette)
                painted[x, y] = next((pixels[pos] for pos in nearby if pixels[pos] in wood), wood[1])

        x0, y0 = origin
        for letter in label:
            rows = CAVE_SIGN_LETTERS[letter]
            if large:
                rows = [row[0] + row[1] * 2 + row[2] for row in (rows[0], *rows, rows[-1])]
            for dy, row in enumerate(rows):
                for x, pixel in enumerate(row, x0):
                    if pixel != "1":
                        continue
                    y = y0 + dy + ((x - origin[0]) // slope if slope else 0)
                    palette = palettes[x, y]
                    if palette not in paints or not pixels[x, y]:
                        raise ValueError("Cave lettering exceeds the wooden panel")
                    painted[x, y] = paints[palette][0]
            x0 += len(rows[0]) + 1

        for (tx, ty), offset in offsets.items():
            coordinates = [[(tx * 8 + x, ty * 8 + y) for x in range(8)] for y in range(8)]
            if all(painted[p] == pixels[p] for row in coordinates for p in row):
                continue
            entry = words[ty * 32 + tx]
            if tile_counts[entry & 0x3ff] != 1 or entry & 0xc000:
                raise ValueError("Cave lettering changed a reused or flipped map tile")
            patches.append((offset, encode_tile([[painted[p] for p in row] for row in coordinates])))
    return patches


def make_chimp_mine_signs(rom: bytes, spec: dict) -> list[tuple[int, bytes]]:
    mine_label = spec["mine"]
    exit_label = spec["exit"]
    entrance_label = spec["entrance_suffix"]
    if len(mine_label) != 4 or any(c not in "MINA" for c in mine_label):
        raise ValueError("Chimp Mine sign requires four supported letters")
    if len(exit_label) != 5 or any(c not in "SAÍD" for c in exit_label):
        raise ValueError("Chimp Exit sign requires five supported letters")
    if len(entrance_label) != 4 or any(c not in "RAD" for c in entrance_label):
        raise ValueError("Chimp Entrance suffix requires four supported letters")

    words = list(struct.unpack_from("<896H", rom, CHIMP_TILEMAP))
    tile_counts = Counter(word & 0x3ff for word in words)
    patches: list[tuple[int, bytes]] = []

    # Remap tile (23, 21) from palette 4 to palette 7 so SAÍDA keeps uniform red ink
    # up to x=184 without changing the appearance of the surrounding wood/shadow.
    right_cell = 21 * 32 + 23
    right_entry = words[right_cell]
    right_tile_idx = right_entry & 0x3ff
    if tile_counts[right_tile_idx] != 1 or right_entry & 0xc000:
        raise ValueError("Chimp Exit right tile is reused or flipped")
    right_pal = (right_entry >> 10) & 7
    if right_pal == 4:
        right_offset = CHIMP_GRAPHICS + right_tile_idx * 32
        right_pixels = decode_tile(rom[right_offset:right_offset + 32])
        converted = []
        for row in right_pixels:
            new_row = []
            for color in row:
                if color not in CHIMP_EXIT_RIGHT_PAL_MAP:
                    raise ValueError(f"Unexpected color index {color} in Chimp Exit right tile")
                new_row.append(CHIMP_EXIT_RIGHT_PAL_MAP[color])
            converted.append(new_row)
        words[right_cell] = right_tile_idx | (7 << 10)
        patches.append((CHIMP_TILEMAP + right_cell * 2, struct.pack("<H", words[right_cell])))
        tile_override = {right_tile_idx: converted}
    elif right_pal == 7:
        tile_override = {}
    else:
        raise ValueError("Unexpected palette on Chimp Exit right tile")

    def load_region(tx0: int, tx1: int, ty0: int, ty1: int):
        offsets, palettes, pixels = {}, {}, {}
        for ty in range(ty0, ty1 + 1):
            for tx in range(tx0, tx1 + 1):
                entry = words[ty * 32 + tx]
                if entry & 0xc000:
                    raise ValueError("Chimp sign tile is flipped")
                tile_idx = entry & 0x3ff
                if tile_counts[tile_idx] != 1:
                    raise ValueError("Chimp sign tile is reused elsewhere on map")
                offset = CHIMP_GRAPHICS + tile_idx * 32
                offsets[tx, ty] = offset
                tile = tile_override.get(tile_idx) or decode_tile(rom[offset:offset + 32])
                pal = (entry >> 10) & 7
                for dy, row in enumerate(tile):
                    for dx, color in enumerate(row):
                        x, y = tx * 8 + dx, ty * 8 + dy
                        pixels[x, y] = color
                        palettes[x, y] = pal
        return offsets, palettes, pixels

    def erase_old_ink(pixels, palettes, x0, y0, x1, y1, rules):
        painted = pixels.copy()
        for y in range(y0, y1):
            for x in range(x0, x1):
                pal = palettes[x, y]
                if pal not in rules:
                    continue
                old_ink, wood = rules[pal]
                if pixels[x, y] not in old_ink:
                    continue
                nearby = (
                    (nx, ny)
                    for d in range(1, 5)
                    for nx, ny in ((x, y - d), (x, y + d), (x - d, y), (x + d, y))
                    if palettes.get((nx, ny)) == pal
                )
                painted[x, y] = next((pixels[pos] for pos in nearby if pixels[pos] in wood), wood[0])
        return painted

    def commit_tiles(offsets, pixels, painted):
        for (tx, ty), offset in offsets.items():
            coords = [[(tx * 8 + x, ty * 8 + y) for x in range(8)] for y in range(8)]
            tile_idx = words[ty * 32 + tx] & 0x3ff
            if tile_idx not in tile_override and all(painted[p] == pixels[p] for row in coords for p in row):
                continue
            patches.append((offset, encode_tile([[painted[p] for p in row] for row in coords])))

    # 1) Mine -> MINA (x=133..157, y=135..144)
    offsets, palettes, pixels = load_region(16, 19, 16, 18)
    painted = erase_old_ink(
        pixels, palettes, 133, 136, 158, 144,
        {4: ((13, 14, 15), (11, 12)), 2: ((5,), (6, 7))},
    )
    x0, y0 = 136, 137
    mine_ink = {4: 14, 2: 5}
    for letter in mine_label:
        key = "A_WIDE" if letter == "A" else letter
        rows = CHIMP_SIGN_LETTERS[key]
        for dy, row in enumerate(rows):
            for x, px in enumerate(row, x0):
                if px != "1":
                    continue
                y = y0 + dy + (x - 136) // 16
                pal = palettes[x, y]
                if pal not in mine_ink or not pixels[x, y]:
                    raise ValueError("Chimp Mine lettering exceeds the wooden panel")
                painted[x, y] = mine_ink[pal]
        x0 += len(rows[0]) + 1
    commit_tiles(offsets, pixels, painted)

    # 2) Exit -> SAÍDA (x=168..184, y=168..177)
    offsets, palettes, pixels = load_region(21, 23, 21, 22)
    painted = erase_old_ink(
        pixels, palettes, 168, 168, 185, 177,
        {7: ((14, 15), (2, 3, 1, 4))},
    )
    x0, y0 = 168, 171
    for letter in exit_label:
        rows = CHIMP_SIGN_LETTERS[letter]
        for dy, row in enumerate(rows):
            for x, px in enumerate(row, x0):
                if px != "1":
                    continue
                y = y0 + dy
                if palettes[x, y] != 7 or not pixels[x, y]:
                    raise ValueError("Chimp Exit lettering exceeds the wooden panel")
                painted[x, y] = 15
        if letter == "Í":
            for ax, ay in ((x0 + 1, y0 - 3), (x0, y0 - 2)):
                if palettes[ax, ay] != 7 or not pixels[ax, ay]:
                    raise ValueError("Chimp Exit accent exceeds the wooden panel")
                painted[ax, ay] = 15
        x0 += len(rows[0]) + 1
    commit_tiles(offsets, pixels, painted)

    # 3) ...rance -> ...RADA (x=120..135, y=176..181)
    offsets, palettes, pixels = load_region(15, 16, 22, 22)
    painted = erase_old_ink(
        pixels, palettes, 120, 176, 136, 182,
        {7: ((14, 15), (2, 1, 3))},
    )
    x0, y0 = 121, 176
    for letter in entrance_label:
        rows = CHIMP_SIGN_LETTERS[letter]
        for dy, row in enumerate(rows):
            for x, px in enumerate(row, x0):
                if px != "1":
                    continue
                y = y0 + dy
                if palettes[x, y] != 7 or not pixels[x, y]:
                    raise ValueError("Chimp Entrance lettering exceeds the wooden panel")
                painted[x, y] = 15
        x0 += len(rows[0]) + 1
    commit_tiles(offsets, pixels, painted)

    return patches


def place_pixel_tiles(
    tilemap: list[int], graphics: bytearray, pixels: list[bytearray], available: list[int], palette: int,
) -> set[int]:
    free_tiles = iter(available)
    bank: dict[bytes, int] = {}
    for y in range(0, len(pixels), 8):
        for x in range(0, len(pixels[0]), 8):
            chunk = [row[x:x + 8] for row in pixels[y:y + 8]]
            if not any(any(row) for row in chunk):
                continue
            cell = y // 8 * 32 + x // 8
            if tilemap[cell]:
                raise ValueError("Pixel lettering would overwrite existing artwork")
            tile = encode_tile(chunk)
            if tile not in bank:
                number = next(free_tiles, None)
                if number is None:
                    raise ValueError("Not enough reserved pixel-lettering tiles")
                bank[tile] = number
                graphics[number * 32:(number + 1) * 32] = tile
            tilemap[cell] = bank[tile] | palette << 10
    return set(bank.values())


def make_opening_caption(rom: bytes, spec: dict) -> list[tuple[int, bytes]]:
    for offset, signature in (
        (0xBB34, "a2e600a9e4bea0400322ad99b9"),
        (0xBCE3, "a2e600a924c2a0401422ad99b9"),
        (0xBCFD, "a22615a964d6a0401422ad99b9"),
    ):
        data = bytes.fromhex(signature)
        if rom[offset:offset + len(data)] != data:
            raise ValueError("Rev 1 opening DMA pointer guard failed")
    map_start, graphics_start = 0x26BEE4, 0x26C224
    tilemap = struct.unpack_from("<416H", rom, map_start)
    graphics = bytearray(rom[graphics_start:graphics_start + 0x2880])
    if any(graphics[:32]) or max(word & 0x3ff for word in tilemap) >= len(graphics) // 32:
        raise ValueError("Unexpected opening tiles")
    caption = spec["caption"]
    if not caption.strip() or len(caption) > 10 or any(char not in PIXEL_LETTERS for char in caption):
        raise ValueError("Opening caption must fit one row")

    # The bottom four map rows are the caption and its original shadow.
    # Reserve only their exclusive tiles, keeping the logo and its shine intact.
    caption_start = 9 * 32
    logo_tiles = {word & 0x3ff for word in tilemap[:caption_start]}
    available = sorted({word & 0x3ff for word in tilemap[caption_start:]} - logo_tiles - {0})
    ink = [bytearray(256) for _ in range(32)]
    paint_pixel_text(ink, caption, 7, 2, 11, 8, spacing=2)
    pixels = [bytearray(256) for _ in range(32)]
    for y, row in enumerate(ink[:-1]):
        for x in range(1, len(row)):
            color = max(row[x - 1], row[x])
            if color:
                # Strengthen the stroke and keep the shadow directly below it.
                pixels[y][x] = color
                pixels[y + 1][x] = 4

    caption_map = [0] * (4 * 32)
    used = place_pixel_tiles(caption_map, graphics, pixels, available, palette=2)
    first, end = min(used) * 32, (max(used) + 1) * 32
    return [
        (map_start + caption_start * 2, struct.pack("<128H", *caption_map)),
        (graphics_start + first, bytes(graphics[first:end])),
    ]


def make_game_over(rom: bytes, spec: dict) -> list[tuple[int, bytes]]:
    # The game loads this tilemap and first 544 tiles directly into BG1.
    if (rom[0xDEAE:0xDEBB] != bytes.fromhex("a2c400a9aa68a0007022ad99b9")
            or rom[0xDEC1:0xDECE] != bytes.fromhex("a2f800a92877a0000722ad99b9")):
        raise ValueError("Rev 1 game-over DMA pointer guard failed")
    tilemap_format = f"<{GAME_OVER_TILEMAP_BYTES // 2}H"
    tilemap = list(struct.unpack_from(tilemap_format, rom, GAME_OVER_TILEMAP))
    graphics = bytearray(rom[GAME_OVER_GRAPHICS:GAME_OVER_GRAPHICS + GAME_OVER_GRAPHICS_BYTES])
    if any(graphics[:32]) or max(word & 0x3ff for word in tilemap) >= len(graphics) // 32:
        raise ValueError("Unexpected game-over tiles")

    title = spec["title"]
    if (len(title) != 2 or any(not line.strip() or len(line) > 10 for line in title)
            or any(character not in PIXEL_LETTERS for line in title for character in line)):
        raise ValueError("Game-over title must fit both rows")

    # The original lettering and artwork share tiles. Keep the central portrait
    # as it appears on the supplied ROM and use new lettering in black bands.
    portrait_start, portrait_end = 9 * 32, 19 * 32
    portrait_tiles = {word & 0x3ff for word in tilemap[portrait_start:portrait_end]}
    text_cells = list(range(portrait_start)) + list(range(portrait_end, len(tilemap)))
    free_tiles = sorted({tilemap[i] & 0x3ff for i in text_cells} - portrait_tiles - {0})
    for cell in text_cells:
        tilemap[cell] = 0

    width, height = 256, 224
    pixels = [bytearray(width) for _ in range(height)]
    for text, top in zip(title, (24, 176)):
        paint_pixel_text(pixels, text, top, scale=4, face=15, shade=12)

    # Frame the crop using only black tiles around the original portrait.
    left, right, top, bottom = 23, 232, 69, 154
    for y in (top, bottom):
        pixels[y][left:right + 1] = bytes([6]) * (right - left + 1)
    for y in range(top + 1, bottom):
        pixels[y][left] = pixels[y][right] = 6

    place_pixel_tiles(tilemap, graphics, pixels, free_tiles, palette=1)
    return [
        (GAME_OVER_TILEMAP, struct.pack(tilemap_format, *tilemap)),
        (GAME_OVER_GRAPHICS, bytes(graphics)),
    ]


def draw_label(
    tilemap: list[int], label: dict, mapping: dict[str, tuple[int, int]],
    palette: int, row_shift: int = 0,
) -> None:
    for line, text in enumerate(label["text"].splitlines()):
        x, y = label["x"], label["y"] + line * 2 - row_shift
        if x < 0 or y < 0 or x + len(text) > 32 or (y + 2) * 32 > len(tilemap):
            raise ValueError(f"Label exceeds its tilemap: {label['id']}")
        for i, character in enumerate(text):
            top, bottom = mapping[character]
            tilemap[y * 32 + x + i] = top | palette << 10
            tilemap[(y + 1) * 32 + x + i] = bottom | palette << 10


def make_player_glow(
    rom: bytes, spec: dict, glyphs: dict[str, list[list[int]]]
) -> list[tuple[int, bytes]]:
    glow = spec["glow"]
    tm_start, tm_size = int(glow["tilemap"], 16), int(glow["tilemap_size"], 16)
    gfx_start, gfx_size = int(glow["graphics"], 16), int(glow["graphics_size"], 16)
    original = struct.unpack_from(f"<{tm_size // 2}H", rom, tm_start)
    graphics = bytearray(rom[gfx_start:gfx_start + gfx_size])
    tiles = sorted({word & 1023 for word in original} - {0})
    if len(tiles) < 2 * len(glyphs) or tiles[-1] >= len(graphics) // 32 or any(graphics[:32]):
        raise ValueError("Invalid player-select highlight tiles")

    mapping = {}
    for index, (character, pixels) in enumerate(glyphs.items()):
        pair = tiles[2 * index], tiles[2 * index + 1]
        mapping[character] = pair
        # BG2 color 1 lights up the offset shadow and makes the letters look doubled.
        face_only = [[color if color == MENU_GLYPH_FACE else 0 for color in row] for row in pixels]
        write_glyph(graphics, pair, face_only)
    tilemap = [0] * len(original)
    for label in spec["labels"]:
        # The original HDMA exposes only the selected row range. BG2 scrolls
        # independently, so place each mask at its corresponding source rows.
        draw_label(tilemap, label, mapping, 0, label["glow_shift_y"])
    return [(tm_start, struct.pack(f"<{len(tilemap)}H", *tilemap)), (gfx_start, bytes(graphics))]


def make_candy_title(
    rom: bytes, spec: dict, font_offset: int, graphics: bytearray, file_tiles: set[int]
) -> tuple[int, bytes]:
    if rom[0xf7a9:0xf7b2] != bytes.fromhex("a2 f1 00 a9 87 c8 a0 00 01"):
        raise ValueError("Rev 1 Candy title DMA pointer guard failed")
    start, size = int(spec["tilemap"], 16), int(spec["tilemap_size"], 16)
    cells = struct.unpack_from(f"<{size//2}H", rom, start)
    icons = int(spec["slot_icons"], 16)
    # The slot portraits upload low bytes of tile indices into the shared map.
    protected = file_tiles | set(rom[icons:icons+int(spec["slot_icons_size"], 16)])
    title_tiles = {cell & 1023 for cell in cells}
    available = sorted((title_tiles - protected) & set(range(1, min(256, len(graphics)//32))))
    text = spec["text"]
    y = spec["y"]
    if not text.strip() or len(text) > 32 or y < 0 or (y+2)*32 > len(cells):
        raise ValueError("Candy title exceeds its tilemap")
    characters = sorted(set(text) - {" "})
    if len(characters)*2 > len(available):
        raise ValueError("Not enough exclusive Candy title tiles")
    if any(graphics[:32]):
        raise ValueError("Candy title requires a transparent tile zero")

    mappings = {}
    for index, character in enumerate(characters):
        top, bottom = available[2*index:2*index+2]
        mappings[character] = top, bottom
        write_glyph(graphics, (top, bottom), glyph(rom, font_offset, character))

    title_map = [0] * len(cells)
    x = (32-len(text))//2
    palette = spec["palette"] << 10
    for index, character in enumerate(text):
        if character != " ":
            top, bottom = mappings[character]
            title_map[y*32+x+index] = top | palette
            title_map[(y+1)*32+x+index] = bottom | palette
    return start, struct.pack(f"<{len(title_map)}H", *title_map)


def make_patch(rom: bytes, config: dict) -> tuple[list[tuple[int, bytes]], dict]:
    changes = []
    summary = {}
    font_offset = int(config["glyph_source"]["offset"], 16)
    # Confirm the exact Rev 1 menu DMA pointers independently from v1.0 labels.
    for offset, expected in (
        (0xf746, "a9776a"), (0xf759, "a9776a"), (0xf7f0, "a9be7f"),
        (0xdfaa, "a2ef00a99eb8a0202c"), (0xdff8, "bf9eb2ef09001c"), (0xe08c, "ffe7ef"),
    ):
        signature = bytes.fromhex(expected)
        if rom[offset:offset + len(signature)] != signature:
            raise ValueError("Rev 1 menu pointer guard failed")
    if rom[0x39aa62:0x39aa69] != bytes.fromhex("b8 b2 87 00 1b e0 07"):
        raise ValueError("Rev 1 font DMA pointer guard failed")
    for screen in ("file_select", "player_select"):
        spec = config[screen]
        tm_start, gfx_start = int(spec["tilemap"],16), int(spec["graphics"],16)
        tm_size, gfx_size = int(spec["tilemap_size"],16), int(spec["graphics_size"],16)
        original_tilemap = struct.unpack_from(f"<{tm_size//2}H", rom, tm_start)
        tilemap = list(original_tilemap)
        graphics = bytearray(rom[gfx_start:gfx_start+gfx_size])
        if screen == "player_select":
            # The left side contains the Kongs. Reuse only text tiles not referenced there.
            text_cells = [i for i in range(len(tilemap)) if i%32 >= spec["clear_text_from_x"]]
            kept = {v&1023 for i,v in enumerate(tilemap) if i not in text_cells}
            available = sorted({tilemap[i]&1023 for i in text_cells} - kept - {0})
            for i in text_cells: tilemap[i] = 0
        else:
            available = list(range(spec["reusable_tiles"][0], spec["reusable_tiles"][1]+1))
        characters = sorted(set("".join(label["text"].replace("\n", "") for label in spec["labels"])))
        if len(characters)*2 > len(available):
            raise ValueError("Not enough reserved glyph tiles")
        glyphs = {character: glyph(rom, font_offset, character) for character in characters}
        mapping = {}
        for character, pixels in glyphs.items():
            top, bottom = available[:2]; del available[:2]
            mapping[character] = top, bottom
            write_glyph(graphics, (top, bottom), pixels)
        for label in spec["labels"]:
            if "clear_width" in label:
                for y in range(label["y"], label["y"]+2):
                    for x in range(label["clear_x"], label["clear_x"]+label["clear_width"]):
                        tilemap[y*32+x] = 0
            draw_label(tilemap, label, mapping, label["palette"])
        if screen == "player_select":
            changes.extend(make_player_glow(rom, spec, glyphs))
        if screen == "file_select":
            candy_title = config["candy_save_title"]
            file_tiles = {word & 1023 for words in (original_tilemap, tilemap) for word in words}
            start, data = make_candy_title(rom, candy_title, font_offset, graphics, file_tiles)
            changes.append((start, data))
            summary["candy_save_title"] = {
                "labels": 1, "changed_tilemap_bytes": sum(a != b for a, b in zip(rom[start:start+len(data)], data)),
            }
        changes.extend(((tm_start, struct.pack(f"<{len(tilemap)}H", *tilemap)), (gfx_start, bytes(graphics))))
        summary[screen] = {"glyphs": len(characters), "labels": len(spec["labels"]),
                           "changed_tilemap_bytes": sum(a != b for a,b in zip(rom[tm_start:tm_start+tm_size], changes[-2][1])),
                           "changed_graphics_bytes": sum(a != b for a,b in zip(rom[gfx_start:gfx_start+gfx_size], graphics))}
    return changes, summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rom", required=True, type=Path)
    args = parser.parse_args()
    rom = args.rom.read_bytes()
    profile = json.loads((ROOT/"config/roms/usa-rev1.json").read_text(encoding="utf-8"))
    if len(rom) != profile["bytes"] or hashlib.sha256(rom).hexdigest() != profile["sha256"]:
        parser.error("Expected the exact clean USA Rev 1 ROM")
    config = json.loads((ROOT/"localization/pt-BR/menu-pilot.json").read_text(encoding="utf-8"))
    changes, summary = make_patch(rom, config)
    changes.extend(make_game_over(rom, config["game_over"]))
    summary["game_over"] = {"labels": 1}
    changes.extend(make_opening_caption(rom, config["opening"]))
    summary["opening"] = {"labels": 1}
    changes.append(make_exit_sign(rom, config["exit_sign"]))
    summary["exit_sign"] = {"labels": 1}
    changes.extend(make_stop_go_barrel(rom, config["stop_go_barrel"]))
    summary["stop_go_barrel"] = {"labels": 2}
    changes.extend(make_cave_signs(rom, config["cave_signs"]))
    summary["cave_signs"] = {"labels": len(CAVE_SIGN_LAYOUTS)}
    changes.extend(make_chimp_mine_signs(rom, config["chimp_mine_signs"]))
    summary["chimp_mine_signs"] = {"labels": 3}
    candy_config=json.loads((ROOT/"localization/pt-BR/candy-pilot.json").read_text(encoding="utf-8"))
    candy_changes,candy_summary=make_candy_patch(rom,candy_config)
    changes.extend(candy_changes)
    funky_config=json.loads((ROOT/"localization/pt-BR/funky-pilot.json").read_text(encoding="utf-8"))
    funky_changes,funky_summary=make_funky_patch(rom,funky_config,candy_config)
    changes.extend(funky_changes)
    cranky_config=json.loads((ROOT/"localization/pt-BR/cranky-pilot.json").read_text(encoding="utf-8"))
    cranky_changes,cranky_summary=make_cranky_patch(rom,cranky_config,candy_config)
    changes.extend(cranky_changes)
    tips_config=json.loads((ROOT/"localization/pt-BR/cranky-tips-pilot.json").read_text(encoding="utf-8"))
    tips_changes,tips_summary=make_cranky_tips_patch(rom,tips_config,candy_config)
    changes.extend(tips_changes)
    ship_credits = json.loads((ROOT/"localization/pt-BR/ship-credits-pilot.json").read_text(encoding="utf-8"))
    changes.append(make_ship_credits_patch(rom, ship_credits, candy_config["accent_slots"]))
    ending_credits = json.loads((ROOT/"localization/pt-BR/ending-credits-pilot.json").read_text(encoding="utf-8"))
    regions = json.loads((ROOT/"localization/pt-BR/regions.json").read_text(encoding="utf-8"))["regions"]
    changes.extend(make_ending_credits_patches(rom, ending_credits, candy_config, regions))
    cast = json.loads((ROOT/"localization/pt-BR/cast-pilot.json").read_text(encoding="utf-8"))
    changes.extend(make_cast_patches(rom, cast, candy_config["accent_slots"]))
    occupied=set()
    for offset,data in changes:
        addresses=set(range(offset,offset+len(data)))
        if occupied & addresses: raise ValueError("Pilot patch regions overlap")
        occupied.update(addresses)
    patchset=hashlib.sha256(b"".join(struct.pack("<II",offset,len(data))+data for offset,data in changes)).hexdigest()
    out = ROOT/"experimental/usa-rev1/pt-BR/menu-pilot"
    out.mkdir(parents=True, exist_ok=True)
    header = ["/* Private derived graphics. Generated locally; never publish. */",
              f'#define PTBR_PATCHSET_ID "{patchset}"',
              f'#define PTBR_CANDY_MESSAGE_COUNT {candy_summary["messages"]}',
              f'#define PTBR_FUNKY_MESSAGE_COUNT {funky_summary["messages"]}',
              f'#define PTBR_CRANKY_MESSAGE_COUNT {cranky_summary["messages"]+tips_summary["messages"]}',
              f'#define PTBR_CRANKY_TIP_COUNT {tips_summary["messages"]}',
              "typedef struct PtbrMenuPatch { unsigned offset, size; const unsigned char *mask, *edits; const char *before; } PtbrMenuPatch;"]
    for i, (offset,data) in enumerate(changes):
        # Preserve unchanged bytes exclusively in the player's ROM.
        mask = bytearray((len(data) + 7) // 8)
        edits = bytearray()
        for index, byte in enumerate(data):
            if byte != rom[offset + index]:
                mask[index // 8] |= 1 << (index % 8)
                edits.append(byte)
        for label, values in (("mask", mask), ("edits", edits or bytes(1))):
            header.append(f"static const unsigned char s_ptbr_{label}_{i}[] = {{")
            header.extend(",".join(f"0x{x:02x}" for x in values[j:j+24]) + ","
                          for j in range(0, len(values), 24))
            header.append("};")
    header.append("static const PtbrMenuPatch s_ptbr_patches[] = {")
    for i,(offset,data) in enumerate(changes):
        before=hashlib.sha256(rom[offset:offset+len(data)]).hexdigest()
        header.append(f'{{{offset},{len(data)},s_ptbr_mask_{i},s_ptbr_edits_{i},"{before}"}},')
    header.append("};\n")
    header_path=out/"ptbr_menu_data.h"
    header_text="\n".join(header)
    if not header_path.exists() or header_path.read_text(encoding="utf-8")!=header_text:
        header_path.write_text(header_text,encoding="utf-8")
    manifest={"rom_sha256":profile["sha256"],"scope":"Menu graphics, character dialogues, cast and credits",
              "screens":summary,"candy":candy_summary,"funky":funky_summary,"cranky":cranky_summary,
              "ship_credits":{"records":len(ship_credits["roles"])+2},
              "ending_credits":{"records":len(ending_credits["headings"])},
              "cast":{"headings":len(cast["headings"]),"remarks":len(cast["dialogue"])},
              "cranky_tips":tips_summary,"patchset_sha256":patchset,
              "regions":[{"offset":f"0x{offset:06X}","bytes":len(data),"after_sha256":hashlib.sha256(data).hexdigest()}
                         for offset,data in changes],"source_rom_written":False}
    (out/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(manifest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
