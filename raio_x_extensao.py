import shutil


def categorizar_por_extensao(pasta_dados, origem):
    if pasta_dados.exists() and pasta_dados.is_dir():
        pasta_organizada = origem / 'pasta_organizada_por_extensao'
        arquivos_por_extensao = {}
        
        shutil.rmtree(pasta_organizada, ignore_errors=True)
        pasta_organizada.mkdir(exist_ok=True)

        for arq in list(pasta_dados.rglob("*")):
            if arq.is_file():
                extensao = arq.suffix.lower()
                if extensao == '':
                    extensao = 'sem_extensao'

                if extensao not in arquivos_por_extensao:
                    arquivos_por_extensao[extensao] = []

                pasta_extensao = pasta_organizada / extensao.lstrip('.')
                pasta_extensao.mkdir(exist_ok=True)

                destino = pasta_extensao / arq.name
                contador = 1
                while destino.exists():
                    destino = pasta_extensao / f"{arq.stem}_{contador}{arq.suffix}"
                    contador += 1

                shutil.copy2(arq, destino)
                arquivos_por_extensao[extensao].append(destino.name)

        if not arquivos_por_extensao:
            print(f"Nenhum arquivo encontrado em {pasta_dados}")

        for extensao, arquivos in arquivos_por_extensao.items():
            print(f"{extensao}: {arquivos}")
    else:
        print(f"Pasta não encontrada: {pasta_dados}")