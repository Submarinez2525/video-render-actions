import asyncio, edge_tts, os
segs=[
 ("vo0","Wah, lihat mesin raksasa ini! Kenalin: Tanel Boring Mesyin! Dia menggali terowongan sambil membangun dindingnya sendiri, dan tidak pernah mundur!"),
 ("vo1","Sebelum menggali, Ti Bi Em dirakit di lonc syaft, lubang raksasa ke bawah tanah. Krein besar menurunkan potongannya satu per satu. Berat banget, loh!"),
 ("vo2","Di paling depan ada katerhed, piringan baja raksasa yang berputar-putar. Disk kater-nya menekan tanah dan batuan. Krek... krek... pecah deh!"),
 ("vo3","Tanah galiannya dibawa belt kenveier jauh ke belakang, lalu dimuat ke gerbong mak kar dan diangkut keluar terowongan. Jalan terus!"),
 ("vo4","Siapa yang mendorong mesin seberat ini? Thrast silinder menekan ring beton di belakangnya, dan... dorong! Mesinnya maju sedikit demi sedikit."),
 ("vo5","Segmen irektor memasang segmen beton satu per satu sampai jadi ring utuh. Lalu graut disuntikkan ke celahnya, mengunci ring supaya tidak bergeser. Kuat deh!"),
 ("vo6","Kok Ti Bi Em tidak melenceng, ya? Sinar leiser menembak target di mesin, komputer mengecek posisinya terus. Presisinya sampai sentimeter. Hebat, kan?"),
 ("vo7","Dan akhirnya... breikthru! Katerhed menembus dinding syaft penerima. Mesin yang berbulan-bulan di bawah tanah akhirnya melihat cahaya lagi. Hore!"),
 ("vo8","Jadi Ti Bi Em itu pabrik berjalan: menggali, mengangkut, membangun, dipandu leiser, sampai tembus di ujung. Keren, kan? Simpan video ini, ya!"),
]
async def main():
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voiceover90"); os.makedirs(out,exist_ok=True)
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="+4%",pitch="+0Hz")
        await c.save(os.path.join(out,name+".mp3")); print(name)
asyncio.run(main())
