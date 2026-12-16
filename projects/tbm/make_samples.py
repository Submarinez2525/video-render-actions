import asyncio, edge_tts, os
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"samples"); os.makedirs(out,exist_ok=True)
# Gaya mirip video referensi: laki-laki muda, santai, hangat, ngobrol.
# Bukan clone suara orangnya.
kalimat="Nah, ini nih mesin raksasanya! Dia menggali terowongan sambil membangun dindingnya sendiri. Dan yang keren, dia tidak pernah mundur. Kenalin: Tanel Boring Mesyin! Di paling depan ada katerhed, piringan baja raksasa yang berputar-putar!"
samples=[
 ("s5","id-ID-ArdiNeural","+3%","+6Hz","Sampel lima. Laki-laki muda santai, gaya ngobrol hangat."),
 ("s6","id-ID-ArdiNeural","+6%","+10Hz","Sampel enam. Laki-laki muda santai, lebih ceria buat anak-anak."),
]
async def main():
    for name,voice,rate,pitch,label in samples:
        await edge_tts.Communicate(label,voice,rate=rate,pitch=pitch).save(os.path.join(out,name+"-label.mp3"))
        await edge_tts.Communicate(kalimat,voice,rate=rate,pitch=pitch).save(os.path.join(out,name+".mp3"))
        print(name,voice,rate,pitch)
asyncio.run(main())
