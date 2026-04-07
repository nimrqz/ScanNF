import pandas as pd

caminho_arquivo = r''

aba_verificacao = ''
aba_referencia = ''

pos_col_ref = 0
pos_col_verif = 0

xls = pd.ExcelFile(caminho_arquivo)
df_ref = pd.read_excel(xls, sheet_name=aba_referencia)
df_verif = pd.read_excel(xls, sheet_name=aba_verificacao)

nome_real_ref = df_ref.columns[pos_col_ref]
nome_real_verif = df_verif.columns[pos_col_verif]

print(f"Buscando na aba {aba_referencia} a coluna: {nome_real_ref}")
print(f"Verificando na aba {aba_verificacao} a coluna: {nome_real_verif}")

df_ref[nome_real_ref] = df_ref[nome_real_ref].astype(str).str.strip()
df_verif[nome_real_verif] = df_verif[nome_real_verif].astype(str).str.strip()

notas_referencia_set = set(df_ref[nome_real_ref].unique())

df_verif['Status_Conciliacao'] = df_verif[nome_real_verif].apply(
    lambda x: 'Não Encontrada' if x not in notas_referencia_set else 'OK'
)

df_verif.to_excel('resultado_comparacao.xlsx', index=False)

print("\nProcesso concluído! Resultado salvo em 'resultado_comparacao.xlsx'.")