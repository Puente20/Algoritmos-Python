def fbisiesto(vanio):
  vresto400=vanio%400
  vresto100=vanio%100
  vresto4=vanio%4
  if vresto400==0:
    vdiafeb=29
  if vresto4==0 and vresto100!=0:
    vdiafeb=29
  else:
    vdiafeb=28
  print('Número de días de febrero:',vdiafeb)
  return vdiafeb