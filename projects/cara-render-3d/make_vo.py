import asyncio, edge_tts
segs = [
 ("vo0", "Pernah kepikiran, gimana video ini bisa sampai ke HP kamu? Begini alurnya."),
 ("vo1", "Pertama, kamu kirim permintaan. Muse menyusun naskah dan storyboard-nya."),
 ("vo2", "Lalu scene tiga dimensi dibangun dengan Three.js. Kamera, cahaya, dan gerakannya diatur per detik."),
 ("vo3", "Suara narator, musik, dan efek suara digabung. Caption Bahasa Indonesia disinkronkan."),
 ("vo4", "Render finalnya dikerjakan GitHub Actions. Ribuan frame digambar jadi satu file MP4."),
 ("vo5", "MP4 diunduh, dibuat versi ringan untuk WhatsApp, diunggah ke storage, dan link-nya terkirim ke kamu. Selesai!"),
 ("verify7", "Fajar menyingsing di Makkah, kota yang tak pernah benar-benar tidur. Ribuan langkah mengelilingi Ka'bah, doa demi doa, semoga kita dipanggil menjadi tamu-Nya."),
]
async def main():
    for name, text in segs:
        c = edge_tts.Communicate(text, "id-ID-ArdiNeural", rate="-4%", pitch="-2Hz")
        await c.save(f"voiceover/{name}.mp3")
        print(name, "ok")
asyncio.run(main())

async def variants():
    text = "Fajar menyingsing di Makkah, kota yang tak pernah benar-benar tidur. Ribuan langkah mengelilingi Ka'bah, doa demi doa, semoga kita dipanggil menjadi tamu-Nya."
    for name, rate, pitch in [("v_p8","-4%","-8Hz"),("v_p14","-4%","-14Hz"),("v_p20","-4%","-20Hz"),
                              ("v_p14r6","+6%","-14Hz"),("v_p14r0","+0%","-14Hz")]:
        c = edge_tts.Communicate(text, "id-ID-ArdiNeural", rate=rate, pitch=pitch)
        await c.save(f"voiceover/{name}.mp3")
        print(name, "ok")
asyncio.run(variants())
