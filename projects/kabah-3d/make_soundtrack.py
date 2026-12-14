# New soundtrack (replaces previous Dm pad+ney): Am9-Fmaj7-Cmaj7-G6-Am9,
# soft piano arpeggio + warm string pad + gentle low pulse, 30s bed under VO.
import numpy as np, wave
SR=44100; DUR=30.0; N=int(SR*DUR); t=np.arange(N)/SR
out=np.zeros((N,2))
# chord roots/notes Hz: Am9, Fmaj7, Cmaj7, G6, Am9 (6s each)
chords=[(110.00,[220.00,261.63,329.63,493.88]),
        (87.31,[174.61,220.00,261.63,329.63]),
        (130.81,[261.63,329.63,392.00,493.88]),
        (98.00,[196.00,246.94,293.66,329.63]),
        (110.00,[220.00,261.63,329.63,493.88])]
rng=np.random.default_rng(11)
for i,(root,notes) in enumerate(chords):
    start=i*6.0
    env=np.clip((t-start)/2.2,0,1)*np.clip((start+8.2-t)/2.2,0,1)
    env=np.clip(env,0,1)**1.4
    # string pad: detuned saws through simple lowpass-ish harmonic rolloff
    pad=np.zeros(N)
    for f in [root]+notes:
        for det in (-0.15,0.0,0.15):
            ff=f*(1+det/600)
            for harm,amp in [(1,.34),(2,.13),(3,.05),(4,.02)]:
                pad+=amp*np.sin(2*np.pi*ff*harm*t+rng.uniform(0,6.28))
    pad*=env*.075
    out[:,0]+=pad; out[:,1]+=np.roll(pad,int(SR*.014))
    # piano arpeggio: notes up-down, exp decay, slight stereo spread
    arp=[notes[0]*2,notes[2]*2,notes[1]*2,notes[3],notes[2]*2,notes[1]*2]
    for j,f in enumerate(arp):
        s=start+0.4+j*0.92
        if s>DUR-0.5: continue
        i0=int(s*SR); i1=min(N,int((s+2.6)*SR)); tt=np.arange(i1-i0)/SR
        tone=(np.sin(2*np.pi*f*tt)+.45*np.sin(4*np.pi*f*tt)*np.exp(-tt*3)
              +.18*np.sin(6*np.pi*f*tt)*np.exp(-tt*6))*np.exp(-tt*1.55)*.16
        tone*=np.clip(tt/.012,0,1)
        pan=.5+(.22 if j%2 else -.22)
        out[i0:i1,0]+=tone*(1-pan); out[i0:i1,1]+=tone*pan
    # gentle low pulse at chord start
    i0=int(start*SR); i1=min(N,int((start+1.8)*SR)); tt=np.arange(i1-i0)/SR
    pulse=np.sin(2*np.pi*root/2*tt)*np.exp(-tt*2.4)*.20*np.clip(tt/.02,0,1)
    out[i0:i1,0]+=pulse; out[i0:i1,1]+=pulse
# soft high shimmer at dawn and nightfall
for s,f in [(1.0,1318.5),(25.5,987.77)]:
    i0=int(s*SR); i1=min(N,int((s+3.2)*SR)); tt=np.arange(i1-i0)/SR
    sh=np.sin(2*np.pi*f*tt)*np.sin(np.pi*np.clip(tt/3.2,0,1))**2*.045
    out[i0:i1,0]+=sh; out[i0:i1,1]+=sh
fade=np.clip(t/1.4,0,1)*np.clip((DUR-t)/2.4,0,1)
out*=fade[:,None]
out=np.tanh(out*1.1)*.8
pcm=(out*32767).astype('<i2')
with wave.open('/home/hatch/workspace/video-projects/kabah-3d/soundtrack.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print('soundtrack.wav ok peak', float(np.abs(out).max()))
