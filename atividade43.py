# Contador de Cliques em um Botão (Simulado)
# Simule um contador que pergunte quantas vezes o botão foi clicado e mostre mensagens como “Clique 1 registrado”, “Clique 2 registrado” até o número informado.

contagem= int(input("quantas vezes o botão foi clicado?"))
for i in range (1, contagem +1):
    print(f"clicle {i} registrado")