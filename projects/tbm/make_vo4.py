import asyncio, edge_tts, os
# Voice fun untuk audience anak 5-7 tahun (permintaan pengguna 16 Des 2026):
# ArdiNeural lebih ceria: rate +4%, pitch +0Hz (sampel 8 pilihan pengguna), naskah playful.
# Istilah Inggris tetap fonetis ala pelafalan Inggris.
segs=[
 ("vo0","Wah, lihat mesin raksasa ini! Dia menggali terowongan sambil membangun dindingnya sendiri. Dan dia tidak pernah mundur. Kenalin: Tanel Boring Mesyin!"),
 ("vo1","Sebelum menggali, Ti Bi Em dirakit di lonc syaft, lubang raksasa ke bawah tanah. Krein besar menurunkan potongannya satu per satu. Berat banget, loh!"),
 ("vo2","Di paling depan ada katerhed, piringan baja raksasa yang berputar-putar. Disk kater-nya menekan tanah dan batuan. Krek... krek... pecah deh sedikit demi sedikit!"),
 ("vo3","Tanah galiannya masuk ke ruang bertekanan. Tekanannya dijaga seimbang supaya tanah tidak runtuh. Lalu skru kenveier membuangnya ke belakang, seperti bor raksasa!"),
 ("vo4","Belum selesai! Belt kenveier membawa tanahnya jauh ke belakang, lalu dimuat ke gerbong mak kar dan diangkut keluar terowongan. Jalan terus!"),
 ("vo5","Terus, siapa yang mendorong mesin seberat ini? Thrast silinder! Silinder hidrolik ini menekan ring beton di belakangnya, dan... dorong! Mesinnya maju sedikit demi sedikit."),
 ("vo6","Segmen betonnya datang dari permukaan naik kendaraan khusus, malti servis vihikel. Dia melaju di reil sementara di dalam terowongan yang baru jadi. Tut tut!"),
 ("vo7","Segmen irektor memasangnya satu per satu sampai jadi ring utuh. Lalu graut disuntikkan ke celahnya, mengunci ring supaya tidak bergeser. Kuat deh!"),
 ("vo8","Kok Ti Bi Em tidak melenceng, ya? Sinar leiser dari belakang menembak target di mesin. Komputer mengecek posisinya terus, presisinya sampai sentimeter. Hebat, kan?"),
 ("vo9","Di dalam terowongan, udara segar dipompa lewat dak ventilasi fleksibel. Udara kotor dan debu dibuang keluar, supaya kru bisa bernapas lega dan mesin tidak kepanasan."),
 ("vo10","Kalau disk kater-nya aus, harus diganti. Kru masuk ruang bertekanan dengan prosedur haiberbarik, seperti penyelam. Lalu kater diganti satu per satu di belakang katerhed."),
 ("vo11","Di tanah yang berair, versi sleri memakai lumpur bertekanan yang dialirkan lewat pipa. Lumpur ini menahan air tanah, sambil membawa hasil galian keluar. Pintar, ya?"),
 ("vo12","Dan akhirnya... breikthru! Katerhed menembus dinding syaft penerima. Mesin yang berbulan-bulan di bawah tanah akhirnya melihat cahaya lagi. Hore!"),
 ("vo13","Jadi Ti Bi Em itu pabrik berjalan: dirakit di syaft, menggali, mengangkut, membangun, dipandu leiser, sampai tembus di ujung. Keren, kan? Simpan video ini, ya!"),
]
async def main():
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voiceover5"); os.makedirs(out,exist_ok=True)
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="+4%",pitch="+0Hz")
        await c.save(os.path.join(out,name+".mp3")); print(name,os.path.getsize(os.path.join(out,name+".mp3")))
asyncio.run(main())
