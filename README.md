# Controle de Drone 🛸

Controle do **seu próprio drone** pelo computador, pelo SDK oficial.
Suporta DJI Tello (UDP) e tem simulador pra treinar sem drone.
Para modelos MAVLink (ArduPilot/PX4), use pymavlink.

```bash
python3 controle_drone.py --simulador
python3 controle_drone.py --tello
python3 controle_drone.py --teste
```

## Frota: todos os seus drones de uma vez 🛸

`frota_drones.py` comanda a sua frota inteira pelo computador:
decolam juntos, entram em formação e pousam juntos.

```bash
python3 frota_drones.py
python3 frota_drones.py --teste
```

Teste de prova da frota: **4/4** (3 drones, decolam juntos,
formação, pousam juntos).

## 🎓 Aberto para estudantes e universidades
Use em aula, trabalhos e pesquisas — licença MIT, só manter o crédito.
