# Checklist go/no-go — antes de energizar o MVP 0.1

> **Modo conceito (2026-12-20):** o projeto é somente conceito; não há hardware nem ensaio previsto. Este documento descreve como seria feito, não é tarefa em andamento. Ver `10-modo-conceito/00-premissas-modo-conceito.md`.

**Projeto:** Ativo Vivo Upcycle  
**Uso:** preencher e assinar a cada sessão de ensaio ou após qualquer intervenção mecânica/elétrica.

Data: ____/____/________  
Operador: _________________________  
Responsável técnico: _________________________  
Firmware / versão: _________________________  
Cartucho: _________________________  

---

## A. Guarda e acesso (NR-12 / ISO 14120 / ISO 13857)

| # | Item | OK | NOK | N/A | Observação |
|---|---|---|---|---|---|
| A1 | Guarda cobre eixo, polias e zona do cartucho | ☐ | ☐ | ☐ | |
| A2 | Não há abertura que permita acesso a partes móveis em movimento | ☐ | ☐ | ☐ | |
| A3 | Guarda móvel (se houver) possui intertravamento ou só abre com máquina parada | ☐ | ☐ | ☐ | |
| A4 | Distâncias de segurança respeitadas | ☐ | ☐ | ☐ | |
| A5 | Fixações da guarda apertadas | ☐ | ☐ | ☐ | |

## B. Comando e energia (NR-12 / ISO 14118 / ISO 13850)

| # | Item | OK | NOK | N/A | Observação |
|---|---|---|---|---|---|
| B1 | Seccionadora local identificada e acessível | ☐ | ☐ | ☐ | |
| B2 | Botão de emergência (E-stop) testado (corta energia / para motor) | ☐ | ☐ | ☐ | |
| B3 | Após E-stop, reinício exige ação deliberada (não auto-reinicia) | ☐ | ☐ | ☐ | |
| B4 | Verificação de “zero energy” antes de abrir guarda ou intervir | ☐ | ☐ | ☐ | |
| B5 | Software **não** é o único meio de segurança | ☐ | ☐ | ☐ | |

## C. Elétrica (NR-10 / NBR 5410 / IEC 60204-1)

| # | Item | OK | NOK | N/A | Observação |
|---|---|---|---|---|---|
| C1 | Aterramento contínuo verificado | ☐ | ☐ | ☐ | |
| C2 | Isolamento de cabos íntegro | ☐ | ☐ | ☐ | |
| C3 | Proteção contra sobrecorrente presente | ☐ | ☐ | ☐ | |
| C4 | Fontes de baixa tensão (ESP32, sensores) separadas de potência | ☐ | ☐ | ☐ | |
| C5 | Não há emendas improvisadas expostas | ☐ | ☐ | ☐ | |

## D. Mecânica e projeção

| # | Item | OK | NOK | N/A | Observação |
|---|---|---|---|---|---|
| D1 | Parafusos, massas e acoplamentos apertados | ☐ | ☐ | ☐ | |
| D2 | Cartucho travado conforme torque especificado | ☐ | ☐ | ☐ | |
| D3 | Nenhuma ferramenta ou objeto solto na zona de rotação | ☐ | ☐ | ☐ | |
| D4 | Energia da mola/alavanca de carga descarregada ou travada | ☐ | ☐ | ☐ | |
| D5 | Tempo de parada medido e aceitável para rpm de ensaio | ☐ | ☐ | ☐ | Valor: _____ s |

## E. Perímetro e pessoas

| # | Item | OK | NOK | N/A | Observação |
|---|---|---|---|---|---|
| E1 | Área demarcada | ☐ | ☐ | ☐ | |
| E2 | Apenas pessoas autorizadas no perímetro | ☐ | ☐ | ☐ | |
| E3 | Cabos fora de passagem | ☐ | ☐ | ☐ | |
| E4 | EPI disponível (óculos, protetor auricular se necessário) | ☐ | ☐ | ☐ | |

## F. Instrumentação e registro

| # | Item | OK | NOK | N/A | Observação |
|---|---|---|---|---|---|
| F1 | Sensores montados e cabos aliviados de tração | ☐ | ☐ | ☐ | |
| F2 | Registro de ensaio preparado (planilha/CSV) | ☐ | ☐ | ☐ | |
| F3 | Limite de rpm configurado no controlador/firmware | ☐ | ☐ | ☐ | |
| F4 | Condição do cartucho e carga registradas | ☐ | ☐ | ☐ | |

---

## Decisão

☐ **GO** — todos os itens críticos OK; autorizado energizar.  
☐ **NO-GO** — há item NOK bloqueante; não energizar.

Assinatura operador: _________________  
Assinatura responsável: _________________  

---

## Pós-ensaio (rápido)

| # | Item | OK | Observação |
|---|---|---|---|
| P1 | Máquina parada e seccionada | ☐ | |
| P2 | Dados salvos com metadados | ☐ | |
| P3 | Anomalias registradas | ☐ | |
| P4 | Área limpa | ☐ | |

**Referências:** ver `09-referencias.md` (normas, folhas de dados e repositórios citados nesta pasta).
