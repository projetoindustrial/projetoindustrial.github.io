# Núcleo fechado — Lista 2: rolamentos + manutenção

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

**Data da decisão:** 2026-12-19  
**Decisão:** fechar o núcleo do projeto integrador na combinação **Bancada de Rolamentos + Manutenção** da Lista 2.  
**Nome de trabalho da bancada:** Ativo Vivo Upcycle.

## Título de trabalho

**Ativo Vivo Upcycle: bancada real de rolamentos para julgar simulador, sensores baratos e playbook de manutenção**

## Pergunta principal

> Qual canal de baixo custo detecta e classifica corretamente uma condição anormal de rolamento mais cedo, com menos falso alarme, quando confrontado com uma verdade independente conhecida?

Canais candidatos:

- ouvido do operador;
- temperatura do cartucho;
- corrente/consumo do motor;
- acelerômetro do celular com Phyphox;
- microfone do celular com FFT;
- sensor knock automotivo condicionado;
- combinação transparente de evidências no playbook.

## Um fenômeno, uma verdade, uma decisão, um dataset

| Elemento | Fechamento |
|---|---|
| **Fenômeno** | Assinatura mecânica de rolamento saudável, defeituoso, mal lubrificado ou desalinhado sob rotação e carga controladas. |
| **Verdade independente** | Cartucho conhecido, condição preparada e registrada, rotação medida, carga calibrada e frequências características calculadas para o 6305 real. |
| **Decisão** | Continuar operando, reduzir carga/rotação, corrigir lubrificação/alinhamento, inspecionar ou substituir o rolamento. |
| **Dataset** | Repetições por condição × rotação × carga, com linha de base saudável, registros brutos, características extraídas, alarmes e diagnóstico cego travado antes da revelação. |

## Hipóteses de trabalho

1. Defeito de pista externa produz evidência repetível próxima de BPFO e harmônicos quando o defeito está na zona de carga.
2. Desalinhamento e desbalanceamento produzem evidência dominante em 1×/2× rotação e podem mascarar defeito de rolamento se não forem separados.
3. Graxa insuficiente ou excessiva altera temperatura, corrente/torque e vibração antes de produzir uma assinatura espectral limpa.
4. Celular/Phyphox e knock automotivo podem detectar anormalidade, mas terão pontos de cegueira diferentes por montagem, amostragem, ganho e ruído.
5. Playbook com evidências transparentes classifica melhor que limiar único porque separa defeito, desalinhamento, lubrificação e falha de sensor.
6. O simulador sintético acerta a estrutura das frequências, mas erra amplitude, ruído, harmônicos e falsos alarmes quando confrontado com a bancada real.

## Escopo principal

### Entra

- Bancada real com motor de máquina de lavar, correia, eixo, dois apoios UCP205 e cartucho 6305 intercambiável em balanço.
- Carga radial controlada por alavanca 3:1, com calibração e batente em 250 N.
- Condições controladas: saudável, defeito de pista externa, defeito de pista interna ou elemento rolante se preparável com segurança, graxa insuficiente, graxa excessiva, contaminação controlada, desalinhamento/soft foot e desbalanceamento conhecido.
- ECU aberta fácil de reprogramar como frente de sensores automotivos.
- ESP32 original como integração, registro, ventoinha, célula de carga, playbook e telão.
- Celular/Phyphox para acelerômetro, microfone, FFT, sincronização por palma e exportação.
- Gêmeo virtual com frequências previstas, calculadoras, fluxograma vivo e comparação modelo × real.
- Linha de base saudável por rotação, carga, posição do celular e estado do duto.
- Diagnóstico cego com previsão travada antes de revelar o cartucho.
- Análise de falso alarme, falha perdida e custo operacional declarado por limiar.
- Comparação simulador sintético × sinal real.

### Fica como demonstração/fase, não como núcleo

