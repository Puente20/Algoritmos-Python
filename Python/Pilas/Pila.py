velementos=10
#Crear clase
class Tpila:
    cima=0
    datos=['']*velementos
#Devolver verdadero si la pila esta vacía
def pilavacia(ppila):
    if ppila.cima==-1:
        vauxi=True
    else:
        vauxi=False
    return vauxi
#Asigno a la cima un valor absurdo (no puede ser 0)
def inicializar(ppila):
    ppila.cima=-1
    return ppila
#Detectar cuando la cima esta en el último elemento del vector
def pilallena(ppila):
    if ppila.cima==velementos-1:
        vauxi=True
    else:
        vauxi=False
    return vauxi
#Meter dato en caso de que no este llena, sino avisar
def meter(ppila,pdato):
    if pilallena(ppila)==True:
        print('Pila llena')
    else:
        ppila.cima=ppila.cima+1
        ppila.datos[ppila.cima]=pdato
    return
#Sacar dato en caso de que no este vacía, sino avisar
def sacar(ppila):
    if pilavacia(ppila)==True:
        print('Pila vacía')
    else:
        vdato=ppila.datos[ppila.cima]
        ppila.cima=ppila.cima-1
        print(vdato)
    return
#PRG PPAL
pila=Tpila
inicializar(pila)
votro=''
while votro!='N':
    vape=input('Apellido:')
    meter(pila,vape)
    votro=input('¿Desea ingresar otro?:')
votro=''
while votro!='N':
    sacar(pila)
    votro=input('¿Desea sacar otro?:')