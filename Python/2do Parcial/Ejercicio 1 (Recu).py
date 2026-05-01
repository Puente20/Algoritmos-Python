def vocal(pcadena):
    vlargo=len(pcadena)
    ca=0
    ce=0
    ci=0
    co=0
    cu=0
    for x in range(0,vlargo):
        vletra=pcadena[x]
        match vletra:
            case'A'|'a':
                ca+=1
            case'E'|'e':
                ce+=1
            case 'I'|'i':
                ci+=1
            case'O'|'o':
                co+=1
            case'U'|'u':
                cu+=1
    return ca,ce,ci,co,cu
#PRG PPAL
vfrase=input('Ingrese frase:')
voc=vocal(vfrase)
print(voc)