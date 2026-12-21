# Roteiro de apresentação e defesa do núcleo (S6, 2026-12-20)

Projeto somente conceito: sem hardware e sem ensaio. Todo número vem de folha de dados, de cálculo declarado ou de simulação sintética. Fontes completas em `../../FONTES-E-ATRIBUICOES.md`.

## Roteiro (8 blocos)
1. **Escopo.** Bancada didática de rolamentos e manutenção preditiva, pensada com peças reaproveitadas. É um conceito; a página é uma simulação. Núcleo: rolamento 6305, vibração e diagnóstico. Dizer logo que nada foi medido em hardware.
2. **Ideia.** Estudar defeitos de rolamento (pista externa, pista interna, esfera) e desalinhamento pela vibração, com instrumentação barata (ESP32 e acelerômetro) e como o diagnóstico mudaria com a taxa de amostragem e o método.
3. **Núcleo e módulos opcionais.** Núcleo: eixo, rolamentos, sensor, ESP32, análise. Opcionais, fora do núcleo: ECU, ventoinha, controladora Antminer e controle de videogame (`00-premissas-modo-conceito.md`).
4. **Frequências características dependem do modelo.** A 60 rpm, NTN-SNR 6305ZZ: BPFO 2,574, BPFI 4,426, giro da esfera 1,758 e FTF 0,368 Hz (ficha da SNR). NTN-SNR 6305N: 2,542, 4,458, 1,690 e 0,363. NSK 6305: 8 esferas e bola de 10,319 mm; o diâmetro primitivo de 43,5 mm é estimativa, então os fatores são calculados, não publicados. Mensagem: confirmar o fabricante e o modelo antes de procurar picos.
5. **Simulação sintética (S2 e S3).** Método: ruído branco, 1x e 2x da rotação e impulsos de defeito que excitam uma ressonância de 3 kHz (hipótese). Com intervalo de confiança de 95%: o espectro bruto a 1 kHz, com defeito forte, acerta 69% a 600 rpm, 92% a 1.200 rpm e 98% a 1.800 rpm; com defeito fraco, 52% a 71%. A 600 rpm e severidade 5, detecta só 21% dos defeitos de pista externa (IC 14 a 30%). O envelope a 10 kHz acerta 99,8% a 100%, resultado otimista por construção (ressonância conhecida, ruído branco). Ressonância acima de cerca de 4 kHz não foi detectada de forma confiável; taxas maiores não foram testadas.
6. **Sensores (S5).** MPU-6050: banda de 260 Hz, taxa de saída de 1 kHz, em fim de linha segundo a TDK. ADXL345: taxa de saída até 3,2 kHz, banda de 1,6 kHz. IIS3DWB: banda de 6 kHz, taxa de 26,667 kHz. Recomendação conceitual: ADXL345 para o núcleo; IIS3DWB para análise de envelope. Celular: nenhuma taxa assumida.
7. **Plano estatístico.** Pelo menos 100 ensaios por classe e condição; com zero erros em 100, o limite superior do erro é de cerca de 3,7%. Aceite sugerido: detecção com limite inferior do IC maior ou igual a 90% e falso alarme com limite superior menor ou igual a 10% (escolhas do autor, sem fonte normativa). Relatar a matriz de confusão completa.
8. **Limites e próximos passos.** Parâmetros da simulação são hipóteses sem fonte; sensores idealizados; um defeito por vez; texto das normas não consultado. Se um dia houver hardware: registrar fabricante e sufixo do rolamento, repetir a análise com a geometria real e seguir o protocolo da `03-protocolo-experimental-mvp.md` com 100 ensaios por classe.

## Perguntas prováveis
- **Funciona na prática?** Não foi testado. O resultado é lógica de conceito e simulação com premissas declaradas.
- **Por que 1 kHz não basta?** Basta para defeito severo e rotação moderada ou alta; falha em defeito fraco e rotação baixa (S2 e S3). O MPU-6050 tem banda de 260 Hz, e 2 x BPFI a 1.800 rpm (265,6 Hz) já a ultrapassa.
- **De onde vêm os números do rolamento?** Das fichas da NTN-SNR e da NSK, citadas em `../../FONTES-E-ATRIBUICOES.md`; a variante NSK usa diâmetro primitivo estimado.
- **O que é premissa e o que é dado?** Dado: valores de folha de dados e fatores publicados. Premissa: ressonância, amortecimento, ruído, escala de severidade, critérios de aceite.
- **E a segurança da bancada?** A matriz de riscos e o checklist NR-12 são modelos de projeto, sem declaração de conformidade; o texto das normas não foi consultado (`09-referencias.md`).
