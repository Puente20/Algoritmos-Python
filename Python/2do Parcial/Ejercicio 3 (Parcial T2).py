elementos=100
v=[0]*elementos
for c in range(0,elementos):
    vdni=int(input('Ingrese dni:'))
    v[c]=vdni
for barrido in range(1,elementos):
    vultiea=elementos-barrido
    for ea in range(0,vultiea):
        es=ea+1
        if v[ea]>v[es]:
            vauxi=v[ea]
            v[ea]=v[es]
            v[es]=vauxi
for c in range(0,20):
    print(v[c])

