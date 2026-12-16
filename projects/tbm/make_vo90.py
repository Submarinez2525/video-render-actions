import asyncio, edge_tts, os
segs=[("vo8","Ti Bi Em itu pabrik berjalan: menggali, membangun, sampai tembus. Keren, kan? Simpan video ini, ya!")]
async def main():
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voiceover90"); os.makedirs(out,exist_ok=True)
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="+4%",pitch="+0Hz")
        await c.save(os.path.join(out,name+".mp3")); print(name)
asyncio.run(main())
