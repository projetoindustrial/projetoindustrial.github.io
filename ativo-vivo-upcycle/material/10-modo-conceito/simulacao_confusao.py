"""S3 - Matriz de confusão sintética: saudável (H), pista externa (PE), pista interna (PI) e desalinhamento (DES).
DADOS 100% SINTÉTICOS. Premissas do modelo (ressonância 3 kHz, amortecimento 1 ms, ruído branco, escala de A e de S) são hipóteses sem fonte.
Fatores: NTN-SNR 6305ZZ (geometria-6305.json). Classificador: análise discriminante linear (LDA) com priors iguais,
treinado e testado em simulações independentes da mesma condição. Saída: resultados_confusao.json"""
import numpy as np, json
from scipy import signal
rng=np.random.default_rng(20261222)
FS0=20000; T=3.0; NTR=100; FRES=3000; TAU=0.001
BPFOx,BPFIx=2.574,4.426; CL=['H','PE','PI','DES']
def gerar(fr,classe,sev):
    n=int(FS0*T); t=np.arange(n)/FS0; ph=lambda:rng.uniform(0,6.28)
    a1=0.5*(1+0.2*rng.normal())
    x=rng.normal(0,1,n)+a1*np.sin(2*np.pi*fr*t+ph())+0.2*np.sin(2*np.pi*2*fr*t+ph())
    if classe=='DES':
        x+=sev['S']*np.sin(2*np.pi*2*fr*t+ph())+0.5*sev['S']*np.sin(2*np.pi*3*fr*t+ph())
    if classe in('PE','PI'):
        fd=(BPFOx if classe=='PE' else BPFIx)*fr; per=1/fd
        h_t=np.arange(int(0.01*FS0))/FS0; h=np.exp(-h_t/TAU)*np.sin(2*np.pi*FRES*h_t)
        imp=np.zeros(n); tt=rng.uniform(0,per)
        while tt<T-0.01:
            imp[int(tt*FS0)]+=sev['A']*(1+0.1*rng.normal()); tt+=per*(1+0.01*rng.normal())
        x+=signal.fftconvolve(imp,h)[:n]
    return x
def amostrar(x,fs):
    b=signal.firwin(201,0.4*fs,fs=FS0); return signal.decimate(signal.lfilter(b,1,x),FS0//fs,ftype='fir',zero_phase=False)
def razoes(y,fs,fr):
    S=np.abs(np.fft.rfft(y*np.hanning(len(y)))); f=np.fft.rfftfreq(len(y),1/fs); ref=np.median(S[(f>5)&(f<min(0.9*fs/2,400))])
    def pk(fc): return S[(f>=fc*0.98)&(f<=fc*1.02)].max()/ref
    return [pk(fr),pk(2*fr),pk(3*fr),pk(BPFOx*fr),pk(BPFIx*fr)]
def env(y,fs,fr):
    sos=signal.butter(4,[0.6*FRES,min(1.4*FRES,0.45*fs)],btype='band',fs=fs,output='sos')
    e=np.abs(signal.hilbert(signal.sosfiltfilt(sos,y))); e-=e.mean()
    S=np.abs(np.fft.rfft(e*np.hanning(len(e)))); f=np.fft.rfftfreq(len(e),1/fs); ref=np.median(S[(f>5)&(f<400)])
    pk=lambda fc:S[(f>=fc*0.98)&(f<=fc*1.02)].max()/ref
    return [pk(BPFOx*fr),pk(BPFIx*fr)]
def feats(x,fr):
    y1=amostrar(x,1000); y10=amostrar(x,10000)
    f1=razoes(y1,1000,fr); f10=razoes(y10,10000,fr)+env(y10,10000,fr)
    return np.log(f1),np.log(f10)
def lda(Xtr,ytr,Xte):
    mu=Xtr.mean(0); sd=Xtr.std(0)+1e-9; A=(Xtr-mu)/sd; B=(Xte-mu)/sd
    m=np.array([A[ytr==c].mean(0) for c in range(4)])
    S=sum(np.cov(A[ytr==c].T) for c in range(4))/4+1e-3*np.eye(A.shape[1]); Si=np.linalg.inv(S)
    g=B@Si@m.T-0.5*np.einsum('ij,jk,ik->i',m,Si,m)
    return g.argmax(1)
def wilson(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return [round(max(0,c-h),3),round(min(1,c+h),3)]
SEV={'fraca':dict(A=2,S=0.5),'forte':dict(A=5,S=1.5)}
out=[]
for rpm in (600,1200,1800):
    fr=rpm/60
    for sn,sev in SEV.items():
        X={'b1':[], 'e10':[]}; y=[]
        for ci,c in enumerate(CL):
            for _ in range(2*NTR):
                f1,f10=feats(gerar(fr,c,sev),fr); X['b1'].append(f1); X['e10'].append(f10); y.append(ci)
        y=np.array(y)
        idx=np.arange(len(y)); tr=np.array([i for i in idx if (i%(2*NTR))<NTR]); te=np.array([i for i in idx if (i%(2*NTR))>=NTR])
        for cfg in ('b1','e10'):
            Xa=np.array(X[cfg]); p=lda(Xa[tr],y[tr],Xa[te]); yt=y[te]
            M=np.zeros((4,4),int)
            for a,b in zip(yt,p): M[a,b]+=1
            acc=int((p==yt).sum()); n=len(yt)
            fa=int(M[0,1:].sum()); 
            out.append(dict(rpm=rpm,severidade=sn,cfg=cfg,acc=acc/n,acc_ic=wilson(acc,n),falso_alarme=fa/NTR,fa_ic=wilson(fa,NTR),recall={CL[i]:M[i,i]/NTR for i in range(4)},matriz=M.tolist()))
json.dump(out,open('resultados_confusao.json','w'),indent=1,default=float); print('ok',len(out))
