# HANDOFF — Ativo Vivo Upcycle

**Atualizado em:** 2026-12-19  
**Regra de pacote:** manter um único ZIP com todo o material. Novas entregas devem atualizar este pacote completo, sem criar ZIPs parciais concorrentes.

## Decisão atual

O usuário fechou o núcleo na **Lista 2: rolamentos + manutenção**.

Título de trabalho:

> **Ativo Vivo Upcycle: bancada real de rolamentos para julgar simulador, sensores baratos e playbook de manutenção**

Pergunta principal:

> Qual canal de baixo custo detecta e classifica corretamente uma condição anormal de rolamento mais cedo, com menos falso alarme, quando confrontado com uma verdade independente conhecida?

Documento de fechamento: `01-listas-e-escolha/06-nucleo-fechado-rolamentos-manutencao.md`.

## Um fenômeno, uma verdade, uma decisão, um dataset

- **Fenômeno:** assinatura mecânica de rolamento saudável, defeituoso, mal lubrificado ou desalinhado sob rotação e carga controladas.
- **Verdade independente:** cartucho conhecido, rotação medida, carga calibrada e frequências características do 6305 real.
- **Decisão:** continuar, reduzir carga/rotação, corrigir lubrificação/alinhamento, inspecionar ou substituir.
- **Dataset:** repetições condição × rotação × carga, linha de base saudável, registros brutos, características, alarmes e diagnóstico cego.

## Arquitetura resumida

```text
Motor máquina de lavar → correia → eixo → apoios UCP205 → cartucho 6305 em balanço
Sensores automotivos → ECU aberta → CAN → ESP32 original → telão/playbook
Celular/Phyphox → rede local isolada → servidor/telão
Ventoinha Antminer → duto de ar demonstrativo/fase
E-stop + guarda → cadeia física → contator do motor
```

## O que já existe neste pacote

- Lista de 48 ideias e Lista 2 por repositório/site.
- Ranking revisado, pódio v3 e mapa da bancada nas duas listas.
- Núcleo fechado rolamentos + manutenção.
- Conceito Ativo Vivo Upcycle e histórico da ECU reciclada.
- Montagem mecânica detalhada.
- Ligação ECU/ESP32/sensores.
- Firmware e playbook desenhados.
- Desenho cotado Rev. A em PDF A3, SVGs e memorial de cotas.
- HTML do telão/fluxograma vivo e fonte do widget.
- Anexo A1 extraído, sem ZIP interno.

## Correções e limites importantes

- O usuário **não tem a ECU**; precisa ser uma fácil de reprogramar. Direção atual: ECU aberta tipo Speeduino/rusEFI.
- Valores dos HTML são simulados, não dados reais.
- Nenhum código foi compilado ou testado em hardware.
- Desenho cotado não libera fabricação sem medir peças reais.
- Duto: com ventoinha 38 + plenum 180 + colmeia 60 dentro de X=220–1.080, o trecho transparente resulta em 582 mm, não 700 mm.
- Alavanca fechada com mola/célula em X=800, carga em X=960 e pivô em X=1.040; relação 240/80 = 3,0.
- Ambiente hostil não significa área classificada/explosiva.
- Playbook mostra força de evidência, não probabilidade calibrada.

## Pendências antes de comprar/cortar

1. Motor de máquina de lavar: tipo, modelo, tensão, corrente, eixo, pés, tacômetro/controlador.
2. ECU aberta pretendida e revisão da placa.
3. ESP32 exato, preferencialmente original para Bluetooth Classic.
4. Controle de videogame e protocolo.
5. Ventoinha Antminer: modelo, corrente, pinagem e lógica PWM.
6. Controladora Antminer: modelo, alimentação e sistema.
7. Sensores automotivos disponíveis e pinagens.
8. UCP205 e 6305 reais: fabricante, dimensões, folga e geometria.
9. Celular e taxa real do acelerômetro no Phyphox.
10. Espaço, transporte e regras de segurança do laboratório SENAI.

## Próximos passos possíveis

Escolher um, sem empilhar todos:

1. ficha de medição das peças reais;
2. lista de compras mínima;
3. esqueleto de código simulado do ESP32/playbook;
4. roteiro de apresentação/defesa do núcleo fechado.

## Regras para continuar

- Um único ZIP completo como fonte portátil do projeto.
- Não tratar simulação como dado real.
- Não afirmar pinagem, corrente ou compatibilidade sem modelo/folha.
- Separar fato observado, interpretação e recomendação.
- Manter o núcleo estreito; duto, controle, servidor e aplauso são fase/demonstração.
- Registrar calibração, versão de firmware e condição de cada ensaio.

## Atualização 2026-12-19 — review de foco, módulos e joystick

