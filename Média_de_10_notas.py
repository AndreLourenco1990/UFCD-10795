notas = []
soma = 0

for i in range(10):
    nota = float(input(f"Nota do aluno {i+1}: "))
    notas.append(nota)
    soma += nota

media = soma / 10
contador = 0

for nota in notas:
    if nota >= media:
        contador += 1

print("Média:", media)
print("Alunos com nota igual ou acima da média:", contador)