idades = []
while True:
    idade = float(input("Digite sua idade ou -1 para encerrar:  "))
    if idade == -1:
        break
    if idade >= 18:
        idades.append(idade)
if idades:        
    print(f"As idades informadas foram: {idades} e a média delas foi: {sum(idades)/len(idades):.2f}")          
else:
    print("Não hà maiores de idade!")        