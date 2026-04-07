# ScanNF

##  Descrição
Este script realiza a conciliação automatizada de Notas Fiscais entre duas abas de um mesmo arquivo Excel. Ele compara uma lista de conferência contra uma base de referência e identifica registros ausentes de forma rápida e precisa.

---

## ⚙️ Funcionalidades
* **Busca por Posição (Índice):** Localiza colunas pela ordem (ex: Coluna A = 0, Coluna B = 1), evitando erros se o nome do cabeçalho mudar.
* **Tratamento de Dados:** Converte automaticamente números em texto e remove espaços extras, eliminando erros comuns de formatação do Excel.
* **Relatório Automático:** Gera um novo arquivo com uma coluna de status indicando se a nota foi encontrada ou não.
