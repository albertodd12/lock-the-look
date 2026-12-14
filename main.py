import os

TEXT = """LOCK THE LOOK: one character, every shot.
1) REFERENCE SHEET first: front/side/3-4/back, 6 expressions, 4 poses, palette, outfit+prop close-ups. Anchors never change: face, eye/hair colour+style, 1 signature mark, outfit silhouette, 3 palette colours, head:body ratio. Name her once: 'Mika, 9, bob+red clip, teal hoodie, amber eyes.'
2) LOCK: same seed family + character reference/IP-Adapter/LoRA (.7-.85) every shot; wardrobe, prop, room frozen; new scene = new background plate only.
3) SHOT TEMPLATE: '[anchors verbatim]+[action]+[shot/angle]+[lighting]+[style]'; negative: 'different face, extra fingers, outfit change, text, morphing'. One action per 3-5s clip; end frame N = start frame N+1.
4) VOICE: one preset/cloned voice, fixed pitch+pace; script 2.5 words/sec; TTS first, lip-sync mouth to audio, never re-voice per scene. Ambience -24dB, music -18dB ducked, SFX on action beats.
5) FINISH: best of 4 takes; fix drift by re-roll with stronger reference, not prompt edits; deflicker, 24fps interpolate, upscale 2x last; export H.264, -14 LUFS.
TROUBLE: drift->adapter up; outfit swap->anchor it; flicker->motion/CFG down; lips off->shorten line, re-time TTS.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
