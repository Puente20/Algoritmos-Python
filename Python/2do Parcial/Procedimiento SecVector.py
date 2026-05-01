def SecVector(pVectorFra):
    vcp=[0]*elementos
    vcv=[0]*elementos
    for e in range(0,elementos):
        cp=0
        vauxifra=pVectorFra[e]
        vlargo=len(vauxifra)
        for i in range(0,vlargo):
            if vauxifra[i]==' ':
                cp+=1  
        cp+=1
        vcp[e]=cp    
    for e in range(0,elementos):
        vauxifra=pVectorFra[e]
        vlargo=len(vauxifra)
        cv=0
        for i in range(0,vlargo):
            match vauxifra[i]:
                case'A'|'a':
                    cv+=1
                case'E'|'e':
                    cv+=1
                case 'I'|'i':
                    cv+=1
                case 'O'|'o':
                    cv+=1
                case 'U'|'u':
                    cv+=1
        vcv[e]=cv
    return vcp,vcv
#PRG PPAL
elementos=5
v=['']*elementos
for e in range(0,elementos):
    vfrase=input('Ingrese frase:')
    v[e]=vfrase
vecp,vecv=SecVector(v)
print(vecp)
print(vecv)

                
        
            
        
        