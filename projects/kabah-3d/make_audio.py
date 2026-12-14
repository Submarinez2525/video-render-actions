import numpy as np, wave, struct
SR=44100; DUR=30.0; N=int(SR*DUR); t=np.arange(N)/SR
out=np.zeros((N,2))
# soft pad chords (D minor -> Bb -> F -> C -> Dm), slow crossfades
chords=[(146.83,[293.66,349.23,440.0]),(116.54,[233.08,293.66,349.23]),
        (174.61,[349.23,440.0,523.25]),(130.81,[261.63,329.63,392.0]),
        (146.83,[293.66,349.23,440.0])]
for i,(root,notes) in enumerate(chords):
    start=i*6.0; seg=np.zeros(N)
    env=np.clip((t-start)/2.5,0,1)*np.clip((start+8.5-t)/2.5,0,1)
    env=np.clip(env,0,1)**1.5
    for f in [root]+notes:
        for harm,amp in [(1,.5),(2,.16),(3,.05)]:
            seg+=amp*np.sin(2*np.pi*f*harm*t+np.sin(2*np.pi*.07*t+f)*.6)
    seg*=env*.16
    out[:,0]+=seg; out[:,1]+=seg*np.roll(seg, int(SR*.012))*0+seg  # keep centered, slight width below
# sparse ney-like melody (hijaz-flavoured on D), sine + breath harmonic, echo
scale=[293.66,311.13,369.99,392.0,440.0,466.16,523.25,587.33]
melody=[(1.2,0,2.6),(4.2,2,2.2),(6.8,4,3.0),(10.4,3,2.0),(12.8,5,2.8),(16.0,4,2.4),
        (18.6,6,3.0),(22.0,4,2.2),(24.4,2,2.6),(27.0,0,2.8)]
mel=np.zeros(N)
for start,idx,dur in melody:
    f=scale[idx]; i0=int(start*SR); i1=min(N,int((start+dur)*SR)); tt=np.arange(i1-i0)/SR
    env=np.sin(np.pi*np.clip(tt/dur,0,1))**1.6
    vib=1+.004*np.sin(2*np.pi*5.2*tt)*np.clip(tt*2,0,1)
    tone=(np.sin(2*np.pi*f*vib*tt)+.28*np.sin(4*np.pi*f*vib*tt)+.07*np.sin(6*np.pi*f*tt))*env*.20
    mel[i0:i1]+=tone
for delay,gain in [(.38,.32),(.76,.18),(1.14,.09)]:
    d=int(delay*SR); mel[d:]+=mel[:-d]*gain if d<N else 0
out[:,0]+=mel; out[:,1]+=np.roll(mel,int(SR*.018))
# gentle wind / crowd hush: filtered noise very low
rng=np.random.default_rng(7); noise=rng.standard_normal(N)
k=np.exp(-np.arange(4000)/900); k/=k.sum()
hush=np.convolve(noise,k,mode='same')*2.2
hush_env=(.35+.65*np.clip((t-4)/6,0,1)*np.clip((30-t)/5,0,1))
out[:,0]+=hush*hush_env*.05; out[:,1]+=np.roll(hush,3000)*hush_env*.05
# master fade + soft limit
fade=np.clip(t/1.6,0,1)*np.clip((DUR-t)/2.2,0,1)
out*=fade[:,None]
out=np.tanh(out*1.15)*.82
pcm=(out*32767).astype('<i2')
with wave.open('ambient.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print('ambient.wav ok', out.shape, 'peak', float(np.abs(out).max()))
