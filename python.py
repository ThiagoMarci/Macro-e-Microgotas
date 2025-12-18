while True:
    volume = int(input('Volume da solução em mL: '))

    tempo = int(input('Tempo de infusão em HORAS: '))
    tempo_min = tempo * 60

    tipo = int(input('''Tipo de equipo (Fator de gotejamento):

[1] Macrogotas -> 20 gotas = 1 mL
[2] Microgotas -> 60 gotas = 1 mL

Escolha a opção 1 ou 2: '''))

    if tipo == 1:
        fator = 20
    elif tipo == 2:
        fator = 60
    else:
        print('Opção inválida! Tente novamente.\n')
        continue  

    gotas_min = (volume * fator) / tempo_min

    print(f'\nGotejamento: {gotas_min:.0f} gotas por minuto\n')

    sair = input('Deseja fazer outro cálculo? [S/N]: ').strip().upper()
    if sair == 'N':
        break
