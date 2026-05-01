def fciclo(pcontador):
    if pcontador<5:
        print('UTN')
        pcontador+=1
        fciclo(pcontador)
    return
#PRG PPAL
c=0
fciclo(c)