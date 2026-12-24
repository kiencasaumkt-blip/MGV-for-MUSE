---
name: omnivoice
description: Generate expressive local speech in 600+ languages (including Vietnamese) using k2-fsa/OmniVoice with Voice Design, Zero-Shot Speaker Lock, and native non-verbal emotion tags ([laughter], [sigh], [surprise-oh], [question-en]). Use when creating expressive AI voiceovers for videos, podcasts, or automated pipelines.
---

# OmniVoice (`k2-fsa/OmniVoice`)

Local neural TTS engine by Xiaomi / k2-fsa supporting 600+ languages (including Vietnamese `language="vi"`), Voice Design via `instruct`, zero-shot voice cloning / speaker locking, and 13 native inline non-verbal tags.

## Installation (CPU-safe for 4GB VRAM / older NVIDIA drivers)

```powershell
python -m pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
python -m pip install omnivoice soundfile faster-whisper
```

## Native Non-Verbal Expressive Tags (Max 1 tag per sentence)

OmniVoice natively tokenizes these 13 bracket tags — **never** use ElevenLabs tags (`[excited]`, `[whispers]`, `[happy]`, `[sad]`) because OmniVoice will speak them literally:

- Core emotion: `[laughter]`, `[sigh]`
- Confirmation / dissatisfaction: `[confirmation-en]`, `[dissatisfaction-hnn]`
- Questioning inflection: `[question-en]`, `[question-ah]`, `[question-oh]`, `[question-ei]`, `[question-yi]`
- Surprise: `[surprise-ah]`, `[surprise-oh]`, `[surprise-wa]`, `[surprise-yo]`

> Always strip all `[...]` tags before rendering on-screen captions!

## Valid Voice Design `instruct` Attributes (Whitelist)

Comma-separated English tags (at most 1 per category):
- **Gender:** `female`, `male`
- **Age:** `child`, `teenager`, `young adult`, `middle-aged`, `elderly`
- **Pitch:** `very low pitch`, `low pitch`, `moderate pitch`, `high pitch`, `very high pitch`
- **Style:** `whisper`

## Recommended Multi-Scene Workflow (Consistent Voice + Expressive Prosody)

1. Generate Scene 1 using Voice Design (`instruct="female, young adult, high pitch"`, `language="vi"`, `num_step=16`).
2. Save Scene 1 audio as `anchor.wav` and lock the speaker via `model.create_voice_clone_prompt(ref_audio="anchor.wav", ref_text=anchor_text)` (or `ref_audio`/`ref_text` args).
3. Synthesize remaining scenes passing the locked speaker prompt + per-scene `instruct` pitch nudges (`low pitch` for serious beats, `high pitch` for hooks/reveals) + per-scene `speed` (`0.95`–`1.14`) + inline expressive tags.
4. Align word-level timestamps on the clean text using `faster-whisper` (`small`, `language="vi"`, `word_timestamps=True`) for karaoke subtitles.
5. Master via FFmpeg (`highpass=f=85`, `equalizer=f=3200:t=q:w=1.2:g=2.4`, `acompressor`, `loudnorm=I=-15:TP=-3:LRA=9`).
