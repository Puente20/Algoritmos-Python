def rectangulo(paltura,pbase):
    for e in range(0,pbase):
        print('*',end='')
    print('')
    for e in range(0,paltura-2):
        print('*'+' '*(pbase-2)+'*')
    for e in range(0,pbase):
        if paltura>1:
            print('*',end='')
#PRG PPAl
m=int(input('Ingrese altura:'))
n=int(input('Ingrese base:'))
rectangulo(m,n)
    
        