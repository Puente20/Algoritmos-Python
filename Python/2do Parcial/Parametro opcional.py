def fsaludo(pfo=''):
    if pfo=='':
        vauxi='Hola'
    else:
        vauxi='Hola '+pfo
    return vauxi
#Prg ppal
vnombre=input('¿Quien sos?:')
print(fsaludo(vnombre))
print(fsaludo())
    