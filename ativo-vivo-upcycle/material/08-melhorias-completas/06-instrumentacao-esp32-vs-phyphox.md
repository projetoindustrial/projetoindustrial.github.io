# Instrumentação: Phyphox vs ESP32 + sensores dedicados

**Objetivo:** aumentar a confiabilidade e a repetibilidade dos ensaios de vibração/FFT, reduzindo dependência das limitações do celular, e aproveitar repositórios open-source maduros.

---

## 1. Por que o Phyphox é útil — e onde ele limita

### Vantagens do Phyphox
- Zero custo de hardware adicional.
- FFT, exportação CSV, experimentos prontos.
- Biblioteca oficial **phyphox-arduino** (BLE) para enviar dados do ESP32 para o app ou usar sensores do celular.
- Ideal para MVP 0.1 e demonstrações rápidas.

### Limitações para ensaio de rolamento
| Aspecto | Problema típico no celular |
|---|---|
| Taxa de amostragem | Muitos aparelhos limitam acelerômetro a ~100 Hz (às vezes até ~200–400 Hz com configurações especiais); insuficiente para BPFI em rpm altos |
| Montagem | Fixação variável (fita, suporte improvisado) → transferência mecânica inconsistente |
| Eixo e orientação | Difícil garantir o mesmo eixo de medição entre ensaios |
| Ruído e faixa | MEMS de consumo; saturação ou baixo SNR em vibrações industriais |
| Sincronismo | Relógio do celular ≠ ESP32/tacômetro sem protocolo explícito |
| Controle experimental | SO do celular pode throttlar sensores em background |

**Conclusão:** Phyphox continua válido como canal de baixo custo e como referência didática, mas **não deve ser o único canal de verdade** para o MVP 0.2 se o objetivo é comparar “qual canal detecta melhor”.

---

## 2. Arquitetura recomendada (híbrida)

```
┌─────────────────────┐     BLE/Wi-Fi      ┌──────────────────┐
│  ESP32 (núcleo)     │◄──────────────────►│  Celular/Phyphox │
│  - MPU6050/ADXL345  │                    │  (canal auxiliar │
│  - FFT onboard      │                    │   + visualização)│
│  - Tacômetro/Hall   │                    └──────────────────┘
│  - Temperatura      │
│  - Corrente         │     Serial/MQTT    ┌──────────────────┐
│  - Estados seguros  │───────────────────►│  PC / dashboard  │
│  - Registro SD/flash│                    │  (pós-processo)  │
└─────────────────────┘                    └──────────────────┘
```

- **Canal principal de vibração:** acelerômetro dedicado no ESP32, amostragem ≥ 1 kHz, FFT local.
- **Canal auxiliar:** Phyphox (comparação e demonstração).
- **Verdade de rotação:** sensor Hall / indutivo / tacômetro lido pelo ESP32.
- **Segurança:** E-stop e seccionadora em hardware; firmware só supervisiona.

---

## 3. Repositórios open-source relevantes

### 3.1 Integração com Phyphox (manter o app)

