import os

TEXT = """LOCK THE LOOK: same girl, every shot.
1) REFERENCE SHEET: front/side/back, 6 expressions, palette, outfit close-ups. Anchors fixed: face, hair/eye colour+style, 1 signature mark, outfit, 3 palette colours, proportions. 'Mika, 9, bob+red clip, teal hoodie, amber eyes.'
2) LOCK: same seed + reference/IP-Adapter/LoRA (.7-.85) every shot; wardrobe/prop/room frozen; new scene = new background.
3) TEMPLATE: '[anchors verbatim]+[action]+[shot/angle]+[light]+[style]'; negative: 'different face, extra fingers, outfit change, text, morphing'. One action/3-5s clip; end frame N = start N+1.
4) VOICE: one preset/cloned voice, fixed pitch+pace; script 2.5 words/sec; TTS first, lip-sync to audio, never re-voice. Ambience -24dB, music -18dB ducked, SFX on beats.
5) FINISH: best of 4 takes; drift fixed by re-roll, stronger reference, not prompt edits; deflicker, 24fps, upscale 2x last; H.264, -14 LUFS.
TROUBLE: drift->adapter up; outfit swap->anchor it; flicker->motion down; lips off->shorten line.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
