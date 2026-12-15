import asyncio, edge_tts, os
segs=[
 ("vo0","Mesin ini menggali terowongan... sambil membangun dindingnya sendiri. Dan dia tidak pernah mundur. Kenalin: Tunnel Boring Machine."),
 ("vo1","Sebelum menggali, TBM dirakit di launch shaft, lubang vertikal raksasa. Crane menurunkan potongan mesin satu per satu, lalu disambung di dasar shaft."),
 ("vo2","Di paling depan ada cutterhead, piringan baja raksasa yang berputar. Disc cutter di permukaannya menekan dan memecah tanah serta batuan, sedikit demi sedikit."),
 ("vo3","Tanah galian masuk ke ruang bertekanan. Tekanannya dijaga seimbang supaya tanah di depan tidak runtuh. Lalu screw conveyor membuangnya ke belakang, seperti bor raksasa."),
 ("vo4","Hasil galian tidak berhenti di situ. Belt conveyor membawanya jauh ke belakang, lalu dimuat ke gerbong muck car dan diangkut keluar terowongan."),
 ("vo5","Lalu siapa yang mendorong mesin seberat ini? Thrust cylinder: silinder hidrolik yang menekan ring beton di belakangnya, mendorong seluruh mesin maju beberapa sentimeter tiap menit."),
 ("vo6","Segmen beton datang dari permukaan memakai kendaraan khusus, multi-service vehicle, yang melaju di rel sementara di dalam terowongan yang baru jadi."),
 ("vo7","Segment erector memasangnya satu per satu jadi ring utuh. Begitu ring terpasang, grout disuntikkan ke celah antara beton dan tanah, mengunci ring agar tidak bergeser."),
 ("vo8","Lalu bagaimana TBM tidak melenceng? Sinar laser dari belakang menembak target di mesin. Komputer membandingkan posisi dengan jalur rencana, presisinya sampai sentimeter."),
 ("vo9","Di dalam, udara segar dipompa lewat duct ventilasi fleksibel sepanjang terowongan. Udara kotor dan debu dibuang keluar, supaya kru bisa bernapas dan mesin tidak kepanasan."),
 ("vo10","Disc cutter yang aus harus diganti. Kru masuk ruang bertekanan dengan prosedur hyperbaric, seperti penyelam, mengganti cutter satu per satu di belakang cutterhead."),
 ("vo11","Di tanah berair, versi slurry memakai lumpur bertekanan yang dialirkan lewat pipa untuk menahan air tanah, sambil membawa hasil galian keluar."),
 ("vo12","Dan akhirnya... breakthrough! Cutterhead menembus dinding shaft penerima. Mesin yang berbulan-bulan di bawah tanah akhirnya melihat cahaya lagi."),
 ("vo13","Jadi TBM itu pabrik berjalan: dirakit di shaft, menggali, mengangkut, membangun, dipandu laser, sampai tembus di ujung. Simpan video ini!"),
]
async def main():
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voiceover"); os.makedirs(out,exist_ok=True)
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="-4%",pitch="-2Hz")
        await c.save(os.path.join(out,name+".mp3")); print(name,os.path.getsize(os.path.join(out,name+".mp3")))
asyncio.run(main())
