import random
matriz=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
acu=0
for c in range(0,4):
    for f in range(0,4):
        vdato=random.randint(1,10)
        matriz[f][c]=vdato
for x in range(0,4):
    acu=acu+matriz[x][x]
vprome=acu/4
print('Matriz:',matriz)
print('Promedio:',vprome)