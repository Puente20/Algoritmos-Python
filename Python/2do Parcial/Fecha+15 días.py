#Función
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
#Prg ppal
vfechaingre=input('Ingrese fecha(dd/mm/aaaa):')
vanioingre=vfechaingre[6:]
vmesingre=vfechaingre[3:5]
vdiaingre=vfechaingre[:2]
vanioingren=int(vanioingre)
vmesingren=int(vmesingre)
vdiaingren=int(vdiaingre)
vdiacalculo=vdiaingren+15
match vmesingren:
    case 1|3|5|7|8|10|12:
        vultimodia=31
    case 2:
        vultimodia=fbisiesto(vanioingren)
    case 4|6|9|11:
        vultimodia=30
if vdiacalculo>vultimodia:
    vdianew=vdiacalculo-vultimodia
    vmesnew=vmesingren%12+1
    if vmesnew==1:
        vanionew=vanioingren+1
    else:
        vanionew=vanioingren
else:
    vdianew=vdiacalculo
    vmesnew=vmesingren
    vanionew=vanioingren
if vdianew<10:
    vdianewc='0'+str(vdianew)
else:
    vdianew=str(vdianew)
if vmesnew<10:
    vmesnewc='0'+str(vmesnew)
else:
    vmesnewc=str(vmesnew)
vanionewc=str(vanionew)
vfechanew=vdianewc+'/'+vmesnewc+'/'+vanionewc
print('Fecha nueva:',vfechanew)
