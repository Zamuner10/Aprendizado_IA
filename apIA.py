import random, os

chances = {'A': 0.3, 'B': 0.5, 'C': 0.7}
jogadas = {'A':[0,0], 'B': [0,0], 'C': [0,0]}

MINIMO = 100
EXPLORACAO = 0.1

arquivo = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Experimento.csv')
if not os.path.exists(arquivo):
    with open(arquivo, 'w') as f:
        f.write('minimo;exploracao;execucoes;media;pior;melhor\n')

def jogar(opc):
    cha = chances[opc]
    numero = random.random()
    if numero < cha:
        return 1
    else:
        return 0
    
def melhor_opc():
    melhor = None
    maior = -1
    for opc in jogadas:
        tentativas = jogadas[opc][0]
        ganhos =    jogadas[opc][1]
        if tentativas < MINIMO:
            media = 1
        else:
            media = ganhos / tentativas
        if media > maior:
            maior = media
            melhor = opc
    return melhor

def treinar():
    for opc in jogadas:
        jogadas[opc] = [0,0]
    vitorias = 0

    for i in range(1000):
        if random.random() < EXPLORACAO:
            opc = random.choice(['A', 'B', 'C'])
        else:
            opc = melhor_opc()
        resultado = jogar(opc)
        jogadas[opc][0] += 1
        jogadas[opc][1] += resultado
        vitorias = vitorias + resultado

    return vitorias

resultados =[]

EXECUCOES = 100
for n in range(EXECUCOES):
    total = treinar()
    resultados.append(total)

media = round(sum(resultados)/ len(resultados), 1)
pior = min(resultados)
melhor = max(resultados)
print()
print(f'Execuções: {EXECUCOES}')
print(f'A média: {media}')
print(f'O pior caso: {pior}')
print(f'O melhor caso: {melhor}\n')
print(f'Mínimo de tentativas por opção: {MINIMO}')

with open(arquivo, 'a') as f:
    f.write(f'{MINIMO};{EXPLORACAO};{EXECUCOES};{media};{pior};{melhor}\n')
