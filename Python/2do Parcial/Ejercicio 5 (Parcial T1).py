vfrase=input('Ingrese frase:')
vlargo=len(vfrase)
for x in range(0,vlargo):
    codigo=ord(vfrase[x])
    if 64<codigo<91 or 96<codigo<132:
        match vfrase[x]:
            case 'A'|'a':
                vlargo-=1
            case 'E'|'e':
                vlargo-=1
            case 'I'|'i':
                vlargo-=1
            case 'O'|'o':
                vlargo-=1
            case 'U'|'u':
                vlargo-=1
    else:
        vlargo-=1
print('Cantidad de consonantes:',vlargo)