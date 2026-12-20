"""Simulação sintética: detecção de defeito de pista externa (BPFO) por espectro bruto x envelope.
DADOS 100% SINTÉTICOS. Premissas do modelo (ressonância, amortecimento, ruído) são hipóteses, não medições.
Geometria: fatores NTN-SNR 6305ZZ publicados (BPFO = 2,574 x fr). Ver geometria-6305.json."""
import numpy as np, json
from scipy import signal
rng=np.random.default_rng(20261220)
FR=20.0                      # 1200 rpm
BPFO=2.574*FR                # 51,48 Hz
FS0=40000; T=5.0; NTR=120    # taxa interna, duração (s), ensaios por condição
TAU=0.001                    # amortecimento da ressonância (s) - premissa
def sinal(fres,A,defeito):
    n=int(FS0*T); t=np.arange(n)/FS0
    x=rng.normal(0,1,n)
    x+=0.5*np.sin(2*np.pi*FR*t+rng.uniform(0,6.28))+0.2*np.sin(2*np.pi*2*FR*t+rng.uniform(0,6.28))
    if defeito:
        per=1/BPFO; k=0; tt=rng.uniform(0,per)
        h_t=np.arange(int(0.01*FS0))/FS0
        h=np.exp(-h_t/TAU)*np.sin(2*np.pi*fres*h_t)
        imp=np.zeros(n)
        while tt<T-0.01:
            imp[int(tt*FS0)]+=A*(1+0.1*rng.normal())
            tt+=per*(1+0.01*rng.normal())          # escorregamento ~1%
        x+=signal.fftconvolve(imp,h)[:n]
    return x
def amostrar(x,fs):
    dec=FS0//fs
    b=signal.firwin(201,0.4*fs,fs=FS0)               # anti-alias idealizado
    return signal.decimate(signal.lfilter(b,1,x),dec,ftype='fir',zero_phase=False)
def metrica(y,fs,metodo,fres):
    if metodo=='envelope':
        lo,hi=0.6*fres,min(1.4*fres,0.45*fs)
        if lo>=hi-100: return None
        sos=signal.butter(4,[lo,hi],btype='band',fs=fs,output='sos')
        y=np.abs(signal.hilbert(signal.sosfiltfilt(sos,y))); y=y-y.mean()
    w=np.hanning(len(y)); S=np.abs(np.fft.rfft(y*w)); f=np.fft.rfftfreq(len(y),1/fs)
    banda=(f>=BPFO*0.98)&(f<=BPFO*1.02); ref=(f>5)&(f<min(0.9*fs/2,400))
    return S[banda].max()/np.median(S[ref])
res=[]
for fres in (1500,3000):
  for fs,metodo in [(1000,'bruto'),(2000,'bruto'),(5000,'bruto'),(5000,'envelope'),(10000,'envelope')]:
    base=[]
    ok=True
    for _ in range(NTR):
        m=metrica(amostrar(sinal(fres,0,False),fs),fs,metodo,fres)
        if m is None: ok=False;break
        base.append(m)
    if not ok:
        res.append(dict(f_res=fres,fs=fs,metodo=metodo,observavel=False)); continue
    lim=float(np.percentile(base,95))                # 5% de falso alarme por construção
    for A in (2,5,10,20):
        det=np.mean([metrica(amostrar(sinal(fres,A,True),fs),fs,metodo,fres)>lim for _ in range(NTR)])
        res.append(dict(f_res=fres,fs=fs,metodo=metodo,observavel=True,A=A,deteccao=round(float(det),2),limiar=round(lim,2)))
json.dump(res,open('resultados.json','w'),indent=1)
# tabela
print('f_res fs metodo  | detecção (falso alarme 5%) para A=2,5,10,20')
for fres in (1500,3000):
  for fs,metodo in [(1000,'bruto'),(2000,'bruto'),(5000,'bruto'),(5000,'envelope'),(10000,'envelope')]:
    r=[x for x in res if x['f_res']==fres and x['fs']==fs and x['metodo']==metodo]
    if not r[0]['observavel']: print(fres,fs,metodo,'| banda de ressonância acima do Nyquist: não observável'); continue
    print(fres,fs,metodo,'|',[x['deteccao'] for x in r])
