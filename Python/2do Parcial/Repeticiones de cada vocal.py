ca=0
ce=0
ci=0
co=0
cu=0
cp=0
vfrase=input('Ingrese frase:')
vlargo=len(vfrase)
while x<vlargo:
    vletra=vfrase[x]
    match vletra:
        case'A'|'a':
            ca+=1
        case 'E'|'e':
            ce+=1
        case 'I'|'i':
            ci+=1
        case 'O'|'o':
            co+=1
        case 'U'|'u':
            cu+=1
        case ' ':
            cp+=1
    x=x+1
cp+=1
print(ca,ce,ci,co,cu,cp)