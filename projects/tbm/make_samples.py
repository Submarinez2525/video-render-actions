import asyncio, edge_tts, os
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"samples"); os.makedirs(out,exist_ok=True)
# Revisi nomor 6: pitch diturunkan biar treble/noise AI berkurang, tetap ceria.
kalimat="Nah, ini nih mesin raksasanya! Dia menggali terowongan sambil membangun dindingnya sendiri. Dan yang keren, dia tidak pernah mundur. Kenalin: Tanel Boring Mesyin! Di paling depan ada katerhed, piringan baja raksasa yang berputar-putar!"
samples=[
 ("s7","id-ID-ArdiNeural","+5%","+4Hz","Sampel tujuh. Pitch lebih rendah, lebih hangat."),
 ("s8","id-ID-ArdiNeural","+4%","+0Hz","Sampel delapan. Pitch alami, ceria dari intonasi."),
 ("s9","id-ID-ArdiNeural","+7%","+5Hz","Sampel sembilan. Lebih cepat dan semangat, pitch sedang."),
]
async def main():
    for name,voice,rate,pitch,label in samples:
        await edge_tts.Communicate(label,voice,rate=rate,pitch=pitch).save(os.path.join(out,name+"-label.mp3"))
        await edge_tts.Communicate(kalimat,voice,rate=rate,pitch=pitch).save(os.path.join(out,name+".mp3"))
        print(name,voice,rate,pitch)
asyncio.run(main())
