# Case Novo Ambiente — Automação de tabelas de preço

**Desenvolvedora Nathália Carvalho**

Protótipo do case prático para Analista de IA e Automação de Processos.

## O problema
Tabelas de preço de fornecedores chegam em PDF, com layouts diferentes, e hoje são digitadas e conferidas manualmente.

## A solução proposta
Um fluxo no **n8n** construído pela desenvolvedora: entrada do PDF por e-mail ou pasta, leitura do texto (OCR quando a página é escaneada), IA estruturando produto, variação e preço, validações automáticas e saída em planilha padronizada. A análise humana confere tudo; itens sinalizados recebem atenção redobrada.

## Este protótipo
`prototipo.py` lê uma tabela em PDF com Python e pdfplumber, extrai produto/variação e preço em R$ e gera um CSV com status de conferência.

```bash
pip install pdfplumber
python prototipo.py tabela.pdf precos.csv
```

## Resultado no PDF de exemplo
104 itens extraídos em `precos-extraidos.csv`, com os casos que pedem atenção sinalizados: preço destoando dos vizinhos, correção de edição que vale sobre o impresso, promoção com data, item sem centavos, "sob consulta" e página escaneada que precisa de OCR.

## Ferramentas
Python, pdfplumber, expressões regulares, CSV. No fluxo completo: n8n, OCR, LLM com saída estruturada, planilha e log de conferência.
