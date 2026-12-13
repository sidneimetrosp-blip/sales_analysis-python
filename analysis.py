import pandas as pd
import matplotlib.pyplot as plt

# =========================
# CARREGAMENTO DOS DADOS
# =========================

df = pd.read_csv("vendas.csv")

df["data"] = pd.to_datetime(df["data"])

df["receita"] = df["quantidade"] * df["preco"]

# =========================
# FATURAMENTO TOTAL
# =========================

faturamento_total = df["receita"].sum()

print("\n===== RELATÓRIO DE VENDAS =====\n")

print(f"Faturamento Total: R$ {faturamento_total:.2f}")

# =========================
# VENDAS POR MÊS
# =========================

df["mes"] = df["data"].dt.to_period("M")

vendas_por_mes = df.groupby("mes")["receita"].sum()

print("\nVendas por mês:\n")

print(vendas_por_mes)

# =========================
# PRODUTOS
# =========================

vendas_produto = df.groupby("produto").agg({
    "quantidade": "sum",
    "receita": "sum"
})

mais_vendido = vendas_produto["quantidade"].idxmax()

maior_receita = vendas_produto["receita"].idxmax()

print("\nProduto mais vendido:")

print(mais_vendido)

print("\nProduto com maior receita:")

print(maior_receita)

# =========================
# GRÁFICO VENDAS POR MÊS
# =========================

vendas_por_mes.index = vendas_por_mes.index.astype(str)

plt.figure(figsize=(8, 5))

vendas_por_mes.plot(kind="bar")

plt.title("Vendas por Mês")

plt.xlabel("Mês")

plt.ylabel("Receita")

plt.tight_layout()

plt.savefig("vendas_por_mes.png")

plt.close()

# =========================
# TOP 5 PRODUTOS
# =========================

top5 = vendas_produto.nlargest(
    5,
    "receita"
)

plt.figure(figsize=(8,5))

plt.bar(
    top5.index,
    top5["receita"]
)

plt.title("Top Produtos por Receita")

plt.xlabel("Produto")

plt.ylabel("Receita")

plt.tight_layout()

plt.savefig("top5_produtos.png")

plt.close()

print("\nGráficos salvos com sucesso!")

print("Arquivo: vendas_por_mes.png")

print("Arquivo: top5_produtos.png")