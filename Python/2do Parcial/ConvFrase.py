def ConvFrase(pVectorFra):
    elementos=5
    for c in range(0,elementos):
        vauxifra=pVectorFra[c]
        vauximin=vauxifra.lower()
        pVectorFra[c]=vauximin
    return pVectorFra
#PRG PPAL
elementos=5
v=['']*elementos
for c in range(0,elementos):
    v[c]=input('Ingrese frase:')
v=ConvFrase(v)
print(v)