Review salvo em `01-listas-e-escolha/07-review-foco-modulos-e-joystick.md`. Decisão de arquitetura: Configuração 0 é o único item em foco, rolamentos + manutenção. ECU, duto/ventoinha, joystick, controladora Antminer, roteador e aplauso são módulos adicionais acionáveis por configuração, não dependências do núcleo. Joystick é HMI opcional: envia intenções ao ESP32 via Bluepad32; só controla damper/ventoinha ou outro atuador quando houver driver, feedback, limite, deadman e permissivo. Sem atuador motorizado de carga e sem interface de referência no controlador do motor, joystick não move carga nem rotação do eixo; no máximo ajusta setpoint alvo para o operador atingir manualmente. Próximo passo recomendado: ficha de medição das peças reais.

## Atualização 2026-12-19 — normas e MVP

O review recebeu adendo normativo e definição de MVP. Normas/referências a incorporar: NR-01/PGR, NR-06, NR-09, NR-10, NR-11, NR-12, NR-15, NR-17, NR-23, NR-25, NR-26, ABNT NBR ISO 12100, ISO 13849-1/-2, ISO 13850, ISO 14119, ISO 14120, ISO 13857, ISO 14118, ABNT NBR IEC 60204-1, ABNT NBR 5410, IEC 60529, EMC, ISO 20816, ISO 13373, metrologia/calibração, LGPD quando houver pessoas e acessibilidade/usabilidade. MVP do núcleo não significa todos os equipamentos presentes: MVP 0.1 prova bancada segura e linha de base; MVP 0.2 experimento defensável com cartuchos, repetição e diagnóstico cego; v1.0 apresentação/defesa. ECU, duto, joystick, Antminer e aplauso são módulos/melhorias por configuração. Próximo passo: ficha de medição + inventário de riscos + lista mínima do núcleo.

## Atualização 2026-12-19 — ficha de medição e inventário de riscos

Criada pasta `07-medicao-e-riscos/` no ZIP único: ficha detalhada para motor/controlador, transmissão/eixo/UCP205/6305, base/guarda/carga/ergonomia, ESP32/celular/instrumentação, módulo ECU, módulo ar/duto, HMI/rede/servidor, elétrica/segurança e processos do SENAI; inventário inicial com 35 riscos, severidade/probabilidade, normas, controles e ações; CSVs preenchíveis de medição e riscos prioritários. Riscos que bloqueiam energizar o MVP: guarda/distâncias, partida inesperada, tempo de parada, elétrica/incêndio, sobrevelocidade, projeção de massa, energia da mola/alavanca, software comandando segurança, público/cabos e manutenção sem bloqueio.

## Atualização 2026-12-19 — pacote de melhorias completas + ESP32 vs Phyphox

Criada pasta `08-melhorias-completas/` com:

- Matriz de riscos RPN e lista go/no-go bloqueante.
- Checklist operacional NR-12.
- Protocolo experimental (MVP 0.1/0.2/v1.0) com diagnóstico cego e matriz de confusão.
- Memorial de frequências do 6305.
- Ficha metrológica ampliada.
- Análise de repositórios open-source para vibração/FFT no ESP32 (esp-dsp, KISS_FFT, TinyML-Fan-Fault-Detection, MPU6050_VIBRATIONRMS, Stick-CPlus Vibration Analyser, phyphox-arduino, etc.) e roadmap híbrido: Phyphox como canal auxiliar; ESP32 + acelerômetro dedicado (≥1 kHz + FFT local) como canal principal de maior confiabilidade.
- Esqueleto de firmware e contratos dos módulos opcionais.

**Próximos passos recomendados:**
1. Executar checklist go/no-go e fechar riscos bloqueantes antes de energizar.
2. Medir geometria real do 6305 e recalcular BPFO/BPFI.
3. Montar MPU6050/ADXL345 no ESP32; validar amostragem e FFT; comparar com Phyphox.
4. Rodar linha de base (MVP 0.1) e depois cartuchos conhecidos com diagnóstico cego (MVP 0.2).

## Atualização 2026-12-20 — projeto somente conceito

Decisão do autor: o projeto é somente conceito, sem peças físicas nem ensaio previsto. As pendências de medição viram premissas declaradas (`10-modo-conceito/00-premissas-modo-conceito.md`); o 6305 de referência é a variante NTN-SNR de 7 esferas (`03-documentacao-tecnica/geometria-6305.json`). A ficha de medição fica adiada. Primeiro trabalho conceitual: simulação sintética de detecção (`10-modo-conceito/01-simulacao-deteccao-sintetica.md`), que mostra que 1 kHz com espectro bruto detecta defeitos de severidade média ou alta e que a vantagem de taxas maiores com envelope aparece em defeito fraco com ressonância alta (resultado depende de premissas sem fonte). Site mantido separado da home do ecossistema e dos pontos de verificação.

## Atualização 2026-12-20 — Sprint S1 concluída

Fontes e consistência da pasta 08: `08-melhorias-completas/09-referencias.md`, licenças corrigidas, banda dos sensores ligada à simulação (06, seção 3.5), nota de modo conceito nos documentos, LEIA_ME e índice atualizados. Auditoria v3 em `09-auditoria/`. Próxima: S2 (robustez da simulação).

## Atualização 2026-12-20 — registro de fontes

