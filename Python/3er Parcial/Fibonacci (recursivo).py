def ffibonacci(pnro):
    if pnro==1 or pnro==2:
        vauxi=1
    else:
        vauxi=ffibonacci(pnro-1)+ffibonacci(pnro-2)
    return vauxi
#PRG PPAL
vnro=int(input('Ingrese número entero:'))
print('Fibonacci:',ffibonacci(vnro))