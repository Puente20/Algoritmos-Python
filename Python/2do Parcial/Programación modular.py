def carga():
    import random
    v=[0]*100
    for c in range(0,100):
        v[c]=random.randint(1,100)
    return v
def orden(pvector):
    for barrido in range(1,100):
        vultiea=100-barrido
        for ea in range(0,vultiea):
            es=ea+1
            if pvector[ea]>pvector[es]:
                vauxi=pvector[ea]
                pvector[ea]=pvector[es]
                pvector[es]=vauxi
    return pvector
def mostrar(pvector):
    print('Vector ordenado:',pvector)
    return
#PRG PPAL
vec=[0]*100
vec=carga()
vec=orden(vec)
mostrar(vec)
