vfrase=input('Ingrese frase:')
vlargo=len(vfrase)
cv=0
x=0
while x<vlargo:
    vletra=vfrase[x]
    match vletra:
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
    x+=1
print('Cantidad de vocales:',cv) 
        
    