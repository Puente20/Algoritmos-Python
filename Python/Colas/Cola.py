velementos=5 #Se sacrifica un elemento, en realidad son 4
class Tcola:
    frente=0
    final=0
    datos=['']*velementos
def inicializar(pcola):
    pcola.frente=0
    pcola.final=0
    return
def colavacia(pcola):
    if pcola.frente==pcola.final:
        vauxi=True
    else:
        vauxi=False
    return vauxi
def colallena(pcola):
    vsiguiente=(pcola.final+1)%velementos
    if vsiguiente==pcola.frente:
        vauxi=True
    else:
        vauxi=False
    return vauxi
def meter(pcola,pdato):
    if colallena(pcola)==True:
        print('Dato no ingresado. Cola llena')
    else:
        pcola.datos[pcola.final]=pdato
        pcola.final=(pcola.final+1)%velementos
    return 
def sacar(pcola):
    if pcola.frente==pcola.final:
        print('No hay datos. Cola vacía')
    else:
        vdato=pcola.datos[pcola.frente]
        pcola.frente=(pcola.frente+1)%velementos
        print(vdato)
    return 
#PRG PPAL
cola=Tcola
votro=''
inicializar(cola)
while votro!='N':
    vap=input('Apellido:')
    meter(cola,vap)
    votro=input('¿Ingresar otro?:')
votro=''
while votro!='N':
    sacar(cola)
    votro=input('¿Desea sacar otro?:')