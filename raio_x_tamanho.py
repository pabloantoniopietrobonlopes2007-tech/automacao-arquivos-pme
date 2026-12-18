import shutil
from pathlib import Path

KB = 1024
MB = KB * 1024


def categorizar_tamanho(tamanho, pequeno, medio):
    if tamanho <= pequeno:
        return 'pequeno'
    elif tamanho <= medio:
        return 'medio'
    else:
        return 'grande'
'''
pasta_projeto = Path(__file__).parent
dados_teste = pasta_projeto / 'dados_teste'
pasta_organizada = pasta_projeto / 'pasta_organizada_por_tamanho'

if __name__ == '__main__':

    if dados_teste.exists() and dados_teste.is_dir():
        shutil.rmtree(pasta_organizada, ignore_errors=True)
        arquivos_por_tamanho = {'pequeno': [], 'medio': [], 'grande': []}

        for arq in list(dados_teste.rglob("*")):
            if arq.is_file():
                tamanho = arq.stat().st_size
                categoria = categorizar_tamanho(tamanho)

                arquivos_por_tamanho[categoria].append(destino.name)

                pasta_categoria = pasta_organizada / categoria
                pasta_categoria.mkdir(parents=True, exist_ok=True)

                destino = pasta_categoria / arq.name
                contador = 1
                while destino.exists():
                    destino = pasta_categoria / f"{arq.stem}_{contador}{arq.suffix}"
                    contador += 1

                shutil.copy2(arq, destino)

        for categoria, arquivos in arquivos_por_tamanho.items():
            print(f"{categoria}: {arquivos}")

    else:
        print(f"Pasta não encontrada: {dados_teste}")
'''

def categorizar_por_tamanho(pasta_dados, origem, pequeno, medio):
    if pasta_dados.exists() and pasta_dados.is_dir():
        pasta_organizada = origem / 'pasta_organizada_por_tamanho'
        arquivos_por_tamanho = {'pequeno': [], 'medio': [], 'grande': []}

        shutil.rmtree(pasta_organizada, ignore_errors=True)
        pasta_organizada.mkdir(exist_ok=True)
        pasta_categoria_pequeno = pasta_organizada / 'pequeno'
        pasta_categoria_medio = pasta_organizada / 'medio'
        pasta_categoria_grande = pasta_organizada / 'grande'
        pasta_categoria_pequeno.mkdir(parents=True, exist_ok=True)
        pasta_categoria_medio.mkdir(parents=True, exist_ok=True)
        pasta_categoria_grande.mkdir(parents=True, exist_ok=True)

        for arq in list(pasta_dados.rglob("*")):
            if arq.is_file():
                tamanho = arq.stat().st_size
                categoria = categorizar_tamanho(tamanho, pequeno * KB, medio * KB)

                arquivos_por_tamanho[categoria].append(arq.name)

                pasta_categoria = pasta_organizada / categoria

                destino = pasta_categoria / arq.name
                contador = 1
                while destino.exists():
                    destino = pasta_categoria / f"{arq.stem}_{contador}{arq.suffix}"
                    contador += 1

                shutil.copy2(arq, destino)

        for categoria, arquivos in arquivos_por_tamanho.items():
            print(f"{categoria}: {arquivos}")

    else:
        print(f"Pasta não encontrada: {pasta_dados}")