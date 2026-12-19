# Memorial de cálculo — frequências características do rolamento 6305

**Rolamento de trabalho:** 6305 (esferas de canal profundo)  
**Uso:** calcular frequências teóricas para confrontar com FFT da bancada.

## Dados geométricos típicos do 6305

Valores nominais de catálogo (confirmar no rolamento real medido):

| Parâmetro | Símbolo | Valor típico | Unidade |
|---|---|---|---|
| Diâmetro primitivo (pitch) | \( D_p \) | 38,5 | mm |
| Diâmetro da esfera | \( d \) | 10,319 | mm |
| Número de esferas | \( n \) | 8 | — |
| Ângulo de contato | \( \alpha \) | 0 | ° (radial) |

**Nota:** medir o rolamento real (ou usar datasheet do fabricante exato) e substituir estes valores. A geometria varia ligeiramente entre fabricantes.

---

## Fórmulas (rotação do eixo em Hz: \( f_r \))

Com \( \alpha = 0 \) (cos α = 1):

**BPFO — Ball Pass Frequency Outer (pista externa)**  
\[
f_{BPFO} = \frac{n}{2} \cdot f_r \left(1 - \frac{d}{D_p}\right)
\]

**BPFI — Ball Pass Frequency Inner (pista interna)**  
\[
f_{BPFI} = \frac{n}{2} \cdot f_r \left(1 + \frac{d}{D_p}\right)
\]

**BSF — Ball Spin Frequency (rotação da esfera)**  
\[
f_{BSF} = \frac{D_p}{2d} \cdot f_r \left(1 - \left(\frac{d}{D_p}\right)^2\right)
\]

**FTF — Fundamental Train Frequency (gaiola)**  
\[
f_{FTF} = \frac{1}{2} \cdot f_r \left(1 - \frac{d}{D_p}\right)
\]

**1× e 2× rotação** (desbalanceamento / desalinhamento):  
\[
f_{1X} = f_r \qquad f_{2X} = 2 f_r
\]

---

## Constantes adimensionais (para o 6305 típico)

Com \( d/D_p \approx 10{,}319 / 38{,}5 \approx 0{,}268 \):

| Frequência | Multiplicador × \( f_r \) |
|---|---|
| BPFO | \( \dfrac{n}{2}(1 - d/D_p) \approx 2{,}928 \) |
| BPFI | \( \dfrac{n}{2}(1 + d/D_p) \approx 5{,}072 \) |
| BSF | \( \dfrac{D_p}{2d}(1 - (d/D_p)^2) \approx 1{,}784 \) |
| FTF | \( \dfrac{1}{2}(1 - d/D_p) \approx 0{,}366 \) |

**Recalcular** após medir \( D_p \), \( d \) e \( n \) do rolamento físico.

---

## Tabela de ensaio (exemplo)

Preencher com \( f_r = \mathrm{rpm}/60 \).

| rpm | \( f_r \) (Hz) | 1× | 2× | BPFO | BPFI | BSF | FTF |
|---|---|---|---|---|---|---|---|
| 600 | 10,0 | 10,0 | 20,0 | 29,3 | 50,7 | 17,8 | 3,7 |
| 900 | 15,0 | 15,0 | 30,0 | 43,9 | 76,1 | 26,8 | 5,5 |
| 1200 | 20,0 | 20,0 | 40,0 | 58,6 | 101,4 | 35,7 | 7,3 |
| 1500 | 25,0 | 25,0 | 50,0 | 73,2 | 126,8 | 44,6 | 9,2 |
| 1800 | 30,0 | 30,0 | 60,0 | 87,8 | 152,2 | 53,5 | 11,0 |

*(Valores arredondados com os multiplicadores acima — substituir pelos calculados com geometria real.)*

---

## Como usar no ensaio

1. Medir rpm real (tacômetro ou sensor de rotação).
2. Calcular \( f_r \) e as frequências da tabela.
3. Na FFT, marcar bandas em torno de BPFO, BPFI, 1×, 2× (tolerância tipicamente ±1–2% ou ± resolução de bin).
4. Crescimento de energia em BPFO com defeito de pista externa na zona de carga é o marcador clássico.
5. 1× dominante → desbalanceamento; 2× → desalinhamento (regra prática, não absoluta).

---

## Resolução espectral necessária

Para distinguir BPFO de harmônicos próximos:

\[
\Delta f = \frac{f_s}{N_{FFT}}
\]

Exemplo: \( f_s = 1000\,\mathrm{Hz} \), \( N = 1024 \) → \( \Delta f \approx 0{,}98\,\mathrm{Hz} \) (adequado para as faixas da tabela).

**Recomendação mínima para o núcleo:**  
- Amostragem ≥ 1 kHz no acelerômetro dedicado.  
- FFT 512 ou 1024 pontos.  
- Janela de Hamming/Hann.  
- Média de 3–5 espectros por condição.

---

## Planilha de cálculo (campos)

```
Dp_mm, d_mm, n_bolas, alpha_deg,
rpm, fr_Hz,
BPFO_Hz, BPFI_Hz, BSF_Hz, FTF_Hz,
1X_Hz, 2X_Hz,
fonte_geometria, data_calculo
```

Manter uma linha por rpm de ensaio e arquivar junto ao dataset.
