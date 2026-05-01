vmes=int(input('Ingrese mes:'))
match vmes:
    case 1|2|3|4:
        print('Primer cuatrimestre')
    case 5|6|7|8:
        print('Segundo cuatrimestre')
    case 9|10|11|12:
        print('Tercer cuatrimestre')
    case _else:
        print('Número de mes incorrecto')