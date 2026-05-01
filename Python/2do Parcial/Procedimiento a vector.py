def operaciones(px1,px2):
    vprome=(px1+px2)/2
    if px1>px2:
        vmaxi=px1
    else:
        vmaxi=px2
    vsuma=px1+px2
    return vprome,vmaxi,vsuma
#Prg ppal
vn1=int(input('Número:'))
vn2=int(input('Número:'))
vec=operaciones(vn1,vn2)
print(vec[0])
print(vec[1])
print(vec[2])