"""Pilot layout and data-only boundaries with synthetic ROM bytes."""
import importlib.util
import json
from pathlib import Path
import struct
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
spec = importlib.util.spec_from_file_location("menu_pilot", ROOT/"scripts/generate_ptbr_menu_pilot.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PilotTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((ROOT/"localization/pt-BR/menu-pilot.json").read_text(encoding="utf-8"))
        data = bytearray(4194304)
        for offset, expected in ((0xf746,"a9776a"),(0xf759,"a9776a"),(0xf7f0,"a9be7f")):
            data[offset:offset+3] = bytes.fromhex(expected)
        data[0xdfaa:0xdfb3] = bytes.fromhex("a2ef00a99eb8a0202c")
        data[0xdff8:0xdfff] = bytes.fromhex("bf9eb2ef09001c")
        data[0xe08c:0xe08f] = bytes.fromhex("ffe7ef")
        data[0x39aa62:0x39aa69]=bytes.fromhex("b8 b2 87 00 1b e0 07")
        data[0xf7a9:0xf7b2] = bytes.fromhex("a2 f1 00 a9 87 c8 a0 00 01")
        for index, tile in enumerate(range(219, 255)):
            struct.pack_into("<H", data, 0x31c887+index*2, tile | 7 << 10)
        struct.pack_into("<H", data, 0x31c2c7, 220)
        data[0x31ea67] = 219
        data[0x3887b2:0x3887b2+63*32] = bytes([255]) * (63*32)
        self.rom = bytes(data)

    def test_menu_regions_keep_glow_masks_aligned_by_player_mode(self):
        # Supply synthetic distinct text tiles, leaving tile zero for the Kongs' area.
        data=bytearray(self.rom)
        for i in range(896):
            if i%32>=12: struct.pack_into('<H',data,0x2f86be+i*2,1+i%100)
        for i in range(96):
            struct.pack_into("<H", data, 0x2fb29e+i*2, i+1)
        font = 0x3887b2
        source_glyph = module.encode_tile([[15, 1, 0, 0, 0, 0, 0, 0] for _ in range(8)])
        data[font:font + 63 * 32] = source_glyph * 63
        self.rom=bytes(data)
        before=self.rom
        patches, _ = module.make_patch(self.rom, self.config)
        expected = {(0x31c2c7,0x5c0),(0x31c887,0x100),(0x31c987,0x20e0),
                    (0x2f86be,0x700),(0x2f8dbe,0x24e0),(0x2fb29e,0x600),(0x2fb89e,0x2c20)}
        self.assertEqual({(offset,len(data)) for offset,data in patches},expected)
        self.assertEqual(self.rom,before)
        file_gfx = dict(patches)[0x31c987]
        self.assertEqual(file_gfx[:132*32], self.rom[0x31c987:0x31c987+132*32])
        title_map = dict(patches)[0x31c887]
        placed = {cell & 1023 for (cell,) in struct.iter_unpack("<H", title_map)} - {0}
        self.assertEqual(len(placed), 22)
        self.assertTrue(placed <= set(range(221, 255)))
        for tile in set(range(160, len(file_gfx)//32)) - placed:
            start = tile*32
            self.assertEqual(file_gfx[start:start+32], self.rom[0x31c987+start:0x31c987+start+32])
        player = dict(patches)[0x2f86be]
        glow_map, glow_gfx = (dict(patches)[offset] for offset in (0x2fb29e, 0x2fb89e))
        for label, glow_y in zip(self.config["player_select"]["labels"], (3, 10, 19)):
            for row in range(len(label["text"].splitlines()) * 2):
                x = label["x"]
                position = (glow_y+row)*32+x
                self.assertEqual(struct.unpack_from("<H", player, 2*((label["y"]+row)*32+x))[0] >> 10, 6)
                tile = struct.unpack_from("<H", glow_map, 2*position)[0]
                self.assertGreater(tile, 0)
                self.assertEqual(module.decode_tile(glow_gfx[tile*32:tile*32+32]),
                                 [[15, 0, 0, 0, 0, 0, 0, 0] for _ in range(8)])
        self.assertFalse(any(word for i, (word,) in enumerate(struct.iter_unpack("<H", glow_map)) if i%32 < 12))

    def test_bad_menu_pointer_rejected(self):
        with self.assertRaisesRegex(ValueError,"pointer guard"):
            module.make_patch(bytes(4194304),self.config)

    def test_game_over_reuses_tiles_without_overwriting_the_portrait(self):
        data = bytearray(self.rom)
        data[0xDEAE:0xDEBB] = bytes.fromhex("a2c400a9aa68a0007022ad99b9")
        data[0xDEC1:0xDECE] = bytes.fromhex("a2f800a92877a0000722ad99b9")
        map_start, graphics_start = module.GAME_OVER_TILEMAP, module.GAME_OVER_GRAPHICS
        for cell, tile in enumerate(range(1, 160)):
            struct.pack_into("<H", data, map_start + cell * 2, tile)
        portrait_cell = 10 * 32 + 6
        struct.pack_into("<H", data, map_start + portrait_cell * 2, 1)
        data[graphics_start + 32:graphics_start + 64] = bytes([0x55]) * 32

        patches = dict(module.make_game_over(bytes(data), self.config["game_over"]))
        tilemap = struct.unpack("<896H", patches[map_start])
        self.assertEqual(len(patches[graphics_start]), module.GAME_OVER_GRAPHICS_BYTES)
        self.assertEqual(patches[graphics_start][32:64], bytes([0x55]) * 32)
        self.assertEqual(tilemap[portrait_cell], 1)
        self.assertEqual(tilemap.count(1), 1)
        self.assertTrue(any(tilemap[3 * 32:7 * 32]))
        self.assertTrue(any(tilemap[22 * 32:26 * 32]))
        self.assertFalse(any(tilemap[:3 * 32]))
        self.assertFalse(any(tilemap[26 * 32:]))

    def test_bad_game_over_pointer_rejected(self):
        with self.assertRaisesRegex(ValueError, "game-over DMA pointer guard"):
            module.make_game_over(self.rom, self.config["game_over"])

    def test_opening_caption_only_reuses_caption_tiles(self):
        data = bytearray(self.rom)
        for offset, signature in (
            (0xBB34, "a2e600a9e4bea0400322ad99b9"),
            (0xBCE3, "a2e600a924c2a0401422ad99b9"),
            (0xBCFD, "a22615a964d6a0401422ad99b9"),
        ):
            pointer = bytes.fromhex(signature)
            data[offset:offset + len(pointer)] = pointer
        logo_map, graphics_start = 0x26BEE4, 0x26C224
        caption_start = logo_map + 9 * 32 * 2
        struct.pack_into("<H", data, logo_map, 8)
        struct.pack_into("<H", data, caption_start, 8)
        for index, tile in enumerate(range(0xF4, 0x122), start=1):
            struct.pack_into("<H", data, caption_start + index * 2, tile)

        (map_start, packed), (start, graphics) = module.make_opening_caption(bytes(data), self.config["opening"])
        self.assertEqual(map_start, caption_start)
        self.assertEqual(len(packed), 4 * 32 * 2)
        drawn_tiles = {word & 0x3ff for (word,) in struct.iter_unpack("<H", packed)} - {0}
        self.assertTrue(drawn_tiles)
        self.assertTrue(drawn_tiles <= set(range(0xF4, 0x122)))
        self.assertEqual(start, graphics_start + min(drawn_tiles) * 32)
        self.assertEqual(len(graphics), (max(drawn_tiles) - min(drawn_tiles) + 1) * 32)

    def test_unsupported_accent_rejected(self):
        with self.assertRaisesRegex(ValueError,"Unsupported"):
            module.glyph(self.rom,0x3887af,"Ê")

    def test_exit_sign_preserves_post_and_fits_the_accent(self):
        data = bytearray(self.rom)
        source = module.EXIT_SIGN_GRAPHICS
        header = module.SIGN_SPRITE_HEADER
        wood = module.encode_tile([[4] * 8 for _ in range(8)])
        for start in (0x022B34, source):
            data[start - len(header):start] = header
            data[start:start + 14 * 32] = wood * 14
        offset, graphics = module.make_exit_sign(bytes(data), self.config["exit_sign"])
        self.assertEqual(offset, source)
        self.assertEqual(len(graphics), 14 * 32)
        self.assertEqual(graphics[8 * 32:10 * 32], wood * 2)
        panel = [[0] * 32 for _ in range(16)]
        for n, (x0, y0) in enumerate(module.SIGN_TILES):
            if y0 < 16:
                for y, row in enumerate(module.decode_tile(graphics[n * 32:(n + 1) * 32])):
                    panel[y0 + y][x0:x0 + 8] = row
        self.assertEqual(panel[4][17], 14)
        self.assertEqual(panel[5][16], 14)
        self.assertEqual(panel[6][16], 4)

    def test_stop_go_barrel_keeps_its_silhouette_in_both_states(self):
        data = bytearray(self.rom)
        wood = module.encode_tile([[4] * 8 for _ in range(8)])
        bottom = module.encode_tile([[0] + [4] * 7] + [[4] * 8 for _ in range(6)] + [[0] * 8])
        for start, signature in module.STOP_GO_SPRITES.values():
            header = bytes.fromhex(signature)
            data[start - len(header):start] = header
            data[start:start + 19 * 32] = wood * 8 + bottom * 3 + wood * 8
        patches = module.make_stop_go_barrel(bytes(data), self.config["stop_go_barrel"])
        self.assertEqual([start for start, _ in patches], [0x381428, 0x227D18])
        for start, graphics in patches:
            self.assertEqual(len(graphics), 19 * 32)
            self.assertNotEqual(graphics, data[start:start + len(graphics)])
            self.assertEqual(graphics[8 * 32:11 * 32], bottom * 3)
            for offset in range(0, len(graphics), 32):
                tile = module.decode_tile(graphics[offset:offset + 32])
                original = module.decode_tile(data[start + offset:start + offset + 32])
                self.assertEqual([[bool(color) for color in row] for row in tile],
                                 [[bool(color) for color in row] for row in original])

    def test_cave_sign_rejects_a_tile_shared_elsewhere_on_map(self):
        data = bytearray(self.rom)
        for tilemap, graphics, _, _, _, palettes in module.CAVE_SIGN_LAYOUTS:
            palette, (_, _, wood) = next(iter(palettes.items()))
            tile = module.encode_tile([[wood[0]] * 8 for _ in range(8)])
            for index in range(896):
                struct.pack_into("<H", data, tilemap + index * 2, index | palette << 10)
            data[graphics:graphics + 896 * 32] = tile * 896
        spec = self.config["cave_signs"]
        patches = module.make_cave_signs(bytes(data), spec)
        self.assertTrue(patches)
        tilemap, graphics, _, _, _, palettes = module.CAVE_SIGN_LAYOUTS[0]
        offset = patches[0][0]
        struct.pack_into("<H", data, tilemap, (offset - graphics) // 32 | next(iter(palettes)) << 10)
        with self.assertRaisesRegex(ValueError, "reused"):
            module.make_cave_signs(bytes(data), spec)

    def test_chimp_mine_signs_build_and_validate_tile_constraints(self):
        data = bytearray(self.rom)
        for index in range(896):
            struct.pack_into("<H", data, module.CHIMP_TILEMAP + index * 2, index | (7 << 10))
        wood7 = module.encode_tile([[2] * 8 for _ in range(8)])
        data[module.CHIMP_GRAPHICS:module.CHIMP_GRAPHICS + 896 * 32] = wood7 * 896
        wood4 = module.encode_tile([[11] * 8 for _ in range(8)])
        for ty in range(16, 19):
            for tx in range(16, 20):
                idx = ty * 32 + tx
                struct.pack_into("<H", data, module.CHIMP_TILEMAP + idx * 2, idx | (4 << 10))
                data[module.CHIMP_GRAPHICS + idx * 32:module.CHIMP_GRAPHICS + (idx + 1) * 32] = wood4
        right_idx = 21 * 32 + 23
        struct.pack_into("<H", data, module.CHIMP_TILEMAP + right_idx * 2, right_idx | (4 << 10))
        data[module.CHIMP_GRAPHICS + right_idx * 32:module.CHIMP_GRAPHICS + (right_idx + 1) * 32] = wood4

        spec = self.config["chimp_mine_signs"]
        patches = module.make_chimp_mine_signs(bytes(data), spec)
        self.assertTrue(patches)
        self.assertIn((module.CHIMP_TILEMAP + right_idx * 2, struct.pack("<H", right_idx | (7 << 10))), patches)
        self.assertFalse(any(offset == module.CHIMP_TILEMAP + right_idx * 2 and len(b) > 2 for offset, b in patches))

        # Reused tile must be rejected
        reused = bytearray(data)
        struct.pack_into("<H", reused, module.CHIMP_TILEMAP, (17 * 32 + 17) | (4 << 10))
        with self.assertRaisesRegex(ValueError, "reused"):
            module.make_chimp_mine_signs(bytes(reused), spec)

        # Flipped tile must be rejected
        flipped = bytearray(data)
        struct.pack_into("<H", flipped, module.CHIMP_TILEMAP + (22 * 32 + 15) * 2, (22 * 32 + 15) | (7 << 10) | 0x4000)
        with self.assertRaisesRegex(ValueError, "flipped"):
            module.make_chimp_mine_signs(bytes(flipped), spec)

        # Invalid label rejected
        with self.assertRaisesRegex(ValueError, "Chimp Exit"):
            module.make_chimp_mine_signs(bytes(data), {**spec, "exit": "EXIT"})

    def test_accent_marks_fit_cell(self):
        for c in "ÃÇ":
            glyph=module.glyph(self.rom,0x3887af,c)
            self.assertEqual((len(glyph),len(glyph[0])),(16,8))
            self.assertTrue(any(any(row) for row in glyph))

    def test_overlong_label_rejected(self):
        self.config["file_select"]["labels"][0]["x"] = 31
        with self.assertRaisesRegex(ValueError,"exceeds"):
            module.make_patch(self.rom,self.config)

    def test_planar_encoding(self):
        self.assertEqual(module.encode_tile([[15]*8 for _ in range(8)]),bytes([255]*32))
        self.assertEqual(module.encode_tile([[1]*8 for _ in range(8)]),bytes([255,0]*8+[0]*16))


if __name__ == "__main__":
    unittest.main()
