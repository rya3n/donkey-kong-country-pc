"""Compare separate baseline/pilot builds at menu checkpoints and gameplay.

Headless runs use no personal saves. Screenshots and reports stay private.
"""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import subprocess
from generate_ptbr_menu_pilot import (
    make_cave_signs, make_chimp_mine_signs, make_exit_sign, make_game_over, make_opening_caption, make_patch, make_stop_go_barrel,
)
from generate_ptbr_candy_pilot import make_candy_patch
from generate_ptbr_cast import make_cast_patches
from generate_ptbr_funky_pilot import make_funky_patch
from generate_ptbr_cranky_pilot import make_cranky_patch, make_cranky_tips_patch
from generate_ptbr_ending_credits import make_ending_credits_patches
from generate_ptbr_ship_credits import make_ship_credits_patch

ROOT = Path(__file__).resolve().parents[1]


def ppm_pixels(path: Path) -> bytes:
    data = path.read_bytes()
    header = b"P6\n256 224\n255\n"
    if not data.startswith(header) or len(data) != len(header)+256*224*3:
        raise ValueError("Unexpected snapshot format")
    return data[len(header):]


def player_select_prefix(boot: Path, frames: int) -> str:
    steps = []
    for line in boot.read_text(encoding="ascii").splitlines():
        mask, length = line.split()
        count = min(int(length), frames)
        steps.append(f"{mask} {count}\n")
        frames -= count
        if frames == 0:
            return "".join(steps)
    raise ValueError("Boot recipe ends before player selection")


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rom",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    parser.add_argument("--pilot-build", type=Path, default=ROOT / "build/ptbr-pilot")
    args=parser.parse_args()
    out=args.out.resolve()
    if not out.is_relative_to(ROOT/"evidence"):
        parser.error("Evidence must remain in ignored evidence/")
    out.mkdir(parents=True,exist_ok=False)
    original_rom=args.rom.read_bytes()
    config=json.loads((ROOT/"localization/pt-BR/menu-pilot.json").read_text(encoding="utf-8"))
    patches,_=make_patch(original_rom,config)
    patches.extend(make_game_over(original_rom, config["game_over"]))
    patches.extend(make_opening_caption(original_rom, config["opening"]))
    patches.append(make_exit_sign(original_rom, config["exit_sign"]))
    patches.extend(make_stop_go_barrel(original_rom, config["stop_go_barrel"]))
    patches.extend(make_cave_signs(original_rom, config["cave_signs"]))
    patches.extend(make_chimp_mine_signs(original_rom, config["chimp_mine_signs"]))
    candy_config=json.loads((ROOT/"localization/pt-BR/candy-pilot.json").read_text(encoding="utf-8"))
    candy_patches,_=make_candy_patch(original_rom,candy_config)
    patches+=candy_patches
    funky_config=json.loads((ROOT/"localization/pt-BR/funky-pilot.json").read_text(encoding="utf-8"))
    funky_patches,_=make_funky_patch(original_rom,funky_config,candy_config)
    patches+=funky_patches
    cranky_config=json.loads((ROOT/"localization/pt-BR/cranky-pilot.json").read_text(encoding="utf-8"))
    cranky_patches,_=make_cranky_patch(original_rom,cranky_config,candy_config)
    patches+=cranky_patches
    tips_config=json.loads((ROOT/"localization/pt-BR/cranky-tips-pilot.json").read_text(encoding="utf-8"))
    tips_patches,_=make_cranky_tips_patch(original_rom,tips_config,candy_config)
    patches+=tips_patches
    ship_config=json.loads((ROOT/"localization/pt-BR/ship-credits-pilot.json").read_text(encoding="utf-8"))
    ship_start,ship_data=make_ship_credits_patch(original_rom,ship_config,candy_config["accent_slots"])
    patches.append((ship_start,ship_data))
    regions=json.loads((ROOT/"localization/pt-BR/regions.json").read_text(encoding="utf-8"))["regions"]
    ending_config=json.loads((ROOT/"localization/pt-BR/ending-credits-pilot.json").read_text(encoding="utf-8"))
    ending_patches=make_ending_credits_patches(original_rom,ending_config,candy_config,regions)
    patches.extend(ending_patches)
    cast_config=json.loads((ROOT/"localization/pt-BR/cast-pilot.json").read_text(encoding="utf-8"))
    cast_patches=make_cast_patches(original_rom,cast_config,candy_config["accent_slots"])
    patches.extend(cast_patches)
    translated_bytes={i for msg in candy_config["messages"]+funky_config["messages"]+cranky_config["messages"]+tips_config["messages"]
                      for i in range(int(msg["offset"],16),int(msg["offset"],16)+msg["bytes"])}
    translated_bytes.update(range(ship_start,ship_start+len(ship_data)))
    for offset,data in ending_patches+cast_patches:
        translated_bytes.update(range(offset,offset+len(data)))
    patched_rom=bytearray(original_rom)
    for offset,data in patches: patched_rom[offset:offset+len(data)]=data
    for region in regions:
        start,end=int(region["start"],16),int(region["end"],16)
        if any(original_rom[i]!=patched_rom[i] for i in range(start,end) if i not in translated_bytes):
            raise AssertionError("Untranslated text region changed")
    # Every original tile referenced by the Kongs' side must retain its bytes.
    import struct
    mode=config["player_select"]
    tm,gfx=int(mode["tilemap"],16),int(mode["graphics"],16)
    for i in range(int(mode["tilemap_size"],16)//2):
        if i%32>=mode["clear_text_from_x"]: continue
        if original_rom[tm+i*2:tm+i*2+2]!=patched_rom[tm+i*2:tm+i*2+2]:
            raise AssertionError("Kong tilemap changed")
        tile=struct.unpack_from('<H',original_rom,tm+i*2)[0]&1023
        start=gfx+tile*32
        if original_rom[start:start+32]!=patched_rom[start:start+32]:
            raise AssertionError("Kong graphics changed")
    print("Protected names, untranslated text and Kong graphics match the original",flush=True)
    manifest=json.loads((ROOT/"experimental/usa-rev1/pt-BR/menu-pilot/manifest.json").read_text())
    reports=[]
    boot=ROOT/"recipes/usa-rev1/boot-to-jungle.inputs"
    mode_rois=[(80,0,256,224)]
    # The opening's caption tile rows are displayed one scanline higher.
    checkpoints=[(600,[(56,111,200,143)],boot),
                 (1700,[(32,23,224,42),(32,183,120,202)],boot),(2300,mode_rois,boot)]
    mode_prefix=player_select_prefix(boot,2300)
    for presses in (1,2):
        frames=2300+80*presses
        recipe=out/f"{frames}-player-select.inputs"
        recipe.write_text(mode_prefix+"0020 1\n0000 79\n"*presses,encoding="ascii")
        checkpoints.append((frames,mode_rois,recipe))
    checkpoints.append((4800,[],boot))
    for frames,rois,recipe in checkpoints:
        runs={}
        for kind, build in (("baseline", ROOT / "build/usa-rev1"), ("pilot", args.pilot_build.resolve())):
            run_dir=out/f"{frames}-{kind}"
            run_dir.mkdir()
            env={k:v for k,v in os.environ.items() if not k.startswith("DKC_REV1_") and k!="DKC1_PACING_LOG"}
            env.update(SNESRECOMP_TIER2_DIR=str(run_dir),SNESRECOMP_TIER2_MANIFEST=str(run_dir/"tier2.json"))
            run=subprocess.run([str(build / "dkc_rev1_headless.exe"),str(args.rom.resolve()),
                                str(frames),str(run_dir/"frame"),str(recipe)],
                               env=env,capture_output=True,timeout=120)
            (run_dir/"stdout.log").write_bytes(run.stdout)
            (run_dir/"stderr.log").write_bytes(run.stderr)
            if run.returncode: raise RuntimeError(f"{kind} exited {run.returncode}")
            if kind=="pilot" and manifest["patchset_sha256"].encode() not in run.stderr:
                raise AssertionError("Pilot binary contains stale generated data")
            runs[kind]=json.loads(run.stdout)
        keys=("wram_sha256","audio_chain_sha256","interpreted_steps","dispatch_entries","audio_active_frames")
        for key in keys:
            if runs["baseline"][key]!=runs["pilot"][key]:
                raise AssertionError(f"{frames}: {key} diverged")
        before=ppm_pixels(out/f"{frames}-baseline/frame.ppm")
        after=ppm_pixels(out/f"{frames}-pilot/frame.ppm")
        differences=0
        for pixel in range(256*224):
            if before[pixel*3:pixel*3+3]!=after[pixel*3:pixel*3+3]:
                differences+=1
                x,y=pixel%256,pixel//256
                if not any(x0<=x<x1 and y0<=y<y1 for x0,y0,x1,y1 in rois):
                    raise AssertionError(f"{frames}: unexpected visual change at {x},{y}")
        if rois and not differences: raise AssertionError("Menu did not change")
        reports.append({"frames":frames,"guest_state_and_audio_match":True,"changed_pixels":differences,
                        "outside_text_regions_match":True,"frame_sha256":runs["pilot"]["frame_sha256"]})
        print(f"frames={frames}: state/audio match, changed_pixels={differences}, outside text regions match",flush=True)

    focus_counts=[]
    mode_frames = (2300, 2380, 2460)
    menu_pixels = [ppm_pixels(out / f"{frames}-pilot/frame.ppm") for frames in mode_frames]
    for selected, (frames, pixels) in enumerate(zip(mode_frames, menu_pixels)):
        inactive = menu_pixels[(selected + 1) % len(menu_pixels)]
        counts=[]
        for index, label in enumerate(config["player_select"]["labels"]):
            x0=label["x"]*8
            y0=label["y"]*8
            y1=y0+len(label["text"].splitlines())*16
            offsets = range(x0 * 3, 256 * 3, 3)
            cells = [y * 256 * 3 + x for y in range(y0, y1) for x in offsets]
            highlight = {cell for cell in cells if pixels[cell + 1] >= 220}
            counts.append(len(highlight))
            if index == selected:
                # In an unselected reference frame only the glyph face uses this green.
                face = {cell for cell in cells if inactive[cell:cell + 3] == bytes((0, 165, 0))}
                if highlight != face:
                    raise AssertionError(f"{frames}: highlight does not match the resting glyph face")
        if [row for row,count in enumerate(counts) if count] != [selected]:
            raise AssertionError(f"{frames}: player selection highlight is on the wrong row: {counts}")
        focus_counts.append(counts)
    print(f"Player selection highlight follows all three rows: {focus_counts}",flush=True)
    (out/"results.json").write_text(json.dumps({"protected_names_untranslated_text_and_kong_graphics_match":True,
                                               "checkpoints":reports,"player_focus_pixels":focus_counts},
                                              indent=2)+"\n",encoding="utf-8")
    return 0


if __name__=="__main__":
    raise SystemExit(main())
