import asyncio, edge_tts, os
segs=[
 ("vo0","Wah, lihat mesin raksasa ini! Dia menggali terowongan sambil membangun dindingnya sendiri, dan tidak pernah mundur. Kenalin: Tanel Boring Mesyin!"),
 ("vo5","Siapa yang mendorong mesin seberat ini? Thrast silinder! Dia menekan ring beton di belakangnya, dan... dorong! Mesinnya maju sedikit demi sedikit."),
 ("vo6","Segmen betonnya datang naik kendaraan khusus, malti servis vihikel. Dia melaju di reil sementara di dalam terowongan. Tut tut!"),
 ("vo11","Di tanah berair, versi sleri memakai lumpur bertekanan lewat pipa. Lumpur ini menahan air tanah, sambil membawa hasil galian keluar. Pintar, ya?"),
 ("vo13","Jadi Ti Bi Em itu pabrik berjalan: menggali, mengangkut, membangun, dipandu leiser, sampai tembus di ujung. Keren, kan? Simpan video ini, ya!"),
]
async def main():
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voiceover5fix"); os.makedirs(out,exist_ok=True)
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="+4%",pitch="+0Hz")
        await c.save(os.path.join(out,name+".mp3")); print(name)
asyncio.run(main())
