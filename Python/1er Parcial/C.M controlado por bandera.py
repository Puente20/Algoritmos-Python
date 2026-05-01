vrnohorno=0
vbandera=bool
vtp=a1=a2=a3=0
a1=a2=a3=0
vbandera=True
vnrohorno=int(input('Ingrese número de horno:'))
vbandera=vnrohorno!=-1
while vbandera==True:
    vtp=float(input('Toneladas:'))
    match vnrohorno:
        case 1:
            a1=a1+vtp
        case 2:
            a2=a2+vtp
        case 3:
            a3=a3+vtp
    vnrohorno=int(input('Ingrese número de horno:'))
    vbandera=vnrohorno!=-1
print(a1)
print(a2)
print(a3)