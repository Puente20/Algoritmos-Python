vfecha=''
vturno=''
vtone=0.0
atm=0.0
att=0.0
atm=0
att=0
vtone=float(input('Toneladas:'))
while vtone!=-9999:
    vfecha=input('Fecha:')
    vturno=input('Turno:')
    if vturno=='M':
        atm=atm+vtone
    else:
        att=att+vtone
    vtone=float(input('Toneladas:'))
print('Total de toneladas del TT:',att)
print('Total de toneladas del TM:',atm)

