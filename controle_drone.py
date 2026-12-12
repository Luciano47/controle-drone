#!/usr/bin/env python3
"""Controle do SEU drone pelo computador (uso legitimo, SDK oficial).

Modelos com SDK aberto mais comuns:
- DJI Tello: UDP 8889, comandos de texto (command, takeoff, land...)
- Parrot / outros com MAVLink: pymavlink (ArduPilot/PX4)

Uso: python3 controle_drone.py --simulador
     python3 controle_drone.py --tello
"""
import socket, sys

class DroneSimulado:
    def __init__(self): self.voando=False; self.altura=0; self.bateria=100
    def comando(self,c):
        if c=='takeoff' and not self.voando: self.voando=True; self.altura=1.0
        elif c=='land': self.voando=False; self.altura=0
        elif c=='up' and self.voando: self.altura+=0.5
        elif c=='down' and self.voando: self.altura=max(0.2,self.altura-0.5)
        self.bateria=max(0,self.bateria-1)
        return f"{c}: voando={self.voando} altura={self.altura}m bateria={self.bateria}%"

def tello():
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    s.settimeout(5); destino=('192.168.10.1',8889)
    def envia(c):
        s.sendto(c.encode(),destino)
        try: print(c,'->',s.recvfrom(1024)[0].decode())
        except socket.timeout: print(c,'-> sem resposta (confira o Wi-Fi do Tello)')
    envia('command'); envia('battery?')
    print('Comandos: takeoff, land, up 50, down 50, cw 90, ccw 90, flip l, sair')
    while True:
        c=input('drone> ').strip()
        if c=='sair': break
        if c: envia(c)

def teste():
    d=DroneSimulado()
    checks=[('decola','voando=True' in d.comando('takeoff')),
            ('sobe','altura=1.5' in d.comando('up')),
            ('pousa','voando=False' in d.comando('land'))]
    for n,ok in checks: print(('ok - ' if ok else 'FALHOU - ')+n)
    print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
    return 0 if all(o for _,o in checks) else 1

if __name__=='__main__':
    if '--teste' in sys.argv: sys.exit(teste())
    if '--tello' in sys.argv: tello()
    else:
        d=DroneSimulado()
        for c in ['takeoff','up','up','down','land']: print(d.comando(c))
