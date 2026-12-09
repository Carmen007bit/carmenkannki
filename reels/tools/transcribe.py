import sys, json, wave, numpy as np
def load(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768; return a
from faster_whisper import WhisperModel
m=WhisperModel('small', device='cpu', compute_type='int8')
for p in sys.argv[1:]:
    segs,_=m.transcribe(load(p), language='de', word_timestamps=True, vad_filter=False)
    words=[(round(w.start,2),round(w.end,2),w.word) for s in segs for w in s.words]
    print('==',p.split('/')[-1]); print(' '.join(f"[{a}-{b}]{t}" for a,b,t in words))
