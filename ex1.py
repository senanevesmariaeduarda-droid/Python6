perguntas = [
    "Qual a capital do Brasil?\nA)Rio de Janeiro\nB)São Paulo\nC)Brasília\n",
    "Quanto é 2+2?\nA)4\nB)3\nC)6\n",
    "Qual a cor do céu?\nA)Roxo\nB)Azul\nC)Verde\n",
    "Quantos dias tem a semana?\nA)8\nB)7\nC)10\n",
    "Quanto é 6+6?\nA)12\nB)8\nC)22\n"
]

respostas = ["C","A","B","B","A"]

total_partida = 0
soma_pontos = 0
melhor_pontuação = 0

jogar = "sim"

while jogar == "sim":
    pontos_partida = 0
    total_partida += 1
    print(f"\nPartida {total_partida}")

    for i in range(5):
        resposta = input(perguntas[i])

    if resposta == respostas[i]:
        print("Acertou!")
        pontos_partida +=1
    else:
        print(f"Errou! Responta correta: {respostas[i]}") 

    print(f"Pontuação da partida: {pontos_partida}/5")

    soma_pontos +=  pontos_partida

    if pontos_partida > melhor_pontuação:
        melhor_pontuação = pontos_partida

    jogar = input("Quer jogar novamente?: ")    

    media = soma_pontos / total_partida

