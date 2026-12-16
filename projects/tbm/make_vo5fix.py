import asyncio, edge_tts, os
segs=[("vo11","Di tanah berair, versi sleri memakai lumpur bertekanan. Lumpur ini menahan air, sambil membawa galian keluar. Pintar, ya?")]
async def main():
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voiceover5fix"); os.makedirs(out,exist_ok=True)
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="+4%",pitch="+0Hz")
        await c.save(os.path.join(out,name+".mp3")); print(name)
asyncio.run(main())