- Duto de ar com ventoinha Antminer, escoamento ordenado/transição/turbulência, damper e obstáculos.
- Controle de videogame como HMI não crítica.
- Controladora Antminer como servidor local opcional.
- Roteador em rede local isolada.
- Palma inicial de sincronização e aplauso final monitorado.
- Módulos futuros B5, B10, A7/A8, D2, D5 etc., somente depois do núcleo defendido.

### Não entra como promessa

- Análise vibratória industrial calibrada.
- Diagnóstico garantido de qualquer rolamento em qualquer máquina.
- Segurança funcional, SIS ou área classificada/explosiva.
- Vida útil restante absoluta sem ensaio de degradação suficiente.
- Probabilidade estatística calibrada a partir de poucos testes cegos.
- Sustentabilidade quantificada sem inventário de massa, consumo, peças novas e destino final.

## Matriz mínima de ensaio

Condições iniciais, uma por vez:

1. saudável;
2. defeito de pista externa na zona de carga;
3. defeito de pista externa fora da zona de carga;
4. graxa insuficiente;
5. graxa excessiva;
6. desalinhamento/soft foot medido;
7. desbalanceamento conhecido;
8. sensor deslocado ou cabo com mau contato, como falha de medição.

Variáveis:

- rotação do eixo: 600, 900, 1.200, 1.500 e 1.800 rpm, se o motor real sustentar com segurança;
- carga radial: 50, 100, 150 e 200 N nos ensaios principais; 250 N só como limite/batente;
- repetições: mínimo de 3 por célula principal, com remontagem do cartucho quando a pergunta for repetibilidade;
- estado do duto: desligado nos ensaios principais de rolamento; ligado só em ensaio específico de interferência/ruído.

## Métricas

- erro entre pico observado e frequência característica prevista;
- amplitude relativa em BPFO/BPFI/BSF/FTF, 1×, 2×, harmônicos e bandas laterais;
- RMS, pico, crest factor e envelope, quando aplicável;
- temperatura do cartucho e taxa de subida;
- corrente/potência do motor;
- tempo até detecção por canal;
- acerto, falso alarme e falha perdida no diagnóstico cego;
- repetibilidade entre montagens do mesmo cartucho;
- divergência simulador × real;
- custo operacional declarado de falso alarme × falha perdida por limiar.

## Critério de sucesso

O projeto não precisa provar que o celular “substitui” um analisador industrial. Ele precisa entregar, com dados:

1. linha de base saudável repetível;
2. mapa de quais canais detectam quais condições;
3. limites e pontos de cegueira de cada canal;
4. playbook que explica evidência a favor, evidência contra e ação recomendada;
5. diagnóstico cego com acertos, erros e incerteza declarados;
6. decisão de manutenção defensável para a bancada.

Resultado negativo também é resultado: se um canal não detectar defeito sem falso alarme, o relatório publica o limite e o playbook passa a exigir outro canal ou inspeção.

## Segurança e validade

- Guarda, intertravamento e E-stop físico independentes de software.
- Troca de cartucho somente parado, sem carga e com alavanca travada.
- Defeitos contidos, sem fragmentos soltos.
- Marcas testemunha em eixo, bucha, anéis e carcaça; se a marca mover, o ensaio vira defeito de montagem e deve ser rotulado assim.
- Posição do celular com batentes mecânicos; celular solto invalida comparação fina.
- Frequências características recalculadas para fabricante/modelo real do 6305.
- Carga calibrada; relação 3:1 da alavanca não é calibração.

## Entregáveis do núcleo

- Bancada física guardada e comissionada.
- Cartuchos identificados com ficha de condição.
- Firmware ESP32 + configuração ECU versionados.
- Telão/gêmeo virtual com FFT, frequências previstas e playbook.
- Dataset bruto e processado com metadados.
- Relatório com método, incerteza, resultados, erros e decisão.
- Roteiro de apresentação com linha de base, teste cego, ajuste pelo playbook e revelação do cartucho.

## Próxima decisão prática

Antes de comprar ou cortar: identificar motor real, ESP32, controle, ventoinha Antminer, controladora Antminer, sensores e espaço/regras do laboratório. Depois disso, lista de compras mínima e ficha de medição das peças reais.
