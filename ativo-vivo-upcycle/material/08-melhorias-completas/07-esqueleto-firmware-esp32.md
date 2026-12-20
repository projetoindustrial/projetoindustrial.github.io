# Esqueleto de firmware ESP32 — núcleo seguro + vibração

> **Modo conceito (2026-12-20):** o projeto é somente conceito; não há hardware nem ensaio previsto. Este documento descreve como seria feito, não é tarefa em andamento. Ver `10-modo-conceito/00-premissas-modo-conceito.md`.

**Objetivo:** estrutura mínima para MVP 0.1/0.2 com estados seguros, telemetria, FFT e registro.  
**Não é código de produção completo** — é o mapa de módulos e responsabilidades para implementar sobre Arduino ou ESP-IDF.

---

## 1. Princípios

1. **Segurança em hardware primeiro** — E-stop e seccionadora não dependem do firmware.
2. Firmware **supervisiona** (limites, alarmes, registro); não substitui dispositivos de segurança.
3. Todo ensaio tem `ensaio_id`, metadados e versão de firmware gravados.
4. Canal de vibração principal = acelerômetro dedicado; Phyphox é auxiliar (via BLE opcional).

---

## 2. Estados da máquina de estados

```
IDLE → ARMED → RUNNING → FAULT
         ↑        │         │
         └────────┴─────────┘
              (reset manual)
```

| Estado | Condições | Ações permitidas |
|---|---|---|
| IDLE | Após boot ou reset | Configurar rpm/carga alvo; não comanda motor |
| ARMED | Checklist lógico OK (sensores vivos, limites definidos) | Aguarda comando de start local |
| RUNNING | Motor habilitado; amostragem ativa | Monitora limites; registra; pode ir a FAULT |
| FAULT | Limite excedido, sensor morto, E-stop detectado | Corta habilitação; exige reset manual |

**Transições críticas**
- Qualquer falha de sensor de segurança ou perda de heartbeat → FAULT.
- Start só a partir de ARMED e com permissivo local (botão físico ideal).

---

## 3. Módulos de software

```
main
├── safety          # permissivos, watchdog, detecção E-stop (entrada digital)
├── motion          # comando de habilitação, leitura de rpm, limite de velocidade
├── sensors
│   ├── imu         # MPU6050/ADXL345 — amostragem periódica
│   ├── tach        # Hall/encoder
│   ├── temp        # DS18B20 / NTC
│   └── current     # ACS712 / INA
├── dsp             # janela, FFT (esp-dsp ou KISS_FFT), RMS, picos
├── features        # 1x, 2x, energia em bandas BPFO/BPFI
├── logger          # SD/flash + serial; metadados do ensaio
├── comms           # Serial, MQTT opcional, phyphox BLE opcional
└── hmi             # LEDs, display OLED opcional, botões
```

---

## 4. Configuração recomendada (constantes)

```c
#define SAMPLE_RATE_HZ      1000
#define FFT_SIZE            1024
#define WINDOW_TYPE         HANN
#define RPM_LIMIT           1800      // ajustar ao motor/guarda real
#define TEMP_LIMIT_C        70
#define IMU_ADDR            0x68
#define ENSAIO_META_VERSION 1
```

Calcular bins de interesse a partir de \( f_r \) e do memorial do 6305.

---

## 5. Loop de aquisição (conceitual)

```
a cada 1/SAMPLE_RATE:
  ler IMU (x,y,z)
  empilhar em buffer circular

quando buffer >= FFT_SIZE:
  aplicar janela
  calcular FFT
  extrair RMS, pico, bins 1x/2x/BPFO/BPFI
  publicar features
  se RUNNING: gravar linha de log
```

Preferir DMA/I2S ou interrupção de data-ready do IMU para jitter baixo (ver projetos TinyML Vibration Guard / Stick-CPlus).

---

## 6. Registro mínimo (CSV)

```
ts_ms, ensaio_id, state, rpm, rms_x, rms_y, rms_z, peak_x,
bin_1x, bin_2x, bin_bpfo, bin_bpfi, temp_c, current_a, fault_code
```

Cabeçalho do arquivo inclui: `firmware_git`, `sensor_set`, `cartucho_id`, `condicao`, `rpm_alvo`.

---

## 7. Bibliotecas sugeridas

| Função | Opção A (Arduino) | Opção B (ESP-IDF) |
|---|---|---|
| FFT | KISS_FFT / arduinoFFT | esp-dsp |
| IMU | Adafruit MPU6050 / SparkFun | driver I2C próprio |
| BLE Phyphox | phyphox-arduino | porta manual GATT |
| FS | SD / LittleFS | LittleFS / FatFS |
| MQTT | PubSubClient | esp-mqtt |

---

## 8. Testes de aceite do firmware

| # | Teste | Resultado esperado |
|---|---|---|
| F1 | Boot sem sensores | FAULT ou IDLE com alarme claro |
| F2 | E-stop durante RUNNING | vai a FAULT; habilitação cortada |
| F3 | rpm > limite | FAULT ou redução; nunca ignora |
| F4 | 30 s de aquisição estável | arquivo CSV com metadados e N linhas coerentes |
| F5 | Comparação com gerador de sinal conhecido | pico FFT na frequência correta ±1 bin |

---

## 9. Relação com o playbook

O firmware **não decide sozinho** “trocar rolamento”. Ele:
- calcula features;
- compara com limiares de linha de base (configuráveis);
- levanta flags (`SUSPEITA_1X`, `SUSPEITA_BPFO`, …);
- o **playbook humano** (ou regras transparentes no dashboard) fecha a decisão.

Isso evita que software sem PL/SIL assuma função de segurança ou de diagnóstico final sem rastreabilidade.

**Referências:** ver `09-referencias.md` (normas, folhas de dados e repositórios citados nesta pasta).
