"""Reproduces the toy-slot numbers quoted in the article.
Toy paytables (probabilities per 1,000 spins). Both have a theoretical RTP of exactly 96%."""
import random
from fractions import Fraction as F
STEADY=[(0,620),(1,200),(2,100),(5,60),(10,16),(25,4)]
SWINGY=[(0,884),(2,90),(5,20),(20,4),(100,1),(500,1)]
def rtp(t): return sum(F(p,1000)*m for m,p in t)
def sim(t,spins,sessions,seed):
    r=random.Random(seed); m=[x for x,_ in t]; w=[p for _,p in t]
    fin=sorted(sum(r.choices(m,w,k=spins))-spins for _ in range(sessions))
    return dict(ahead_pct=round(100*sum(f>0 for f in fin)/sessions,1),median=fin[sessions//2],
                p5=fin[int(sessions*.05)],p95=fin[int(sessions*.95)],measured_rtp=round(100*(sum(fin)/sessions+spins)/spins,2))
if __name__=='__main__':
    print('Steady RTP',float(rtp(STEADY)),'Swingy RTP',float(rtp(SWINGY)))
    print('hit rates',1-0.62,1-0.884)
    print('200 spins x 20,000 sessions')
    print('Steady',sim(STEADY,200,20000,1)); print('Swingy',sim(SWINGY,200,20000,2))
    for v in (0.9638,0.9455,0.9233,0.8842): print(v, round(1000*(1-v),2))
