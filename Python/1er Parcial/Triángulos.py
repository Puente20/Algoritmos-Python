va=0.0
vb=0.0
vc=0.0
va=float(input('Primer lado:'))
vb=float(input('Segundo lado:'))
vc=float(input('Tercer lado:'))
if va==vb:
    if va==vc:
        print('Equilátero')
    else:
        print('Isosceles')
else:
    if vb==vc:
        print('Isosceles')
    else:
        if va==vb:
            print('Isosceles')
        else:
            print('Escaleno')
    