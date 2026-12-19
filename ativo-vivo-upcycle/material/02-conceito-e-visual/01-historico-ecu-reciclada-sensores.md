# ECU fora do carro — nó reaproveitado de aquisição para ambiente hostil

**Status:** conceito para avaliação; nenhum tema foi escolhido.  
**Data:** 2026-12-19

## Ideia central

Reaproveitar uma ECU automotiva como frente robusta de aquisição e supervisão de sensores, em vez de expor diretamente um microcontrolador comum ao ambiente hostil.

A ECU não “controla sensores” no sentido estrito: ela alimenta e lê sensores, condiciona sinais, detecta falhas e comanda atuadores. O ESP32 entra como gateway e registrador, não como substituto da ECU.

Pergunta do projeto:

> Uma ECU automotiva reaproveitada mantém leitura confiável e diagnóstico útil sob calor, vibração, interferência e queda de alimentação melhor que uma aquisição comum com ESP32 — e onde esse reaproveitamento deixa de ser defensável?

## Arquitetura mínima

```text
Sensores automotivos reaproveitados
              │
              ▼
ECU ── referência de 5 V, condicionamento, diagnóstico e saídas
 │                         │
 │                         └── relé/driver ── ventoinha Antminer
 ▼
Leitor OBD Bluetooth
              │
              ▼
ESP32 gateway/registrador ── roteador Wi-Fi local isolado
              │
              └── controle de videogame como comando manual não crítico
```

A controladora Antminer fica fora do caminho crítico. Só entra depois, se o modelo for identificado e ela puder funcionar como registrador ou servidor local sem aumentar o risco do projeto.

## Variável inicial recomendada

Começar por **temperatura**, usando sensor automotivo tipo ECT/IAT:

- é uma variável industrial legítima;
- a ECU já conhece a curva do sensor;
- a saída de ventoinha do veículo pode comandar, por relé ou driver adequado, a ventoinha Antminer;
- um termômetro de referência fornece a verdade independente;
- falha, desconexão e leitura fora da faixa podem ser detectadas pelo diagnóstico da ECU.

Depois da prova de conceito, MAP pode representar pressão/vácuo, TPS pode representar posição de válvula e sensor de rotação pode representar velocidade de eixo. Não começar com todos ao mesmo tempo.

## Comparação experimental

Comparar, sob as mesmas condições:

1. ECU + sensor automotivo + leitor OBD + ESP32 registrador;
2. ESP32 lendo diretamente sensor equivalente;
3. instrumento de referência independente.

Aplicar um estresse por vez:

- aquecimento controlado;
- vibração mecânica moderada e repetível;
- interferência do PWM e da ventoinha;
- queda breve e controlada da alimentação;
- mau contato intermitente no conector;
- desconexão e curto simulado do sensor, somente com proteção e corrente limitada.

Medir:

- erro e deriva contra a referência;
- perda de amostras e tempo de recuperação;
- alarmes falsos e falhas não detectadas;
- códigos de diagnóstico gerados;
- latência entre variação real, leitura e comando da ventoinha;
- estado da saída quando comunicação ou sensor falham;
- consumo elétrico do conjunto.

## Decisão que o projeto sustenta

Definir onde uma ECU reaproveitada é aceitável:

- monitoramento não crítico de equipamentos auxiliares;
- bancada didática;
- aquisição temporária ou de baixo custo;
- ambiente quente, vibrante ou eletricamente ruidoso, fora de área classificada.

E onde não é:

- função instrumentada de segurança;
- detecção de gás ou intertravamento crítico;
- área com atmosfera explosiva;
- controle cuja falha coloque pessoas, processo ou meio ambiente em risco;
- aplicação que exija calibração rastreável, suporte do fabricante ou peça de reposição garantida.

## Reciclagem, reaproveitamento e limites

O termo tecnicamente mais preciso é **reuso** ou **remanufatura**, não reciclagem material. A ECU permanece inteira e volta a prestar serviço; isso preserva mais valor que triturar a placa para recuperar materiais.

Para não transformar sustentabilidade em slogan, registrar:

- massa reaproveitada;
- componentes novos evitados;
- componentes novos ainda necessários;
- consumo em operação;
- facilidade de reparo e substituição;
- documentação disponível;
- vida residual desconhecida da ECU;
- destino final quando ela falhar.

Não afirmar economia de carbono sem inventário e cálculo de ciclo de vida.

## Portões antes de assumir o tema

1. Identificar código da ECU, veículo, ano, motor e tipo de combustível.
2. Obter pinagem confiável: alimentação, massas, ignição, CAN/K-line, sensores e saídas.
3. Verificar se há imobilizador ou bloqueio por software.
4. Energizar em bancada com fonte limitada em corrente e fusíveis, sem injetores, bobinas ou bomba de combustível ligados.
5. Confirmar comunicação OBD e quais PIDs realmente respondem.
6. Calibrar o sensor contra referência independente.
7. Confirmar lógica e estado seguro da saída da ventoinha.

Se os portões 1 a 5 falharem, a ECU deixa de ser controladora do projeto. Nesse caso, ela seria apenas carcaça, conector ou doadora de componentes — uma proposta muito mais fraca.

## Segurança

- Ambiente hostil não é sinônimo de área classificada. Robustez automotiva não equivale a certificação para atmosfera explosiva.
- ECU de cabine pode não ter a vedação de uma ECU instalada no compartimento do motor. O grau de proteção da peça concreta é desconhecido até identificar modelo e local original de instalação.
- Sensores, conectores e chicote também precisam suportar temperatura, umidade, vibração e compatibilidade química. Proteger só a ECU não resolve o sistema.
- Controle de videogame não é parada de emergência.
- A ventoinha Antminer exige fonte dimensionada, fusível, grade e fixação; nunca deve ser alimentada pelo ESP32 ou por uma saída lógica da ECU.
- Não ligar cargas de ignição ou combustível para “fazer a ECU acordar” sem esquema e cargas simuladas adequadas.

## Avaliação pelo critério do projeto integrador

- **Fenômeno:** degradação da leitura e do diagnóstico sob estresse ambiental e elétrico.
- **Verdade independente:** instrumento de referência calibrado ou, no mínimo, caracterizado.
- **Decisão:** onde ECU reaproveitada pode ser usada e onde deve ser recusada.
- **Dataset:** erro, deriva, perdas, recuperação, diagnósticos e consumo por condição de estresse.
- **Tolerância à falha:** boa depois que a ECU comunica; ruim antes disso, porque pinagem, imobilizador e PIDs podem matar o projeto no início.
- **Novidade:** alta sem cair em IoT genérico, desde que o centro seja a comparação experimental e não o painel no roteador.

**Veredito provisório:** candidata forte e original, mas condicional. Se a ECU ligar em bancada e entregar PIDs úteis, ela disputa com B5/C2. Se não comunicar, deve ser abandonada cedo, sem transformar o projeto em arqueologia de firmware.
