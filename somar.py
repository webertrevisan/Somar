import pandas as pd

# Lê o arquivo Excel
arquivo = "e_isso.xlsx"
df = pd.read_excel(arquivo)

# Verifica se a coluna existe
if "total_horas" in df.columns:
    soma_total = df["media_horas_por_dia"].sum()
    print(f"A soma total da coluna 'total_horas' é: {soma_total}")
else:
    print("A coluna 'total_horas' não foi encontrada no arquivo.")
