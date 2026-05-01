vn1=int(input('Ingrese número:'))
vn2=int(input('Ingrese número:'))
voper=input('Ingrese operación(s:suma/r:resta/p:producto/c:cociente):')
match voper:
    case 's':
        vresu=vn1+vn2
    case 'r':
        vresu=vn1-vn2
    case 'p':
        vresu=vn1*vn2
    case 'c':
        vresu=vn1/vn2
print('Resultado:',vresu)
        