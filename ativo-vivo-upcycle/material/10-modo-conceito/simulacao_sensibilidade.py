"""S2 - Sensibilidade da simulação sintética de detecção. DADOS 100% SINTÉTICOS.
Premissas do modelo (ressonância, amortecimento, ruído branco, escala de A) são hipóteses sem fonte.
Fatores do rolamento: geometria-6305.json (NTN-SNR 6305ZZ padrão; NSK com Dp estimado).
Uso: python3 simulacao_sensibilidade.py {1|2|3}   (saída: resultados_sens_N.json)"""
import numpy as np, json, sys
from scipy import signal
rng=np.random.default_rng(20261221)
FS0=20000; T=3.0; NTR=100
SNR=dict(BPFO=2.574,BPFI=4.426,BALL=2*1.758)   # BALL = passagem de defeito de esfera (2 x giro)
NSK=dict(BPFO=3.051,BPFI=4.949,BALL=2*1.989)   # n=8, Dw 10,319, Dp 43,5 (estimado)
def sinal(fr,fdef,fres,tau,A,defeito):
    n=int(FS0*T); t=np.arange(n)/FS0
    x=rng.normal(0,1,n)+0.5*np.sin(2*np.pi*fr*t+rng.uniform(0,6.28))+0.2*np.sin(2*np.pi*2*fr*t+rng.uniform(0,6.28))
    if defeito:
        per=1/fdef; h_t=np.arange(int(0.01*FS0))/FS0
        h=np.exp(-h_t/tau)*np.sin(2*np.pi*fres*h_t); imp=np.zeros(n); tt=rng.uniform(0,per)
        while tt<T-0.01:
            imp[int(tt*FS0)]+=A*(1+0.1*rng.normal()); tt+=per*(1+0.01*rng.normal())
        x+=signal.fftconvolve(imp,h)[:n]
    return x
def amostrar(x,fs):
    b=signal.firwin(201,0.4*fs,fs=FS0); return signal.decimate(signal.lfilter(b,1,x),FS0//fs,ftype='fir',zero_phase=False)
def metrica(y,fs,metodo,fres,fdef):
    if metodo=='envelope':
        lo,hi=0.6*fres,min(1.4*fres,0.45*fs)
        if lo>=hi-100: return None
        y=np.abs(signal.hilbert(signal.sosfiltfilt(signal.butter(4,[lo,hi],btype='band',fs=fs,output='sos'),y))); y=y-y.mean()
    S=np.abs(np.fft.rfft(y*np.hanning(len(y)))); f=np.fft.rfftfreq(len(y),1/fs)
    b=(f>=fdef*0.98)&(f<=fdef*1.02); ref=(f>5)&(f<min(0.9*fs/2,400))
    return S[b].max()/np.median(S[ref])
def wilson(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return round(max(0,c-h),2),round(min(1,c+h),2)
def celula(fr,fdef,fres,tau,cfg,As):
    fs,metodo=cfg
    base=[]
    for _ in range(NTR):
        m=metrica(amostrar(sinal(fr,fdef,fres,tau,0,False),fs),fs,metodo,fres,fdef)
        if m is None: return None
        base.append(m)
    lim=np.percentile(base,95); out={}
    for A in As:
        k=sum(metrica(amostrar(sinal(fr,fdef,fres,tau,A,True),fs),fs,metodo,fres,fdef)>lim for _ in range(NTR))
        out[A]=dict(det=k/NTR,ic=wilson(k,NTR))
    return out
CFG=dict(b1=(1000,'bruto'),b5=(5000,'bruto'),e5=(5000,'envelope'),e10=(10000,'envelope'))
exp=sys.argv[1]; res=[]
if exp=='1':   # tipo de defeito x rotação (ressonância 3 kHz, tau 1 ms)
    for rpm in (600,1200,1800):
        fr=rpm/60
        for d in ('BPFO','BPFI','BALL'):
            for c in ('b1','e10'):
                o=celula(fr,SNR[d]*fr,3000,0.001,CFG[c],(2,5))
                res.append(dict(exp=1,rpm=rpm,defeito=d,cfg=c,fres=3000,tau_ms=1,res=o))
elif exp=='2': # ressonância x amortecimento (BPFO, 1200 rpm)
    fr=20.0
    for fres in (1000,2000,3000,4500,6000):
        for tau in (0.0005,0.001,0.002):
            for c in ('b1','b5','e5','e10'):
                o=celula(fr,SNR['BPFO']*fr,fres,tau,CFG[c],(2,5))
                res.append(dict(exp=2,rpm=1200,defeito='BPFO',cfg=c,fres=fres,tau_ms=tau*1000,res=o))
elif exp=='3': # variante do rolamento (BPFO, BPFI) 1200 rpm, ressonância 3 kHz
    fr=20.0
    for nome,F in (('SNR 6305ZZ',SNR),('NSK 6305 (Dp estimado)',NSK)):
        for d in ('BPFO','BPFI'):
            for c in ('b1','e10'):
                o=celula(fr,F[d]*fr,3000,0.001,CFG[c],(2,5))
                res.append(dict(exp=3,variante=nome,rpm=1200,defeito=d,cfg=c,fres=3000,tau_ms=1,res=o))
json.dump(res,open(f'resultados_sens_{exp}.json','w'),indent=1,default=float)
print('ok',exp,len(res))
