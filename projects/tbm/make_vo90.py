import asyncio, edge_tts, os
segs=[
 ("vo0","Wah, lihat mesin raksasa ini! Kenalin: Tanel Boring Mesyin! Dia menggali sambil membangun dindingnya sendiri!"),
 ("vo1","Sebelum menggali, Ti Bi Em dirakit di lonc syaft. Krein besar menurunkan potongannya satu per satu. Berat banget, loh!"),
 ("vo5","Segmen irektor memasang segmen beton jadi ring utuh, lalu graut mengunci celahnya. Kuat deh!"),
 ("vo6","Kok tidak melenceng? Sinar leiser dan komputer mengecek posisinya terus, presisi sampai sentimeter!"),
 ("vo7","Dan akhirnya... breikthru! Katerhed menembus dinding syaft penerima dan melihat cahaya lagi. Hore!"),
 ("vo8","Jadi Ti Bi Em itu pabrik berjalan: menggali, mengangkut, membangun, sampai tembus. Keren, kan? Simpan video ini, ya!"),
]
async def main():
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voiceover90"); os.makedirs(out,exist_ok=True)
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="+4%",pitch="+0Hz")
        await c.save(os.path.join(out,name+".mp3")); print(name)
asyncio.run(main())
