# Simulador de Colonia Inteligente em Marte

Este projeto é uma simulação em modo texto de um sistema de gerenciamento de energia automatizado para uma colônia marciana. O objetivo principal é garantir a sobrevivência da base (mantendo os sistemas vitais ligados) mesmo sob condições climáticas adversas e variações na geração de energia.

## Funcionamento do Sistema

O simulador funciona através de turnos e é estruturado de forma clara em três fases sequenciais para garantir a separação de lógica, dados e decisões:

1. **Fase 1: Geração (Dados/Entrada):** O sistema lê as condições climáticas atuais (vento e sol) e calcula a energia gerada pelos painéis solares e turbinas eólicas (usando um modelo de regressão linear para o vento). Essa energia é somada à bateria da colônia.
2. **Fase 2: Gerenciamento (Regras/Lógica):** O EnergyManager analisa dinamicamente se o consumo total planejado cabe na bateria atual. Utilizando uma lógica de ordenação por prioridades, ele aplica a regra: *Se o consumo for maior que a energia disponível, desliga-se o sistema menos importante por vez até a conta fechar.*
3. **Fase 3: Consumo (Decisão/Saída):** Com o consumo ajustado pelo gerenciador, os sistemas sobreviventes rodam com segurança, debitando a energia da bateria de forma limpa, evitando apagões abruptos.

---

## Exemplo de Entrada e Saída

### Cenário de Entrada:
* **Bateria Inicial:** 8.0 MWh | **Consumo Inicial Planejado:** 55 MWh (Todos os sistemas ligados).
* **Clima do Turno:** Ensolarado | Vento de 7 km/h.
* **Energia Gerada no Turno:** +10 MWh (Solar) e +15 MWh (Eólica). Total na bateria após geração = **33.0 MWh**.

### Saída Gerada no Terminal (Decisão Objetiva):

```text
==================================================
         COLONIA INTELIGENTE - TURNO 3
==================================================
Clima: Ensolarado | Vento: 7 km/h
Bateria Inicial do Turno: 8.0/100 MWh | Reserva: 0.0 MWh
Demanda de Consumo Inicial: 55 MWh
--------------------------------------------------
[FASE 1: GERACAO]
GERADOR SOLAR: +10 de energia solar
GERADOR EOLICO: +15 da energia do vento (velocidade: 7)
Bateria apos carga dos geradores: 33.0 MWh
--------------------------------------------------
[FASE 2: GERENCIAMENTO DE ENERGIA]
-> GERENCIADOR: [CORTE] Desligando preventivamente: SISTEMAS DE ILUMINACAO
-> GERENCIADOR: [CORTE] Desligando preventivamente: GERENCIADOR DE RADIACAO
Consumo ajustado pelo gerenciador: 20 MWh
--------------------------------------------------
[FASE 3: CONSUMO DOS SUBSISTEMAS]
GERENCIADOR DE ATMOSFERA: Ligado
GERENCIADOR DE ATMOSFERA: Consumo de energia: 15
SISTEMAS DE EMERGENCIA: Ligado
SISTEMAS DE EMERGENCIA: Consumo de energia: 5
GERENCIADOR DE RADIACAO: Desligado
SISTEMAS DE ILUMINACAO: Desligado
==================================================
