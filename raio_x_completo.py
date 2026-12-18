from pathlib import Path

pasta_projeto = Path(__file__).parent
dados_teste = pasta_projeto / 'dados_teste'
pasta_organizada = pasta_projeto

def verificacao_int(msg, minimo=0):
    while True:
        valor = input(msg).strip()
        try:
            numero = int(valor)
        except ValueError:
            print(f"Valor inválido: {valor}. Por favor, verifique o valor inserido e tente novamente.")
            continue
        if numero < minimo:
            print(f"O valor precisa ser pelo menos {minimo}.")
            continue
        return numero

if __name__ == '__main__':
    tipo_organizacao = verificacao_int("Deseja organizar os arquivos por extensão(1), tamanho(2) ou os dois(3)? ")
    if tipo_organizacao == 1:
        from raio_x_extensao import categorizar_por_extensao
        categorizar_por_extensao(dados_teste, pasta_organizada)

    elif tipo_organizacao == 2:
        from raio_x_tamanho import categorizar_por_tamanho
        print("Um KiloByte (KB) é igual a 1024 bytes e um MegaByte (MB) é igual a 1024 KB.")
        pequeno = verificacao_int("Digite o tamanho máximo para arquivos pequenos (em KiloBytes): ")
        # médio precisa ser maior que pequeno, senão nenhum arquivo cai em "medio"
        medio = verificacao_int("Digite o tamanho máximo para arquivos médios (em KiloBytes): ", pequeno + 1)
        categorizar_por_tamanho(dados_teste, pasta_organizada, pequeno, medio)

    elif tipo_organizacao == 3:
        from raio_x_extensao import categorizar_por_extensao
        from raio_x_tamanho import categorizar_por_tamanho
        print("Um KiloByte (KB) é igual a 1024 bytes e um MegaByte (MB) é igual a 1024 KB.")
        pequeno = verificacao_int("Digite o tamanho máximo para arquivos pequenos (em KiloBytes): ")
        medio = verificacao_int("Digite o tamanho máximo para arquivos médios (em KiloBytes): ", pequeno + 1)
        categorizar_por_extensao(dados_teste, pasta_organizada)
        categorizar_por_tamanho(dados_teste, pasta_organizada, pequeno, medio)

    else:
        print(f"Opção inválida: {tipo_organizacao}. Escolha 1, 2 ou 3.")
