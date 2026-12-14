import asyncio, edge_tts, os, sys
# Voice #7 reflektif mid-low: id-ID-ArdiNeural rate=-4% pitch=-2Hz
# (terverifikasi: regenerasi teks sample = ukuran identik 171774 byte)
segs = [
 ("vo0", "Kamu minta video, lalu tiba-tiba link download muncul. Sebenarnya, apa yang terjadi di belakang layar?"),
 ("vo1", "Pertama, Muse menulis naskah dan storyboard. Anggap saja ini resep dan sketsa sebelum mulai memasak."),
 ("vo2", "Lalu adegan animasi dua dimensi dibuat sebagai halaman HTML. Presenter, ikon, dan caption, semua digambar dengan kode."),
 ("vo3", "Setelah itu, suara narator, musik latar, dan efek suara digabung jadi satu jalur audio."),
 ("vo4", "Render finalnya tidak di sini. File dikirim ke GitHub Actions, komputer awan yang memotret tiap frame menjadi video MP4."),
 ("vo5", "MP4 diunduh, dibuat versi ringan untuk WhatsApp, diunggah ke storage, lalu link-nya dikirim ke kamu. Video berikutnya, mau bahas apa?"),
 ("verify7", "Fajar menyingsing di Makkah, kota yang tak pernah benar-benar tidur. Ribuan langkah mengelilingi Ka'bah, doa demi doa. Semoga kita dipanggil menjadi tamu-Nya."),
]
async def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for name, text in segs:
        c = edge_tts.Communicate(text, "id-ID-ArdiNeural", rate="-4%", pitch="-2Hz",
                                 proxy=os.environ.get("https_proxy") or None)
        await c.save(os.path.join(out, name + ".mp3"))
        print(name, os.path.getsize(os.path.join(out, name + ".mp3")))
asyncio.run(main())