| Repositório | Licença | O que oferece | Relevância |
|---|---|---|---|
| [phyphox/phyphox-arduino](https://github.com/phyphox/phyphox-arduino) | LGPL-3.0 | Biblioteca BLE oficial: ESP32 envia dados para o Phyphox ou recebe sensores do celular | **Alta** — caminho de menor atrito para visualização |
| [HeiLaut/ble-physics-sensors](https://github.com/HeiLaut/ble-physics-sensors) | (verificar) | Caixas de sensores ESP32 + Phyphox para ensino | Média — ideias de montagem didática |

### 3.2 FFT e análise de vibração no ESP32

| Repositório | Licença | O que oferece | Relevância |
|---|---|---|---|
| [espressif/esp-dsp](https://github.com/espressif/esp-dsp) | Apache-2.0 | Biblioteca DSP oficial Espressif (FFT otimizada para ESP32/S3) | **Alta** — base recomendada em ESP-IDF |
| [meerzafarnoohani/KISS_FFT](https://github.com/meerzafarnoohani/KISS_FFT) | MIT (+ BSD do KISS FFT) | FFT leve para Arduino/ESP32; exemplos de vibração e áudio | **Alta** — fácil em Arduino IDE |
| [fakufaku/esp32-fft](https://github.com/fakufaku/esp32-fft) | MIT | FFT radix-2 single-precision para ESP32 | Média |
| [kosme/arduinoFFT](https://github.com/kosme/arduinoFFT) | GPL | Biblioteca clássica Arduino FFT (muito usada em tutoriais) | Média — popular, mas menos otimizada que esp-dsp |

### 3.3 Projetos completos de vibração / falha em máquinas

| Repositório / projeto | Licença | Hardware | O que oferece | Relevância para o Ativo Vivo |
|---|---|---|---|---|
| [Md-Jakaria-Khalasi/TinyML-Fan-Fault-Detection](https://github.com/Md-Jakaria-Khalasi/TinyML-Fan-Fault-Detection) | MIT | ESP32 + MPU6050 | FFT 256 pts + rede neural int8 on-device; normal vs falha | **Alta** — pipeline completo edge |
| Stick-CPlus Vibration Analyser (Hackaday / vlado83) | MIT | M5StickC Plus (ESP32 + IMU) | Amostragem, FFT 1024, espectrograma, exportação | **Alta** — analisador portátil pronto |
| [IFTAHULYUSRO/MPU6050_VIBRATIONRMS](https://github.com/IFTAHULYUSRO/MPU6050_VIBRATIONRMS) | (verificar) | MPU6050 | RMS de velocidade (mm/s) + pico de frequência; alinhado a ISO 10816 | **Alta** — métrica industrial |
| [felipenwelter/iot-predictive](https://github.com/felipenwelter/iot-predictive) | (verificar) | ESP32 + MPU6050 + MQTT | Monitoramento preditivo com backend Python | Média — arquitetura IoT |
| [nainaiurk/Edge-AI-enabled-Induction-Motor-Fault-Detection-and-Prediction](https://github.com/nainaiurk/Edge-AI-enabled-Induction-Motor-Fault-Detection-and-Prediction) | (verificar) | ESP32-S3 | Vibração + elétrica + TinyML (bearing, imbalance, misalignment) | **Alta** — classes alinhadas ao núcleo |
| [Ramin-RN7/esp32-bearing-fault-detection](https://github.com/Ramin-RN7/esp32-bearing-fault-detection) | (verificar) | ESP32 (áudio) | Detecção acústica de falha de rolamento + protótipo MicroPython | Média — canal microfone |
| Instructables: Analizador de Vibraciones FFT ESP32 | — | ESP32 + MPU6050 + OLED | Diagnóstico 1×/2× (desbalance/desalinhamento) | Média — didático e direto |

### 3.4 Sensores recomendados (baixo custo)

| Sensor | Interface | Faixa típica | Notas |
|---|---|---|---|
| **MPU6050 / MPU6500** | I²C | ±2…16 g | Mais comum nos repos; bom para início |
| **ADXL345** | I²C/SPI | ±2…16 g | Bom controle de taxa; digital |
| **IIS3DWB** (ST) | SPI | até 26,7 kHz | Industrial; mais caro; alto desempenho |
| Knock automotivo | Analógico | — | Já previsto no conceito; condicionar e amostrar no ADC do ESP32 |
| ACS712 / INA219 | Analógico / I²C | corrente | Consumo do motor |
| DS18B20 / termistor | 1-Wire / ADC | temperatura | Cartucho e ambiente |
| Hall / encoder | Digital | rpm | Verdade de rotação |

---

## 4. Roadmap de transferência Phyphox → ESP32

### Etapa A — Conviver (1–2 semanas)
1. Manter Phyphox como canal A.
2. Ligar MPU6050 (ou ADXL345) ao ESP32.
3. Usar **phyphox-arduino** para plotar no celular os dados do acelerômetro dedicado (mesmo app, sensor melhor).
4. Comparar espectros: celular nativo vs MPU6050 via BLE.

### Etapa B — FFT local (MVP 0.2)
1. Integrar **esp-dsp** ou **KISS_FFT**.
2. Amostrar a ≥ 1 kHz; FFT 512/1024; janela Hann.
3. Calcular RMS, picos em 1×/2×/BPFO (usando memorial do 6305).
4. Registrar em flash/SD ou enviar por MQTT/Serial.
5. Phyphox passa a ser canal de validação cruzada, não o principal.

### Etapa C — Classificação (opcional, pós-MVP 0.2)
1. Reutilizar ideias de TinyML-Fan-Fault-Detection ou Edge-AI Induction Motor.
2. Classes: saudável / pista / desbalanceamento / desalinhamento / lubrificação.
3. Treinar com o dataset da própria bancada (verdade independente).
4. Inferência on-device apenas como apoio ao playbook — não como único critério de segurança.

---

## 5. Ganhos esperados de confiabilidade

| Critério | Phyphox só | ESP32 + sensor dedicado |
|---|---|---|
| Taxa de amostragem controlada | Limitada pelo SO | Definida no firmware |
| Montagem repetível | Difícil | Fixação rígida no mancal/cartucho |
| Sincronismo com rpm | Manual | Mesmo MCU lê tacômetro + vibração |
| Metadados automáticos | Parcial | Firmware grava ensaio_id, rpm, temp, versão |
| Comparação multi-eixo | Depende do app | 3 eixos nativos do IMU |
| Independência de marca de celular | Não | Sim |

---

## 6. Recomendação objetiva para o projeto

1. **Não abandonar o Phyphox** — usar como canal auxiliar e ferramenta de ensino.
2. **Adotar imediatamente** ESP32 + MPU6050/ADXL345 + FFT (esp-dsp ou KISS_FFT) como canal principal de vibração.
3. **Usar phyphox-arduino** na transição para visualizar dados dedicados no app.
4. **Priorizar** os repos: esp-dsp, KISS_FFT, TinyML-Fan-Fault-Detection, MPU6050_VIBRATIONRMS e o analisador Stick-CPlus como referências de implementação.
5. Documentar no playbook: “Canal A = ESP32 dedicado; Canal B = Phyphox; decisão só com evidências convergentes”.

Isso torna os testes **mais confiáveis** sem perder a agilidade didática do celular.
