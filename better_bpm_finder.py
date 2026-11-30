import sys
import numpy as np
import librosa
from collections import Counter

audio_path = sys.argv[1] if len(sys.argv) > 1 else "/path/to/audio.mp3"

y, sr = librosa.load(audio_path, sr=None, mono=True)

skip_values = [0, 4, 8, 12, 16, 24]
start_bpms = [70, 75, 80, 85, 90, 100, 120, 130, 140, 145, 147, 150, 160, 170]

results = []

for skip in skip_values:
    start_sample = int(skip * sr)
    y2 = y[start_sample:] if start_sample < len(y) else y

    if len(y2) < sr * 10:
        continue

    # Drums/percussive tarafı ayır
    _, y_perc = librosa.effects.hpss(y2)

    onset_env = librosa.onset.onset_strength(y=y_perc, sr=sr)

    for start_bpm in start_bpms:
        try:
            tempo, beat_frames = librosa.beat.beat_track(
                onset_envelope=onset_env,
                sr=sr,
                start_bpm=start_bpm,
                tightness=100
            )

            if hasattr(tempo, "__len__"):
                tempo = tempo[0]

            tempo = float(tempo)

            if 60 <= tempo <= 200:
                results.append((tempo, skip, start_bpm))

        except Exception:
            pass

print("\n--- Ham Sonuçlar ---")
for tempo, skip, start_bpm in results:
    print(f"{tempo:.2f} BPM | skip={skip}s | start_bpm={start_bpm}")

rounded = [round(t[0]) for t in results]
counter = Counter(rounded)

print("\n--- En Çok Tekrarlanan Yuvarlak BPM'ler ---")
for bpm, count in counter.most_common():
    print(f"{bpm} BPM -> {count} kez")

print("\n--- Aday BPM'ler ---")
unique_tempos = sorted(set(round(t[0], 2) for t in results))

for tempo in unique_tempos:
    print(f"{tempo:.2f} BPM | half-time: {tempo / 2:.2f}")

print("\nNot:")
print("En çok tekrar eden BPM genelde en güvenilir adaydır.")
print("Ama final kararı FL Studio grid + 16 bar kontrolü verir.")