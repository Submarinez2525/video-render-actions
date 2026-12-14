import asyncio, edge_tts, os, sys
# Voice #7 reflektif mid-low: id-ID-ArdiNeural rate=-4% pitch=-2Hz
segs=[
 ("vo0","Sumatra dan Jawa sekarang dipisah oleh laut. Tapi dulu, mereka menyatu jadi satu daratan. Kok bisa?"),
 ("vo1","Sekitar dua puluh ribu tahun lalu, zaman es mencapai puncaknya. Air laut membeku jadi es raksasa di kutub, dan permukaan laut turun sampai seratus dua puluh meter."),
 ("vo2","Dasar laut yang dangkal pun muncul ke permukaan, membentuk daratan luas bernama Sundaland. Sumatra, Jawa, Kalimantan, dan Semenanjung Malaya, semuanya menyatu."),
 ("vo3","Makanya hewan dan tumbuhan di pulau-pulau itu banyak yang mirip. Dulu, mereka bisa menyeberang dengan berjalan kaki, tanpa berenang."),
 ("vo4","Lalu iklim menghangat, es mencair, dan laut naik lagi. Daratan rendah perlahan tenggelam, sampai pulau-pulau itu terpisah seperti sekarang."),
 ("vo5","Jadi jawabannya: iya, dulu Sumatra dan Jawa satu daratan. Selat Sunda hari ini adalah lembah yang ditelan laut. Baru tahu, atau sudah lama tahu?"),
]
async def main():
    out="voiceover"
    for name,text in segs:
        c=edge_tts.Communicate(text,"id-ID-ArdiNeural",rate="-4%",pitch="-2Hz",proxy=os.environ.get("https_proxy") or None)
        await c.save(os.path.join(out,name+".mp3")); print(name,os.path.getsize(os.path.join(out,name+".mp3")))
asyncio.run(main())
