import os

TEXT = """LOCK THE LOOK — one character, every shot.
1) REFERENCE SHEET first: front/side/3-4/back, 6 expressions, 4 poses, palette swatches, outfit + prop close-ups. Identity anchors, never change: face shape, eye/hair colour+style, 1 signature mark, outfit silhouette, 3 palette colours, head:body ratio. Name her once: 'Mika, 9, bob+red clip, teal hoodie, amber eyes.'
2) LOCK: same seed family, character reference/IP-Adapter/LoRA (weight .7-.85) on every shot; wardrobe, prop, room layout frozen; new scene = new background plate only.
3) SHOT TEMPLATE: '[anchor block verbatim] + [action] + [shot size/angle] + [lighting] + [style tags]'; negative: 'different face, extra fingers, outfit change, text, watermark, morphing'. One action per 3-5s clip; end frame of shot N = start frame of N+1.
4) VOICE: one cloned/preset voice, fixed pitch+pace; script timed 2.5 words/sec; TTS first, animate mouth to audio (lip-sync pass), never regenerate voice per scene. Ambience bed -24dB, music -18dB ducked under dialogue, SFX on action beats only.
5) FINISH: pick best of 4 takes/shot; fix drift by re-rolling with stronger reference, not prompt edits; deflicker, interpolate 24fps, upscale 2x last; export 1080x1920 (or 16:9), H.264, loudness -14 LUFS.
TROUBLE: face drift->raise adapter weight; outfit swap->add outfit to anchor; flicker->lower motion/CFG; lip mismatch->shorten line, re-time TTS.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
