import asyncio, edge_tts, os
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"samples"); os.makedirs(out,exist_ok=True)
kalimat="Wah, lihat mesin raksasa ini! Dia menggali terowongan sambil membangun dindingnya sendiri. Dan dia tidak pernah mundur. Kenalin: Tanel Boring Mesyin! Di paling depan ada katerhed, piringan baja raksasa yang berputar-putar!"
samples=[
 ("s1","id-ID-ArdiNeural","+7%","+12Hz","Sampel satu. Suara laki-laki ceria."),
 ("s2","id-ID-GadisNeural","+5%","+8Hz","Sampel dua. Suara perempuan ceria."),
 ("s3","id-ID-ArdiNeural","+10%","+25Hz","Sampel tiga. Suara laki-laki super fun."),
 ("s4","id-ID-GadisNeural","+8%","+18Hz","Sampel empat. Suara perempuan super fun."),
]
async def main():
    for name,voice,rate,pitch,label in samples:
        await edge_tts.Communicate(label,voice,rate=rate,pitch=pitch).save(os.path.join(out,name+"-label.mp3"))
        await edge_tts.Communicate(kalimat,voice,rate=rate,pitch=pitch).save(os.path.join(out,name+".mp3"))
        print(name,voice,rate,pitch)
asyncio.run(main())
