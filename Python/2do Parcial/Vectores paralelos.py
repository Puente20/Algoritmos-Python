elementos=3
legajo=[0]*elementos
apellido=['']*elementos
edad=[0]*elementos
sueldo=[0.0]*elementos
for e in range(1,elementos):
    legajo[e]=int(input('Legajo:'))
    apellido[e]=input('Apellido:')
    edad[e]=int(input('Edad:'))
    sueldo[e]=float(input('Sueldo:'))
#Hallar máximo
emax=0
for e in range(1,elementos):
    if edad[e]>edad[emax]:
        emax=e
print('Mayor edad:',edad[emax])
for e in range(1,elementos):
    if edad[e]==edad[emax]:
        print('Legajo de persona de mayor edad:',legajo[e])
        print('Apellido de persona de mayor edad:',apellido[e])
        print('Sueldo de persona de mayor edad:',sueldo[e])

