# Ativo Vivo Upcycle — material completo em um único ZIP

> **Atualização (2026-12-22):** o módulo de palma/aplauso (banca como fonte de sinal) foi removido do escopo por decisão do autor; os trechos sobre ele neste documento são históricos.

**Data:** 2026-12-19  
**Decisão registrada:** núcleo fechado na Lista 2 — **rolamentos + manutenção**.  
**Estado (2026-12-20):** projeto somente conceito, sem hardware nem ensaio previsto. Premissas e plano em `10-modo-conceito/`; auditorias em `09-auditoria/`; geometria do rolamento em `03-documentacao-tecnica/geometria-6305.json`.  
**Fontes:** registro consolidado em `../FONTES-E-ATRIBUICOES.md` (no repositório, na pasta acima de `material/`); nenhuma licença é reivindicada.  
**Regra daqui em diante:** manter **um único ZIP** com todo o material do projeto; novas versões substituem o pacote completo, sem espalhar ZIPs parciais.

## Comece por aqui

1. `01-listas-e-escolha/06-nucleo-fechado-rolamentos-manutencao.md` — pergunta principal, escopo, matriz de ensaio, métricas e critério de sucesso.
2. `HANDOFF.md` — estado atual, decisões, pendências e próximos passos para continuar em outra conta/LLM.
3. `04-desenho-cotado/ativo-vivo-upcycle-desenho-cotado-A3.pdf` — desenho cotado Rev. A em 5 folhas A3.
4. `05-html/bancada-e-fluxograma-vivo-telao.html` — bancada e fluxograma vivo simulados para abrir no navegador/telão.

## Estrutura do pacote

### `01-listas-e-escolha/`

- `01-lista-48-ideias.md` — primeira lista de ideias de projetos integradores.
- `02-lista2-por-repositorio-site.md` — segunda lista, ativo por ativo.
- `03-ranking-revisado-e-proposta-a1.md` — autocrítica do ranking e proposta A1.
- `04-podio-v3-e-inventario-minimo.md` — pódio condicional e especificações mínimas de inventário.
- `05-mapa-bancada-nas-duas-listas.md` — quais ideias a bancada viabiliza direta ou com adaptações.
- `06-nucleo-fechado-rolamentos-manutencao.md` — decisão final de núcleo e desenho do experimento.

### `02-conceito-e-visual/`

- `01-historico-ecu-reciclada-sensores.md` — proposta anterior, mantida como histórico; o usuário corrigiu que não tem a ECU.
- `02-conceito-ativo-vivo-upcycle.md` — conceito expandido com ECU aberta, mineradora, carro, máquina de lavar, rolamentos, duto, Phyphox e playbook.

### `03-documentacao-tecnica/`

- `01-montagem-mecanica.md`
- `02-ligacao-ecu-esp32-sensores.md`
- `03-firmware-e-playbook.md`

### `04-desenho-cotado/`

- PDF A3 único com 5 folhas;
- SVGs editáveis;
- PDFs individuais por folha;
- memorial de cotas, tolerâncias e medições.

### `05-html/`

- telão independente da bancada/fluxograma vivo;
- fonte HTML do widget interativo.

Os valores dos HTML são simulados. O card interativo de firmware/playbook existiu como widget da conversa; o conteúdo dele está em `03-documentacao-tecnica/03-firmware-e-playbook.md`.

### `06-anexo-a1-alternativa/`

Material da alternativa A1 sem esperar inventário, extraído sem ZIP interno:

- proposta A1;
- folha de coleta CSV;
- exemplo sintético CSV;
- script `analisar_a1.py`.

A1 fica como alternativa/anexo. O núcleo escolhido é rolamentos + manutenção.

## Limites que continuam valendo

- Nenhuma compra foi feita.
- Nenhum código foi compilado ou testado em hardware.
- Desenho cotado é referência, não liberação de fabricação.
- Antes de cortar/usinar: medir motor, UCP205, 6305, ventoinha Antminer, ESP32, controle, sensores e regras do laboratório.
- Ambiente hostil não é área classificada/explosiva.
- E-stop, guarda e intertravamento devem ser físicos e independentes de software.
- Confiança do playbook é força de evidência, não probabilidade calibrada.

## Controle de integridade

`MANIFESTO-SHA256.txt` contém os hashes SHA-256 de todos os arquivos do pacote, exceto o próprio manifesto.

## Review de foco e módulos

`01-listas-e-escolha/07-review-foco-modulos-e-joystick.md` registra a correção de rumo: um item principal em foco — rolamentos + manutenção — e os demais como módulos adicionais acionáveis por configuração. O review também esclarece que joystick é HMI opcional e só controla fisicamente o que tiver atuador, driver, feedback, limite e permissivo definidos.

O review foi ampliado com matriz normativa inicial — NR-01, NR-06, NR-09, NR-10, NR-11, NR-12, NR-15, NR-17, NR-23, NR-25, NR-26, ISO 12100, ISO 13849, ISO 13850, ISO 14119, ISO 14120, ISO 13857, IEC 60204-1, NBR 5410, ISO 20816 e ISO 13373 — e com a definição de MVP do núcleo sem exigir todos os equipamentos/módulos presentes.

## Medição e riscos

`07-medicao-e-riscos/` contém ficha de medição das peças reais, inventário inicial de riscos com 35 itens, CSV de medição para preencher e CSV de riscos prioritários para acompanhar ação, responsável, prazo, risco residual e evidência de teste.

### `07-medicao-e-riscos/`

- ficha de medição das peças reais;
- inventário inicial de riscos;
- CSVs preenchíveis.

### `08-melhorias-completas/` *(atualização 2026-12-19)*

Pacote de melhorias para defensabilidade e confiabilidade:

1. Matriz de riscos quantificada (RPN) + plano de ação e riscos bloqueantes.
2. Checklist go/no-go NR-12 antes de energizar.
3. Protocolo experimental MVP 0.1 → 0.2 → v1.0 (linha de base, cartuchos, diagnóstico cego).
4. Memorial de frequências características do 6305 (BPFO/BPFI/BSF/FTF).
5. Ficha de medição metrológica ampliada.
6. **Instrumentação ESP32 vs Phyphox** — repositórios open-source, arquitetura híbrida e roadmap de transferência para sensores dedicados (maior confiabilidade).
7. Esqueleto de firmware ESP32 (estados seguros, FFT, registro).
8. Interfaces dos módulos opcionais (ECU, duto, joystick, Antminer, aplauso).

**Comece as melhorias por:** `08-melhorias-completas/00-INDICE-MELHORIAS.md`
