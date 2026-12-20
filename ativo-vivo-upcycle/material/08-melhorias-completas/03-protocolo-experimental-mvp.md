# Protocolo experimental — MVP 0.1 → 0.2 → v1.0

> **Modo conceito (2026-12-20):** o projeto é somente conceito; não há hardware nem ensaio previsto. Este documento descreve como seria feito, não é tarefa em andamento. Ver `10-modo-conceito/00-premissas-modo-conceito.md`.

**Pergunta principal:**  
Qual canal de baixo custo detecta e classifica corretamente uma condição anormal de rolamento mais cedo, com menos falso alarme, quando confrontado com uma verdade independente conhecida?

**Verdade independente:** cartucho conhecido, condição preparada e registrada, rotação medida, carga calibrada e frequências características calculadas para o 6305 real.

---

## Definição de MVPs

| MVP | Objetivo | Critério de sucesso |
|---|---|---|
| **0.1** | Bancada segura + linha de base | Checklist go/no-go OK; ≥ 5 ensaios saudáveis estáveis; dados brutos salvos |
| **0.2** | Experimento defensável | Cartuchos conhecidos; repetição; diagnóstico cego; matriz de confusão preliminar |
| **v1.0** | Apresentação/defesa | Resultados comparativos entre canais; playbook validado; riscos controlados |

---

## 1. Preparação comum (antes de qualquer ensaio)

1. Executar checklist go/no-go (`02-checklist-nr12-go-no-go.md`).
2. Registrar: data, operador, firmware, cartucho ID, condição nominal, rpm alvo, carga alvo.
3. Verificar montagem do sensor (orientação, aperto, alívio de cabo).
4. Aguardar estabilização térmica mínima (definir tempo, ex.: 2–5 min em rpm constante).
5. Sincronizar relógios (ESP32, celular, gravador) ou marcar evento de início comum.

---

## 2. MVP 0.1 — Linha de base saudável

### Objetivo
Estabelecer assinatura de referência do sistema com cartucho saudável.

### Procedimento
1. Cartucho saudável, lubrificação conhecida, alinhamento verificado.
2. Rodar em 2–3 níveis de rpm (ex.: baixo, médio, alto do range seguro).
3. Em cada rpm: 3 repetições de 30–60 s de aquisição estável.
4. Registrar: vibração (acel.), temperatura, corrente/consumo, áudio (se usado).
5. Extrair: RMS, pico, espectro (FFT), picos em 1× e 2× rotação, temperatura média.

### Critérios de aceitação
- Variação entre repetições dentro de limite pré-definido (ex.: RMS ±15%).
- Sem alarmes espúrios.
- Dados exportáveis e rastreáveis.

### Entregáveis
- Dataset “saudável_rpmX_repY”.
- Valores de linha de base documentados.
- Foto da montagem e do cartucho.

---

## 3. MVP 0.2 — Condições conhecidas + diagnóstico cego

### Condições a preparar (verdade independente)

| Código | Condição | Como preparar | Evidência de verdade |
|---|---|---|---|
| H | Saudável | Cartucho novo ou inspecionado | Medição dimensional + foto |
| OR | Pista externa (defeito) | Cartucho com defeito conhecido ou induzido documentado | Localização do defeito + foto + cálculo BPFO |
| IR | Pista interna | Idem | Idem + BPFI |
| UN | Desbalanceamento | Massa calibrada em posição conhecida | Massa (g) + raio + ângulo |
| MI | Desalinhamento | Deslocamento angular/paralelo medido | Valor em mm ou ° |
| LU | Lubrificação inadequada | Graxa insuficiente ou excessiva quantificada | Massa de graxa (g) |

**Importante:** preparar e registrar a verdade **antes** do ensaio. Não “descobrir” a condição depois.

### Procedimento de ensaio
1. Embaralhar a ordem dos cartuchos/condições (ou ocultar o código ao analista).
2. Para cada condição × rpm × carga:
   - 3–5 repetições.
   - Mesma janela de tempo e mesmos sensores.
3. **Diagnóstico cego:** analista classifica sem ver o código da condição.
4. Revelar a verdade e preencher matriz de confusão.

### Matriz de confusão (exemplo)

|  | Prev. H | Prev. OR | Prev. UN | Prev. MI | Prev. LU |
|---|---|---|---|---|---|
| Real H | | | | | |
| Real OR | | | | | |
| Real UN | | | | | |
| Real MI | | | | | |
| Real LU | | | | | |

### Métricas
- Acurácia global.
- Taxa de falso alarme (H classificado como defeito).
- Taxa de detecção precoce (OR/IR detectados antes de sintomas óbvios).
- Comparação entre canais (Phyphox vs ESP32, temperatura, corrente, áudio).

### Critérios de sucesso MVP 0.2
- ≥ 3 condições distintas testadas com repetição.
- Diagnóstico cego registrado.
- Pelo menos um canal demonstra separação útil entre H e pelo menos uma anomalia.
- Falsos alarmes quantificados.

---

## 4. Canais candidatos e o que registrar

| Canal | Grandeza | Observação |
|---|---|---|
| Ouvido do operador | Qualitativo | Escala 0–5 + nota livre |
| Temperatura do cartucho | °C | Sensor de contato ou IR |
| Corrente/consumo do motor | A ou W | Shunt / sensor de corrente |
| Acelerômetro celular (Phyphox) | g ou m/s² | Montagem fixa e repetível |
| Microfone celular (FFT) | dB / espectro | Posição fixa |
| Knock automotivo | mV / espectro | Condicionamento analógico |
| **ESP32 + acelerômetro dedicado** | g + FFT onboard | Preferencial para repetibilidade |
| Combinação no playbook | Score / decisão | Regras transparentes |

---

## 5. Playbook de decisão (esqueleto)

1. **Linha de base OK?** Se não → recalibrar / verificar montagem.
2. **1× ou 2× dominantes e crescentes?** → suspeitar desbalanceamento / desalinhamento.
3. **Energia em BPFO/BPFI (calculados)?** → suspeitar defeito de pista.
4. **Temperatura e corrente sobem sem pico espectral claro?** → lubrificação / atrito.
5. **Canal único discorda dos demais?** → falha de sensor ou montagem.
6. **Decisão:** continuar / reduzir carga-rpm / inspecionar / substituir.

O playbook deve ser escrito de forma que um terceiro consiga seguir os mesmos passos.

---

## 6. Registro mínimo por ensaio

```
ensaio_id, data_hora, operador, firmware, cartucho_id, condicao_real,
rpm_alvo, rpm_medido, carga, sensor_set, arquivo_bruto,
rms, pico, temp_media, corrente_media, picos_fft (1x,2x,bpfo...),
diagnostico_cego, diagnostico_final, observacoes
```

Preferir CSV + pasta de arquivos brutos com o mesmo `ensaio_id`.

---

## 7. O que NÃO fazer

- Mudar montagem do sensor entre condições sem registrar.
- Usar limiar único sem validar falso alarme.
- Revelar a condição ao analista antes do diagnóstico cego.
- Confiar só no celular sem verificar taxa de amostragem e montagem.
- Energizar sem checklist go/no-go.

## Versão em simulação (S3)

O plano estatístico em simulação (número de ensaios, critério de aceite e matriz de confusão para H, pista externa, pista interna e desalinhamento) está em `../10-modo-conceito/04-simulacao-confusao.md`. As 3 a 5 repetições previstas aqui não sustentam taxa de falso alarme.

**Referências:** ver `09-referencias.md` (normas, folhas de dados e repositórios citados nesta pasta).
