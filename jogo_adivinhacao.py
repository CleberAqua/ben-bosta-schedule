import random 
numero_secreto = random.randint(1,1000)
palpite = (int(input('digite seu numero :')))
if palpite == numero_secreto :
    print('voce acertou')
else :
    print("voce errou")