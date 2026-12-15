import asyncio, edge_tts, os, sys
# Voice #7 reflektif mid-low: id-ID-ArdiNeural rate=-4% pitch=-2Hz
segs=[
 ("vo0","Mesin ini menggali terowongan... sambil membangun dindingnya sendiri. Dan dia tidak pernah mundur. Kenalin: Tunnel Boring Machine."),
 ("vo1","Di paling depan ada cutterhead, piringan baja raksasa yang berputar. Disc cutter di permukaannya menekan dan memecah tanah serta batuan, sedikit demi sedikit."),
 ("vo2","Tanah galian masuk ke ruang bertekanan. Tekanannya dijaga seimbang supaya tanah di depan tidak runtuh. Lalu screw conveyor membuangnya ke belakang, seperti bor raksasa."),
 ("vo3","Lalu siapa yang mendorong mesin seberat ini? Thrust cylinder: silinder hidrolik yang menekan ring beton di belakangnya, mendorong seluruh mesin maju beberapa sentimeter tiap menit."),
 ("vo4","Begitu ada ruang, segment erector berputar memasang segmen beton satu per satu, sampai terbentuk ring terowongan yang utuh. Celahnya lalu diisi grout."),
 ("vo5","Di tanah berair, versi slurry memakai lumpur bertekanan yang dialirkan lewat pipa untuk menahan air tanah, sambil membawa hasil galian keluar."),
 ("vo6","Jadi TBM itu pabrik berjalan di bawah tanah: menggali, membuang tanah, mendorong, lalu membangun dindingnya sendiri. Simpan video ini!"),
]
async def main():
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voiceover"); os.makedirs(out,exist_ok=True)
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="-4%",pitch="-2Hz")
        await c.save(os.path.join(out,name+".mp3")); print(name,os.path.getsize(os.path.join(out,name+".mp3")))
asyncio.run(main())
