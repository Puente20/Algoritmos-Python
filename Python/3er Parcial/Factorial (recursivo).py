def ffactorial(pnro):
    if pnro==0:
        vauxif=1
    else:
        vauxif=ffactorial(pnro-1)*pnro
    return vauxif
#PRG PPAL
vn=int(input('Ingrese número:'))
print('Factorial:',ffactorial(vn))