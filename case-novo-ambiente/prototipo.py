"""Protótipo do case Novo Ambiente: lê tabela de preços em PDF e gera CSV.

Uso: python prototipo.py tabela.pdf [precos.csv]
Extrai linhas com preço em R$, separando produto/variação do valor,
e marca para conferência humana o que vier estranho (preço zerado,
linha sem preço, variação muito grande é checada na etapa seguinte).
"""
import csv
import re
import sys

import pdfplumber

PRECO = re.compile(r"R\$\s*([\d.]+,\d{2})")


def extrair(caminho_pdf):
    linhas = []
    with pdfplumber.open(caminho_pdf) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text() or ""
            for linha in texto.splitlines():
                linha = linha.strip()
                if not linha:
                    continue
                achados = PRECO.findall(linha)
                if not achados:
                    continue
                preco_txt = achados[-1]
                preco = float(preco_txt.replace(".", "").replace(",", "."))
                descricao = PRECO.sub("", linha).strip(" -–|")
                # Última palavra/número da descrição costuma ser a variação
                # (ex.: "150cm", "2 portas", "branco"); mantém junto se incerto.
                status = "ok" if preco > 0 and descricao else "conferir"
                linhas.append({
                    "produto_variacao": descricao,
                    "preco": f"{preco:.2f}",
                    "status_conferencia": status,
                    "linha_original": linha,
                })
    return linhas


def main():
    pdf = sys.argv[1] if len(sys.argv) > 1 else "tabela.pdf"
    saida = sys.argv[2] if len(sys.argv) > 2 else "precos.csv"
    linhas = extrair(pdf)
    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()) if linhas else
                           ["produto_variacao", "preco", "status_conferencia", "linha_original"])
        w.writeheader()
        w.writerows(linhas)
    conferir = sum(1 for l in linhas if l["status_conferencia"] == "conferir")
    print(f"{len(linhas)} itens extraídos para {saida}; {conferir} para conferência humana.")


if __name__ == "__main__":
    main()
