import pandas as pd


dados = {
    "Aluno": ["Lucas", "Ana", "João", "Maria"],
    "Nota": [8.5, 9.0, 6.5, 7.5],
    "Faltas": [2, 0, 5, 3]
}

df = pd.DataFrame(dados)


print("Tabela de alunos:")
print(df)

media = df["Nota"].mean()
print("\nMédia das notas:", media)


df["Situação"] = df["Nota"].apply(
    lambda x: "Aprovado" if x >= 7 else "Reprovado"
)


aprovados = df[df["Situação"] == "Aprovado"]


df_ordenado = df.sort_values(by="Nota", ascending=False)

print("\nAlunos aprovados:")
print(aprovados)

print("\nTabela ordenada por nota:")
print(df_ordenado) 