Criado `ativo-vivo-upcycle/FONTES-E-ATRIBUICOES.md` (origem de dados, repositórios, normas, produtos e ferramentas; sem reivindicar licença). Regra: toda fonte nova entra nesse registro no mesmo commit do dado; nenhuma fonte é removida.

## Atualização 2026-12-20 — Sprint S2 concluída

Sensibilidade da simulação (`10-modo-conceito/03-simulacao-sensibilidade.md`): com IC de 95%, o espectro bruto a 1 kHz só detecta defeito severo em rotação moderada ou alta (600 rpm, A=5: 21% para pista externa); o envelope a 10 kHz detecta 100% para ressonâncias até 3 kHz; ressonância acima de ~4 kHz não foi detectada de forma confiável (taxa maior não testada). Números da v1 e da v2 não são comparáveis (escala de A). Próxima: S3.

## Atualização 2026-12-20 — Sprint S3 concluída

Plano estatístico em simulação (`10-modo-conceito/04-simulacao-confusao.md`): matriz de confusão para H, PE, PI e DES. Sensor de 1 kHz com espectro bruto: acerto de 52% a 71% com defeito fraco e de 70% a 98% com defeito forte; sensor de 10 kHz com envelope: 100%, resultado otimista por construção (ressonância conhecida, ruído branco). Plano: 100 ensaios por classe e condição, aceite com IC, relato completo. Próxima: S4 (widget e página).

## Atualização 2026-12-20 — Sprint S4 concluída

Página (`ativo-vivo-upcycle/index.html`): seletor de variante do rolamento (NTN-SNR 6305ZZ, 6305N e NSK com Dp estimado) com fonte exibida para cada conjunto de fatores; painel de detecção sintética (rotação, severidade e sensor) com os resultados da S3 e a tabela da S2, ambos com IC 95% e aviso de dados sintéticos; `main` e `h1`, foco visível por teclado, `aria-pressed` nos botões, regiões `aria-live` e espectro com `role=img`. Contrastes de texto conferidos (mínimo 4,55:1). Testado em DOM simulado (jsdom): 0 erros, sem recursos externos. Não testado em navegador real nem com leitor de tela. Próxima: S5 (instrumentação conceitual).

## Atualização 2026-12-20 — Sprint S5 concluída

Comparação de sensores por folha de dados (`10-modo-conceito/05-instrumentacao-conceitual.md`): MPU-6050 (banda de 260 Hz, taxa de 1 kHz, fim de linha segundo a TDK), ADXL345 (ODR até 3,2 kHz, banda de 1,6 kHz) e IIS3DWB (banda de 6 kHz, ODR de 26,667 kHz, lido no original da ST). Recomendação conceitual: ADXL345 para o núcleo; IIS3DWB para envelope. Celular: nenhuma taxa assumida. Preço e disponibilidade não verificados. Próxima: S6 (fechamento v1.0).

## Atualização 2026-12-20 — Sprint S6 concluída (conceito v1.0)

Fechamento: roteiro de apresentação (`10-modo-conceito/06-roteiro-apresentacao.md`), auditoria v4 (`09-auditoria/auditoria_2026-12-20_v4.md`), manifesto SHA-256 regenerado (continha a linha `./motor` sem arquivo) e pacote `ativo-vivo-upcycle-conceito_2026-12-20_v1.zip` com um documento de controle. Para retomar em outra conta ou sessão: ler este HANDOFF, `10-modo-conceito/02-sprints.md` e `09-auditoria/auditoria_2026-12-20_v4.md`. Pendências na auditoria v4.

## Atualização 2026-12-21 — verificação externa aplicada

Relatório de verificação por LLM com navegação (`09-auditoria/verificacao-externa_2026-12-21_v1.md`) conferido e aplicado (auditoria v5): fatores por fabricante (SNR, Schaeffler, NTN, NSK), nº de esferas calculado, licenças e datas dos repositórios, edições de normas, limites de barramento do ADXL345, MPU-6050 obsoleto, preços indicativos e `07-premissas-e-literatura.md` (ressonâncias reais de 9 a 33 kHz fora do que foi simulado). Página: variante Schaeffler e estilo dos botões selecionados. Pacote v3.

## Atualização 2026-12-22 — palma/aplauso removido e teste no celular

Decisão do autor: o cenário de palma/aplauso da banca é desnecessário e foi removido da página e do escopo. Teste no celular (Muse) conferido: painel e variantes batem com os dados; corrigidos slider da ventoinha, retorno de link externo, rodapé e ponte severidade 5 = forte. Auditoria v6. Pacote v4.

## Atualização 2026-12-22 — S7, ressonâncias altas

`10-modo-conceito/08-simulacao-alta-ressonancia.md`: cadeia de 6,3 kHz detecta 100% em 3 kHz, só com defeito forte em 9 kHz e falha em 15 e 33 kHz; banda larga (100 kHz) detecta 100% (otimista). Recomendação de sensor vale até cerca de 3 kHz de ressonância. Auditoria v7. Pacote v5.
