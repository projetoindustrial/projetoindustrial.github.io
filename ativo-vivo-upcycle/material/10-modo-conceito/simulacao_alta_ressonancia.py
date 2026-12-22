"""S7 - Ressonâncias altas (3 a 33 kHz) x cadeia de sensor. DADOS 100% SINTÉTICOS.
Premissas sem fonte: ruído branco, sensor como filtro Butterworth, amortecimento 1 ms, escala de A.
BPFO = 2,574 x fr (NTN-SNR 6305ZZ), 1.200 rpm. Saída: resultados_alta_ressonancia.json"""
import numpy as np, json
from scipy import signal
rng=np.random.default_rng(20261222)
FS0=200000; T=2.0; NTR=100; FR=20.0; FD=2.574*FR; TAU=0.001
N=int(FS0*T); t=np.arange(N)/FS0; h_t=np.arange(int(0.008*FS0))/FS0
# cadeias: (filtro do sensor, fs de saída)
CH=dict(baixa=(signal.butter(4,260,fs=FS0,output='sos'),1000),
        iis=(signal.butter(2,6300,fs=FS0,output='sos'),25000),
        larga=(signal.butter(8,45000,fs=FS0,output='sos'),100000))
def gerar(fres,A):
    x=rng.normal(0,1,N)+0.5*np.sin(2*np.pi*FR*t+rng.uniform(0,6.28))+0.2*np.sin(2*np.pi*2*FR*t+rng.uniform(0,6.28))
    if A:
        imp=np.zeros(N); tt=rng.uniform(0,1/FD)
        while tt<T-0.009:
            imp[int(tt*FS0)]+=A*(1+0.1*rng.normal()); tt+=(1+0.01*rng.normal())/FD
        x+=signal.fftconvolve(imp,np.exp(-h_t/TAU)*np.sin(2*np.pi*fres*h_t))[:N]
    return x
def cadeia(x,nome):
    sos,fs=CH[nome]; y=signal.sosfilt(sos,x); d=FS0//fs
    y=signal.resample_poly(y,1,d)
    return y+rng.normal(0,0.05,len(y)),fs          # ruído eletrônico do sensor (premissa)
def banda(nome,fres,fs):
    teto={'iis':6300,'larga':45000}[nome]
    lo,hi=0.6*fres,min(1.4*fres,teto)
    if fres>teto: lo,hi=teto*0.5,teto      # ressonância fora do sensor: usa a banda alta disponível
    return lo,min(hi,0.45*fs),fres>teto
def metrica(y,fs,nome,fres):
    if nome!='baixa':
        lo,hi,_=banda(nome,fres,fs)
        y=np.abs(signal.hilbert(signal.sosfiltfilt(signal.butter(4,[lo,hi],btype='band',fs=fs,output='sos'),y))); y=y-y.mean()
    S=np.abs(np.fft.rfft(y*np.hanning(len(y)))); f=np.fft.rfftfreq(len(y),1/fs)
    return S[(f>=FD*0.98)&(f<=FD*1.02)].max()/np.median(S[(f>5)&(f<400)])
def wilson(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; hh=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [round(max(0,c-hh),2),round(min(1,c+hh),2)]
res=[]
for fres in (3000,9000,15000,33000):
    base={k:[] for k in CH}
    for _ in range(NTR):
        x=gerar(fres,0)
        for k in CH:
            y,fs=cadeia(x,k); base[k].append(metrica(y,fs,k,fres))
    lim={k:np.percentile(v,95) for k,v in base.items()}
    for A in (1,2,5):
        cont={k:0 for k in CH}
        for _ in range(NTR):
            x=gerar(fres,A)
            for k in CH:
                y,fs=cadeia(x,k); cont[k]+=metrica(y,fs,k,fres)>lim[k]
        for k in CH:
            res.append(dict(fres=fres,A=A,cadeia=k,det=int(cont[k])/NTR,ic=wilson(int(cont[k]),NTR)))
    print(fres,'ok',flush=True)
json.dump(res,open('resultados_alta_ressonancia.json','w'),indent=1,default=float)
for fres in (3000,9000,15000,33000):
    for A in (1,2,5):
        print(fres,A,{r['cadeia']:r['det'] for r in res if r['fres']==fres and r['A']==A})
