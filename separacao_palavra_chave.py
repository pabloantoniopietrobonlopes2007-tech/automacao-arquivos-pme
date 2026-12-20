from pathlib import Path
from shutil import copy2, rmtree
import re            # expressões regulares, para buscar palavras inteiras
import unicodedata   # para remover acentos

# Chave = categoria (vira nome de pasta). Valor = lista de palavras-chave.
# Tudo em minúsculas e sem acento. A ordem das chaves é a prioridade.
PALAVRAS_CHAVE = {
    "nota_fiscal": ["nota fiscal", "nota_fiscal", "nf", "nfe", "nf-e", "danfe"],
    "contrato": ["contrato", "aditivo", "acordo", "termo"],
    "boleto": ["boleto", "fatura", "cobranca", "aluguel"],
    "comprovante": ["comprovante", "pix", "recibo", "transferencia", "ted"],
    "extrato": ["extrato", "banco", "saldo"],
    "folha_pagamento": ["folha", "holerite", "contracheque", "salario", "ferias"],
    "rh_documentos": ["curriculo", "cv", "atestado", "admissao", "rescisao"],
    "despesas_financeiro": ["despesa", "despesas", "gasto", "orcamento", "custo"],
    "relatorio": ["relatorio", "balanco", "resumo"],
    "apresentacao": ["apresentacao", "slides"],
    "imagem_marketing": ["logo", "foto", "fachada", "banner"],
    "anotacoes": ["anotacao", "anotacoes", "reuniao", "lista", "leia-me"],
}

CATEGORIA_PADRAO = "nao_identificado"

arquivos_classificados = {
    "nota_fiscal": [],
    "contrato": [],
    "boleto": [],
    "comprovante": [],
    "extrato": [],
    "folha_pagamento": [],
    "rh_documentos": [],
    "despesas_financeiro": [],
    "relatorio": [], 
    "apresentacao": [],
    "imagem_marketing": [],
    "anotacoes": [] ,
    "nao_identificado": []
}

def classificar(nome_arquivo, pasta_destino):
    if pasta_destino.exists() and pasta_destino.is_dir():
        # Remove acentos: "Relatório" vira "Relatorio".
        # NFKD separa a letra do acento (ó → o + ´), e o encode('ascii', 'ignore') joga o acento fora.
        nome_arquivo = unicodedata.normalize('NFKD', nome_arquivo).encode('ascii', 'ignore').decode()
        # Minúsculas, e "_" vira espaço, para "boleto_aluguel" ter palavras separadas como "boleto aluguel"
        nome_arquivo = nome_arquivo.lower().replace('_', ' ')
        for categoria, palavras in PALAVRAS_CHAVE.items():
            # \b marca o começo e o fim de uma palavra, então só casa palavra inteira:
            # "nf" casa com "nf 123", mas não com "conferencia".
            # re.escape protege símbolos da palavra-chave, como o "-" de "nf-e".
            if any(re.search(rf'\b{re.escape(palavra)}\b', nome_arquivo) for palavra in palavras):
                # destino_categoria = pasta_destino / categoria
                # destino_categoria.mkdir(exist_ok=True)
                # copyfile(arquivo, destino_categoria / arquivo.name)
                arquivos_classificados[categoria].append(nome_arquivo)
                return categoria
            
        # Se não encontrou nenhuma palavra-chave, move para a categoria padrão
        arquivos_classificados[CATEGORIA_PADRAO].append(nome_arquivo)
        return CATEGORIA_PADRAO

def categorizar_por_palavra_chave(pasta_dados, origem):
    pasta_organizada = origem / 'pasta_organizada_por_palavra_chave'
    if pasta_dados.exists() and pasta_dados.is_dir():
        # recria do zero a cada execução, para não acumular cópias repetidas (4)
        rmtree(pasta_organizada, ignore_errors=True)
        for arq in pasta_dados.rglob("*"):
            if arq.is_file():
                categoria = classificar(arq.name, pasta_dados)
                # variável nova, para não mudar pasta_organizada a cada arquivo (2)
                pasta_categoria = pasta_organizada / categoria
                # parents=True cria também a pasta principal, se ainda não existir (1)
                pasta_categoria.mkdir(parents=True, exist_ok=True)

                destino = pasta_categoria / arq.name
                contador = 1
                while destino.exists():
                    destino = pasta_categoria / f"{arq.stem}_{contador}{arq.suffix}"
                    contador += 1

                copy2(arq, destino)  # usa o nome sem conflito calculado acima (3)
                print(f"Arquivo {arq.name} classificado como {categoria}")
    else:
        print(f"Pasta não encontrada: {pasta_dados}")


# só roda quando o arquivo é executado direto, não quando é importado
# if __name__ == '__main__':
#     path = Path(__file__).parent
#     categorizar_por_palavra_chave(path / 'dados_teste', path)
