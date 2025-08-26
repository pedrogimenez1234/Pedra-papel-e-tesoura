import random

opcoes = ["pedra", "papel", "tesoura"]
jogador = input(f"Escolha uma das opções {opcoes}: ")
computador = random.choice(opcoes)

print(f"Voce escolheu {jogador}")
print(f"O computador escolheu {computador}")

if jogador == computador: 
    print("Empate")
elif (jogador == "pedra" and computador == "tesoura") or (jogador == "papel" and computador == "pedra") or (jogador == "tesoura" and computador == "papel"):
    print("Voçê ganhou")
else: 
    print("Voçê perdeu")