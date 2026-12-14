import asyncio, edge_tts, os, sys
# Voice #7 reflektif mid-low: id-ID-ArdiNeural rate=-4% pitch=-2Hz
segs=[
 ("vo0","Beratnya tiga ratus ton. Isinya ratusan penumpang. Tapi kenapa pesawat nggak jatuh? Ternyata jawabannya bukan mesinnya... melainkan bagian ini."),
 ("vo1","Rahasianya ada di bentuk sayap. Udara yang lewat di atas sayap bergerak lebih cepat, jadi tekanannya lebih rendah daripada di bawah sayap."),
 ("vo2","Selisih tekanan inilah yang menghasilkan gaya angkat. Mesin jet memberi gaya dorong, sementara berat dan hambatan udara melawannya."),
 ("vo3","Jadi pesawat tidak melayang begitu saja: udaralah yang mendorongnya ke atas. Simpan video ini buat jawab pertanyaan anakmu!"),
]
async def main():
    out=sys.argv[1] if len(sys.argv)>1 else ("voiceover" if os.path.isdir("voiceover") else ".")
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="-4%",pitch="-2Hz",proxy=os.environ.get("https_proxy") or None)
        await c.save(os.path.join(out,name+".mp3")); print(name,os.path.getsize(os.path.join(out,name+".mp3")))
asyncio.run(main())
