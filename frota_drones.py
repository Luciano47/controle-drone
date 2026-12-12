#!/usr/bin/env python3
"""Frota: controla TODOS os SEUS drones de uma vez (simulador + base Tello)."""
import sys
class Drone:
    def __init__(self,nome): self.nome=nome; self.voando=False; self.altura=0
    def comando(self,c):
        if c=='takeoff': self.voando=True; self.altura=1.0
        elif c=='land': self.voando=False; self.altura=0
        elif c=='up' and self.voando: self.altura+=0.5
        return f"{self.nome}: {c} voando={self.voando} altura={self.altura}m"
class Frota:
    def __init__(self,nomes): self.drones=[Drone(n) for n in nomes]
    def todos(self,c): return [d.comando(c) for d in self.drones]
    def formacao(self): return [f"{d.nome} posicao {i+1}" for i,d in enumerate(self.drones)]
def teste():
    f=Frota(['Drone 1','Drone 2','Drone 3'])
    checks=[('3 drones',len(f.drones)==3),
            ('decolam juntos',all('voando=True' in r for r in f.todos('takeoff'))),
            ('formacao',len(f.formacao())==3),
            ('pousam juntos',all('voando=False' in r for r in f.todos('land')))]
    for n,ok in checks: print(('ok - ' if ok else 'FALHOU - ')+n)
    print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
    return 0 if all(o for _,o in checks) else 1
if __name__=='__main__':
    if '--teste' in sys.argv: sys.exit(teste())
    f=Frota(['Drone 1','Drone 2','Drone 3'])
    for r in f.todos('takeoff')+f.formacao()+f.todos('land'): print(r)
