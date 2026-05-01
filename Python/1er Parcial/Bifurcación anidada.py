vna=0.0
vnb=0.0
vnc=0.0
vna=float(input('Primer número:'))
vnb=float(input('Segundo número:'))
vnc=float(input('Tercer número:'))
if vna>vnb:
    if vna>vnc:
        print('Mayor:',vna)
    else:
        print('Mayor:',vnc)
else:
    if vnb>vnc:
        print('Mayor:',vnb)
    else:
        print('Mayor:',vnc)