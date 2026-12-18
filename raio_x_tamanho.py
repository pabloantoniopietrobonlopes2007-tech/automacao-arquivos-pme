import shutil

KB = 1024


def categorizar_tamanho(tamanho, pequeno, medio):
    if tamanho <= pequeno:
        return 'pequeno'
    elif tamanho <= medio:
        return 'medio'
    else:
        return 'grande'

def categorizar_por_tamanho(pasta_dados, origem, pequeno, medio):
    if pasta_dados.exists() and pasta_dados.is_dir():
        pasta_organizada = origem / 'pasta_organizada_por_tamanho'
        arquivos_por_tamanho = {'pequeno': [], 'medio': [], 'grande': []}

        shutil.rmtree(pasta_organizada, ignore_errors=True)
        for categoria in arquivos_por_tamanho:
            (pasta_organizada / categoria).mkdir(parents=True, exist_ok=True)

        for arq in list(pasta_dados.rglob("*")):
            if arq.is_file():
                tamanho = arq.stat().st_size
                categoria = categorizar_tamanho(tamanho, pequeno * KB, medio * KB)

                pasta_categoria = pasta_organizada / categoria

                destino = pasta_categoria / arq.name
                contador = 1
                while destino.exists():
                    destino = pasta_categoria / f"{arq.stem}_{contador}{arq.suffix}"
                    contador += 1

                shutil.copy2(arq, destino)
                arquivos_por_tamanho[categoria].append(destino.name)

        for categoria, arquivos in arquivos_por_tamanho.items():
            print(f"{categoria}: {arquivos}")

    else:
        print(f"Pasta não encontrada: {pasta_dados}")