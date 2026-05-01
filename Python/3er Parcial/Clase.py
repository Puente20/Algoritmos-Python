class Tpersona:
    apellido=''
    edad=0
    def imprimir():
        print('UTN-Delta')
    def asteriscos():
        for x in range(0,5):
            print('*')
#PRG PPAL
alumno=Tpersona
alumno.apellido=input('Apellido:')
alumno.edad=int(input('Edad:'))
alumno.asteriscos()