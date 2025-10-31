temperatura = int(input('Digite a temperatura? (C°)\n'))

if temperatura < 10:
    print(f'Está {temperatura} C°. Leve um casaco, pois está frio! ')
elif temperatura > 20:
    print(f'Está {temperatura} C°. Passe protetor solar, pois está muito calor! ')
else:
    print(f'Está {temperatura} C°. Vá com uma roupa leve, pois o clima está ameno! ')