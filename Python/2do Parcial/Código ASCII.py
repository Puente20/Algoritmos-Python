vfrase=input('Ingrese frase:')
cmay=0
vlargo=len(vfrase)
for x in range(0,vlargo):
    vcarac=vfrase[x]
    vcodi=ord(vcarac)
    if vcodi>=65 and vcodi<=90:
        cmay+=1
print('Cantidad de mayusculas:',cmay)