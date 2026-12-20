# Matriz de riscos quantificada + plano de ação

> **Modo conceito (2026-12-20):** o projeto é somente conceito; não há hardware nem ensaio previsto. Este documento descreve como seria feito, não é tarefa em andamento. Ver `10-modo-conceito/00-premissas-modo-conceito.md`.

**Projeto:** Ativo Vivo Upcycle — núcleo rolamentos + manutenção  
**Referências:** NR-01/PGR, NR-06, NR-09, NR-10, NR-11, NR-12, NR-15, NR-17, NR-23, NR-25, NR-26, ABNT NBR ISO 12100, ISO 13849-1/-2, ISO 13850, ISO 14119, ISO 14120, ISO 13857, ISO 14118, ABNT NBR IEC 60204-1, ABNT NBR 5410, IEC 60529, ISO 20816, ISO 13373.

## Escala usada

**Severidade (S)**  
1 = leve | 2 = moderada | 3 = séria | 4 = grave | 5 = catastrófica  

**Probabilidade (P)**  
1 = rara | 2 = improvável | 3 = possível | 4 = provável | 5 = quase certa  

**RPN = S × P**  
- 1–6: baixo  
- 8–12: médio  
- 15–20: alto  
- 25: crítico  

**Bloqueante:** impede energizar o MVP até controle implementado e verificado.

---

## 1. Riscos bloqueantes (go/no-go)

| ID | Risco | S | P | RPN | Normas | Controle mínimo obrigatório | Status |
|---|---|---|---|---|---|---|---|
| R01 | Ausência ou inadequação de guarda (acesso a eixo, polias, cartucho) | 5 | 4 | 20 | NR-12, ISO 14120, ISO 13857 | Guarda fixa ou móvel intertravada; distâncias de segurança; inspeção visual | **Bloqueante** |
| R02 | Partida inesperada (energia residual, comando remoto, falha de software) | 5 | 3 | 15 | NR-12, ISO 14118, ISO 13849 | Chave seccionadora local + botão de emergência + “zero energy” verificado | **Bloqueante** |
| R03 | Tempo de parada excessivo / freio insuficiente | 4 | 3 | 12 | NR-12, ISO 13850 | Medir tempo de parada; se > limite, reduzir rpm ou melhorar freio | **Bloqueante** |
| R04 | Choque elétrico / incêndio (fiação, aterramento, sobrecarga) | 5 | 3 | 15 | NR-10, NBR 5410, IEC 60204-1 | Aterramento, proteção diferencial, isolamento, verificação de continuidade | **Bloqueante** |
| R05 | Sobrevelocidade do eixo | 4 | 3 | 12 | NR-12, ISO 13849 | Limite de rpm no firmware + proteção mecânica ou térmica | **Bloqueante** |
| R06 | Projeção de massa (parafuso, massa de desbalanceamento, fragmento) | 5 | 2 | 10 | NR-12, ISO 12100 | Guarda completa + verificação de fixações antes de cada ensaio | **Bloqueante** |
| R07 | Energia armazenada na mola/alavanca de carga | 4 | 3 | 12 | ISO 14118 | Procedimento de descarga + travamento mecânico antes de intervenção | **Bloqueante** |
| R08 | Software comandando função de segurança sem SIL/PL | 5 | 3 | 15 | ISO 13849, IEC 60204-1 | Segurança por hardware (E-stop, seccionadora); software só supervisiona | **Bloqueante** |
| R09 | Público/cabos no perímetro de ensaio | 3 | 4 | 12 | NR-12, NR-17 | Barreira física + demarcação + proibição de circulação | **Bloqueante** |
| R10 | Manutenção sem bloqueio/etiquetagem (LOTO) | 5 | 3 | 15 | NR-10, NR-12, ISO 14118 | Procedimento LOTO escrito e treinado | **Bloqueante** |

**Regra:** nenhum ensaio energizado enquanto qualquer item da lista acima estiver “aberto”.

---

## 2. Riscos altos e médios (não bloqueantes, mas prioritários)

| ID | Risco | S | P | RPN | Controle recomendado | Prazo sugerido |
|---|---|---|---|---|---|---|
| R11 | Queimadura por temperatura do motor/cartucho | 3 | 3 | 9 | Termômetro + limite de parada térmica | MVP 0.1 |
| R12 | Ruído excessivo (exposição) | 2 | 4 | 8 | NR-15; EPI auricular; tempo de exposição | MVP 0.1 |
| R13 | Vibração transmitida à base/estrutura | 2 | 3 | 6 | Isolamento; verificar fixação da base | MVP 0.2 |
| R14 | Erro de montagem do cartucho (aperto incorreto) | 3 | 3 | 9 | Torque especificado + checklist de montagem | MVP 0.1 |
| R15 | Desalinhamento induzido por montagem | 3 | 3 | 9 | Procedimento de alinhamento + medição | MVP 0.2 |
| R16 | Falha de sensor gerando falso alarme ou cegueira | 2 | 4 | 8 | Diagnóstico de faixa; comparação multi-canal | MVP 0.2 |
| R17 | Dados não rastreáveis (falta de metadados) | 2 | 4 | 8 | Registro obrigatório: data, rpm, carga, cartucho, firmware | MVP 0.1 |
| R18 | Cabo de sensor rompido por movimento | 2 | 3 | 6 | Alívio de tração; roteamento fixo | MVP 0.1 |
| R19 | Contato com partes quentes após parada | 3 | 2 | 6 | Aviso + tempo de espera | Contínuo |
| R20 | Uso de joystick sem deadman/limite | 4 | 2 | 8 | Deadman + limites de atuador (só se módulo ativo) | Antes do módulo |

---

## 3. Plano de ação priorizado

### Fase A — Antes de energizar (bloqueantes)

1. Instalar e verificar guarda (R01).
2. Instalar seccionadora local + E-stop (R02, R08).
3. Verificar aterramento e proteção elétrica (R04).
4. Medir tempo de parada em rpm de ensaio (R03).
5. Confirmar limite de rpm e proteção contra sobrevelocidade (R05).
6. Inspecionar fixações e ausência de massas soltas (R06).
7. Procedimento escrito de descarga de mola/alavanca (R07).
8. Demarcação de área e proibição de público (R09).
9. Procedimento LOTO (R10).

**Entregável:** checklist go/no-go assinado (ver `02-checklist-nr12-go-no-go.md`).

### Fase B — MVP 0.1 (bancada segura + linha de base)

- Controles R11–R14, R17, R18.
- Registro de calibração e versão de firmware.
- Linha de base com cartucho saudável.

### Fase C — MVP 0.2 (experimento defensável)

- Controles R15, R16.
- Cartuchos conhecidos, repetição, diagnóstico cego.
- Comparação multi-canal (celular vs ESP32 dedicado, se disponível).

### Fase D — Módulos opcionais

- Só após núcleo estável e checklist de segurança do módulo específico.

---

## 4. Responsabilidades sugeridas

| Papel | Responsabilidade |
|---|---|
| Operador de ensaio | Executar checklist go/no-go; registrar metadados |
| Responsável técnico | Validar controles bloqueantes; aprovar energização |
| Segurança/SENAI | Revisar LOTO, guarda e elétrica |
| Documentação | Manter matriz e status atualizados no ZIP único |

---

## 5. Critério de encerramento de risco

Um risco só sai de “aberto” quando:
1. Controle implementado;
2. Evidência registrada (foto, medição, checklist);
3. Revisão por segunda pessoa (quando aplicável).

**Referências:** ver `09-referencias.md` (normas, folhas de dados e repositórios citados nesta pasta).
