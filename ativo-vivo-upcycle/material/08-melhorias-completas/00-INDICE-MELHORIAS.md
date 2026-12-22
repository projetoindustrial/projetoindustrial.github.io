# Pacote de melhorias completas — Ativo Vivo Upcycle

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

**Data:** 2026-12-19  
**Versão:** 1.0  
**Objetivo:** elevar a defensabilidade experimental, a segurança e a confiabilidade metrológica do núcleo (rolamentos + manutenção), e abrir caminho para instrumentação dedicada no ESP32 em substituição/complemento ao Phyphox.

## Conteúdo desta pasta

| Arquivo | Conteúdo |
|---|---|
| `01-matriz-riscos-e-plano-acao.md` | Matriz quantificada (RPN), riscos bloqueantes go/no-go, plano de ação priorizado |
| `02-checklist-nr12-go-no-go.md` | Checklist operacional antes de energizar o MVP 0.1 |
| `03-protocolo-experimental-mvp.md` | Protocolo MVP 0.1 → 0.2 → v1.0 (linha de base, cartuchos, diagnóstico cego) |
| `04-memorial-frequencias-6305.md` | Cálculo de BPFO, BPFI, giro da esfera e FTF + tabelas para rotações de ensaio (v2) |
| `05-ficha-medicao-metrologica.md` | Campos metrológicos, tolerâncias e planilha de folgas/desalinhamento |
| `06-instrumentacao-esp32-vs-phyphox.md` | Análise de repositórios open-source, arquitetura recomendada e roadmap de transferência |
| `07-esqueleto-firmware-esp32.md` | Estrutura de firmware mínimo (estados seguros, telemetria, FFT, registro) |
| `08-interfaces-modulos-opcionais.md` | Contratos de dados para ECU, duto, joystick, Antminer e aplauso |
| `09-referencias.md` | Normas, folhas de dados e repositórios citados, com a conferência de 2026-12-20 |

## Ordem de leitura recomendada

1. Riscos e checklist (segurança primeiro).
2. Protocolo experimental + memorial de frequências.
3. Instrumentação ESP32 vs Phyphox (confiabilidade).
4. Firmware e interfaces de módulos.

## Decisão de arquitetura mantida

- **Núcleo (Configuração 0):** bancada de rolamentos + manutenção.
- Módulos (ECU, duto/ventoinha, joystick, controladora Antminer, roteador, aplauso) permanecem **opcionais** e acionáveis por configuração.
- Phyphox continua útil para MVP rápido; a transferência para ESP32 + sensores dedicados é o caminho de **maior confiabilidade e repetibilidade**.

## Estado (2026-12-20)

Projeto em modo conceito: não há hardware nem ensaio previsto. Os documentos desta pasta descrevem como o ensaio seria feito. Ver `../10-modo-conceito/`.
