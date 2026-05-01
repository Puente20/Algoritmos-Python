def pcalculos(pa,pb):
    vs=pa+pb
    vprom=vs/2
    if pa>pb:
        vmaxi=pa
    else:
        vmaxi=pb
    return vs,vprom,vmaxi
#Prg ppal
va=100
vb=150
vsuma,vpro,vmax=pcalculos(va,vb)
print('Suma:',vsuma)
print('Promedio:',vpro)
print('Mayor:',vmax)