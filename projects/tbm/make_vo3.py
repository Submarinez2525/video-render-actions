import asyncio, edge_tts, os
# Voice #7 reflektif mid-low: id-ID-ArdiNeural rate=-4% pitch=-2Hz
# Istilah Inggris ditulis fonetis agar dilafalkan ala bahasa Inggris
# (permintaan pengguna 16 Des 2026), teks layar tetap ejaan aslinya.
segs=[
 ("vo0","Mesin ini menggali terowongan... sambil membangun dindingnya sendiri. Dan dia tidak pernah mundur. Kenalin: Tanel Boring Mesyin."),
 ("vo1","Sebelum menggali, Ti Bi Em dirakit di lonc syaft, lubang vertikal raksasa. Krein menurunkan potongan mesin satu per satu, lalu disambung di dasar syaft."),
 ("vo2","Di paling depan ada katerhed, piringan baja raksasa yang berputar. Disk kater di permukaannya menekan dan memecah tanah serta batuan, sedikit demi sedikit."),
 ("vo3","Tanah galian masuk ke ruang bertekanan. Tekanannya dijaga seimbang supaya tanah di depan tidak runtuh. Lalu skru kenveier membuangnya ke belakang, seperti bor raksasa."),
 ("vo4","Hasil galian tidak berhenti di situ. Belt kenveier membawanya jauh ke belakang, lalu dimuat ke gerbong mak kar dan diangkut keluar terowongan."),
 ("vo5","Lalu siapa yang mendorong mesin seberat ini? Thrast silinder: silinder hidrolik yang menekan ring beton di belakangnya, mendorong seluruh mesin maju beberapa sentimeter tiap menit."),
 ("vo6","Segmen beton datang dari permukaan memakai kendaraan khusus, malti servis vihikel, yang melaju di reil sementara di dalam terowongan yang baru jadi."),
 ("vo7","Segmen irektor memasangnya satu per satu jadi ring utuh. Begitu ring terpasang, graut disuntikkan ke celah antara beton dan tanah, mengunci ring agar tidak bergeser."),
 ("vo8","Lalu bagaimana Ti Bi Em tidak melenceng? Sinar leiser dari belakang menembak target di mesin. Komputer membandingkan posisi dengan jalur rencana, presisinya sampai sentimeter."),
 ("vo9","Di dalam, udara segar dipompa lewat dak ventilasi fleksibel sepanjang terowongan. Udara kotor dan debu dibuang keluar, supaya kru bisa bernapas dan mesin tidak kepanasan."),
 ("vo10","Disk kater yang aus harus diganti. Kru masuk ruang bertekanan dengan prosedur haiberbarik, seperti penyelam, mengganti kater satu per satu di belakang katerhed."),
 ("vo11","Di tanah berair, versi sleri memakai lumpur bertekanan yang dialirkan lewat pipa untuk menahan air tanah, sambil membawa hasil galian keluar."),
 ("vo12","Dan akhirnya breikthru. Katerhed menembus dinding syaft penerima. Mesin yang berbulan-bulan di bawah tanah akhirnya melihat cahaya lagi."),
 ("vo13","Jadi Ti Bi Em itu pabrik berjalan: dirakit di syaft, menggali, mengangkut, membangun, dipandu leiser, sampai tembus di ujung. Simpan video ini!"),
]
async def main():
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voiceover3"); os.makedirs(out,exist_ok=True)
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="-4%",pitch="-2Hz")
        await c.save(os.path.join(out,name+".mp3")); print(name,os.path.getsize(os.path.join(out,name+".mp3")))
asyncio.run(main())
