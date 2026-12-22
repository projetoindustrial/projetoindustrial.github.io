# Interfaces dos módulos opcionais

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

> **Modo conceito (2026-12-20):** o projeto é somente conceito; não há hardware nem ensaio previsto. Este documento descreve como seria feito, não é tarefa em andamento. Ver `10-modo-conceito/00-premissas-modo-conceito.md`.

**Regra de arquitetura:** o núcleo (Configuração 0 = rolamentos + manutenção) funciona sem estes módulos. Cada módulo só é ligado quando houver driver, feedback, limite, deadman (quando aplicável) e permissivo.

---

## 1. Contrato comum

Todo módulo opcional expõe:

| Campo | Tipo | Descrição |
|---|---|---|
| `module_id` | string | ecu / duct / joystick / antminer / applause |
| `enabled` | bool | configuração estática ou runtime |
| `healthy` | bool | autoteste OK |
| `permissive` | bool | condições de segurança do módulo satisfeitas |
| `state` | enum | OFF / STANDBY / ACTIVE / FAULT |
| `last_error` | code | 0 = ok |

O núcleo **ignora** comandos do módulo se `enabled && healthy && permissive` for falso.

---

## 2. ECU aberta (Speeduino / rusEFI ou similar)

**Papel:** sensores automotivos + lógica de limites (não substitui E-stop).

| Sinal | Direção | Notas |
|---|---|---|
| rpm / CKP | ECU → ESP32 | pode ser a verdade de rotação |
| ECT / IAT | ECU → ESP32 | temperatura |
| MAP / TPS | ECU → ESP32 | carga / posição |
| knock | ECU → ESP32 | canal piezo |
| fan_relay / warn_lamp | ESP32 → ECU ou relé | só se permissivo |
| fault_code | ECU → ESP32 | DTC simplificado |

**Permissivo:** comunicação viva + sensores dentro de faixa.  
**Proibido:** usar saída da ECU como único meio de parada de emergência.

---

## 3. Duto / ventoinha (fluxo de ar)

| Sinal | Direção | Notas |
|---|---|---|
| fan_pwm | ESP32 → driver | 0–100% |
| fan_tach | driver → ESP32 | feedback de rotação da ventoinha |
| flow_ok | derivado | tach dentro de faixa para PWM comandado |

**Permissivo:** driver presente, tach coerente, guarda do duto fechada.  
**Uso no núcleo:** opcional (resfriamento ou demonstração de fluxo); não necessário para ensaio de rolamento.

---

## 4. Joystick (HMI opcional — Bluepad32)

| Sinal | Direção | Notas |
|---|---|---|
| intent_axis | Joystick → ESP32 | intenção do operador |
| deadman | Joystick → ESP32 | botão mantido |
| setpoint_out | ESP32 → atuador | só se houver atuador + feedback + limite |

**Regras fechadas (já decididas no projeto):**
- Joystick **não** move carga nem rotação do eixo sem interface de referência no controlador do motor e sem atuador motorizado de carga.
- No máximo: ajusta *setpoint alvo* que o operador atinge manualmente, ou comanda damper/ventoinha **se** houver driver, feedback, limite, deadman e permissivo.
- Sem deadman → intenção ignorada.

---

## 5. Controladora Antminer / servidor local

| Sinal | Direção | Notas |
|---|---|---|
| telemetry_up | ESP32 → servidor | features, estado, logs |
| config_down | servidor → ESP32 | limiares, ensaio_id (não comandos de segurança) |
| dashboard | servidor → UI | fluxograma vivo, FFT, playbook |

**Permissivo:** rede isolada preferencial; autenticação simples no MVP.  
**Proibido:** comando remoto de start sem presença local e permissivo físico.

---

## 6. Aplauso / demonstração

Módulo de demonstração (LEDs, som, animação).  
**Não** participa de medição nem de segurança.  
Só ativo em modo DEMO, nunca em ensaio cego.

---

## 7. Matriz de dependência

| Função | Núcleo | ECU | Duto | Joystick | Antminer | Aplauso |
|---|---|---|---|---|---|---|
| Ensaio de rolamento | obrigatório | opcional | opcional | não | opcional (log) | não |
| Visualização avançada | — | — | — | — | recomendado | — |
| Comando de carga motorizada | — | — | — | só com atuador+deadman | — | — |
| Segurança de parada | hardware | não | não | não | não | não |

---

## 8. Checklist antes de ativar um módulo

1. Hardware do módulo instalado e identificado.
2. Driver e feedback testados em bancada isolada.
3. Limites e permissivos configurados no firmware.
4. Deadman verificado (joystick).
5. Entrada na matriz de riscos atualizada.
6. Documentação e HANDOFF atualizados.

**Referências:** ver `09-referencias.md` (normas, folhas de dados e repositórios citados nesta pasta).
