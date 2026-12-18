import shutil
from pathlib import Path

'''
# CORREÇÃO 1: dados_teste precisa ser definido antes de ser usado (senão dá NameError)
# Caminhos relativos à pasta do script, para funcionar de qualquer diretório
pasta_projeto = Path(__file__).parent
dados_teste = pasta_projeto / 'dados_teste'
# CORREÇÃO 2: a pasta de destino fica FORA de dados_teste, para o rglob não reencontrar os arquivos movidos
pasta_organizada = pasta_projeto / 'pasta_organizada_por_extensao'

if __name__ == '__main__':

    # SEPARA TODOS OS ARQUIVOS POR EXTENSÃO, INCLUINDO A PASTA RAIZ E SUBPASTAS
    if dados_teste.exists() and dados_teste.is_dir():
        arquivos_por_extensao = {}
        # recria do zero a cada execução, para não acumular cópias repetidas
        shutil.rmtree(pasta_organizada, ignore_errors=True)
        pasta_organizada.mkdir(exist_ok=True)

        # CORREÇÃO 3: list() tira uma "foto" dos arquivos antes de mover.
        # Mover arquivos enquanto o rglob ainda percorre a pasta pode dar resultados estranhos.

        for arq in list(dados_teste.rglob("*")):
            if arq.is_file():
                # CORREÇÃO 4: .strip() não era necessário, o suffix não tem espaços
                extensao = arq.suffix.lower()
                if extensao == '':
                    extensao = 'sem_extensao'

                # CORREÇÃO 5: "in dicionario" já procura nas chaves, não precisa de .keys()
                if extensao not in arquivos_por_extensao:
                    arquivos_por_extensao[extensao] = []

                # CORREÇÃO 6 (o bug principal): antes, esta linha ficava DENTRO do if acima,
                # então só era atualizada na primeira vez que cada extensão aparecia.
                # Agora ela roda para TODO arquivo e sempre aponta para a pasta certa.
                # (E o nome mudou de "estencao" para "extensao".)
                pasta_extensao = pasta_organizada / extensao.lstrip('.')
                pasta_extensao.mkdir(exist_ok=True)

                # CORREÇÃO 7: arquivos com o mesmo nome em subpastas diferentes se sobrescreveriam.
                # Se o destino já existe, colocamos um número no nome: relatorio_1.pdf, relatorio_2.pdf...
                destino = pasta_extensao / arq.name
                contador = 1
                while destino.exists():
                    destino = pasta_extensao / f"{arq.stem}_{contador}{arq.suffix}"
                    contador += 1

                shutil.copy2(arq, destino)
                arquivos_por_extensao[extensao].append(destino.name)

        if not arquivos_por_extensao:
            print(f"Nenhum arquivo encontrado em {dados_teste}")

        for extensao, arquivos in arquivos_por_extensao.items():
            print(f"{extensao}: {arquivos}")
    else:
        print(f"Pasta não encontrada: {dados_teste}")
'''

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