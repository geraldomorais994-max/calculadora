while True:
    numero_1 = input('digite um numero ')
    numero_2 = input('digite outro numero ')
    operador = input('digite um operador aritmetico ')
    numeros_validos = None
    num_1_float = 0
    num_2_float = 0
    try :
        num_1_float = float(numero_1)
        num_2_float = float(numero_2)
        numeros_vallidos = True

    except:
        numeros_validos = None
        if numeros_validos == None:
            print('voce precisa digitar numeros validos')
            continue
    operadores_permitidos = '+-/*'
    if operador not in operadores_permitidos :
        print('operador invalido')
    if len(operador) > 1:
        print('voce precisa digitar apenas um operador para cada operacao')
        continue
    print('realizando conta  abaixo')

    if operador == '+':
        print(f'{num_1_float} + {num_2_float} =' , num_1_float + num_2_float)

    elif operador == '-':
        print(f'{num_1_float} - {num_2_float} =' , num_1_float - num_2_float)

    
    elif operador == '*':
        print(f'{num_1_float} * {num_2_float} =' , num_1_float * num_2_float)

    elif operador == '/':
        print(f'{num_1_float} / {num_2_float} =' , num_1_float / num_2_float)

    else:
        print("nunca deveria chegar aqui")
    sair = input('quer sair? [S]im').lower().startswith('s')
    if sair is True :
       break 