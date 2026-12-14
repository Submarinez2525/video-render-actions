"""Generate Indonesian neural voiceover (edge-tts) and mix it over the
new soundtrack bed, timed to the on-screen captions. Output: audio.mp3
Runs in GitHub Actions (direct internet); Whisper is speech-to-text and
cannot do this - it is only used afterwards to verify the narration."""
import asyncio, os, subprocess, sys

SEGMENTS = [
    # (start_s, max_dur_s, rate, text)  -- matches caption timing in index.html
    (0.6, 5.0, "+0%", "Fajar menyingsing di Makkah, kota yang tak pernah benar-benar tidur."),
    (5.8, 5.85, "+10%", "Ribuan langkah mengelilingi Ka'bah. Tawaf, putaran demi putaran, doa demi doa."),
    (11.8, 5.85, "+5%", "Di setiap sudut, ada air mata dan harapan, yang dititipkan kepada Yang Maha Mendengar."),
    (17.8, 5.45, "+8%", "Senja turun, lampu-lampu Masjidil Haram menyala, dan langkah-langkah itu tak pernah berhenti."),
    (23.4, 4.25, "+15%", "Malam tiba dengan tenang, hati yang gelisah pulang dengan damai."),
    (27.8, 2.1, "+20%", "Semoga kita dipanggil menjadi tamu-Nya."),
]
VOICE = "id-ID-ArdiNeural"  # natural male Indonesian neural voice

async def generate():
    import edge_tts
    os.makedirs("voiceover", exist_ok=True)
    for i, (_, _, rate, text) in enumerate(SEGMENTS):
        c = edge_tts.Communicate(text, VOICE, rate=rate, pitch="-2Hz")
        await c.save(f"voiceover/vo{i}.mp3")
        print(f"vo{i} generated")

def probe(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path], text=True)
    return float(out.strip())

def mix():
    inputs = ["-i", "soundtrack.mp3"]
    filters = ["[0:a]aresample=44100,lowpass=f=6500,volume=0.55[bed]"]
    labels = []
    for i, (start, maxdur, _, _) in enumerate(SEGMENTS):
        inputs += ["-i", f"voiceover/vo{i}.mp3"]
        dur = probe(f"voiceover/vo{i}.mp3")
        tempo = min(max(dur / maxdur, 1.0), 1.28) if dur > maxdur else 1.0
        print(f"vo{i}: {dur:.2f}s window {maxdur}s atempo {tempo:.3f} start {start}s")
        delay = int(start * 1000)
        filters.append(
            f"[{i+1}:a]aresample=44100,pan=stereo|c0=c0|c1=c0,"
            f"highpass=f=75,atempo={tempo:.4f},volume=1.12,"
            f"adelay={delay}|{delay}[v{i}]")
        labels.append(f"[v{i}]")
    filters.append("".join(labels) +
                   f"amix=inputs={len(SEGMENTS)}:normalize=0[vo]")
    filters.append("[vo]asplit=2[vo1][vosc]")
    filters.append("[bed][vosc]sidechaincompress=threshold=0.025:ratio=9:"
                   "attack=18:release=420:makeup=1[ducked]")
    filters.append("[ducked][vo1]amix=inputs=2:normalize=0,"
                   "loudnorm=I=-14:TP=-1.5:LRA=9,atrim=0:30,asetpts=N/SR/TB[out]")
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
        "-filter_complex", ";".join(filters), "-map", "[out]",
        "-codec:a", "libmp3lame", "-b:a", "192k", "audio.mp3"]
    subprocess.run(cmd, check=True)
    print("audio.mp3 mixed, duration", probe("audio.mp3"))

if __name__ == "__main__":
    if "--mix-only" not in sys.argv:
        asyncio.run(generate())
    mix()
