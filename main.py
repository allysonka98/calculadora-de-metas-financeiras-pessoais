import json
import os

# Função para calcular o valor mensal necessário para alcançar uma meta financeira
def calcular_valor_mensal(meta, tempo)
    return meta / tempo

# Função para calcular o tempo necessário para alcançar uma meta financeira
def calcular_tempo_necessario(meta, valor_mensal)
    return meta / valor_mensal

# Função para salvar as metas financeiras em um arquivo JSON
def salvar_metas(metas, filename='metas.json')
    with open(filename, 'w') as f
        json.dump(metas, f)

# Função para carregar as metas financeiras de um arquivo JSON
def carregar_metas(filename='metas.json')
    if os.path.exists(filename)
        with open(filename, 'r') as f
            return json.load(f)
    else
        return {}

# Main
def main()
    metas = carregar_metas()
    while True
        print('1. Calcular valor mensal necessário para alcançar uma meta financeira')
        print('2. Calcular tempo necessário para alcançar uma meta financeira')
        print('3. Salvar metas financeiras')
        print('4. Carregar metas financeiras')
        print('5. Sair')
        escolha = input('Escolha uma opção: ')
        if escolha == '1'
            meta = float(input('Digite a meta financeira: '))
            tempo = float(input('Digite o tempo necessário para alcançar a meta: '))
            valor_mensal = calcular_valor_mensal(meta, tempo)
            print(f'O valor mensal necessário para alcançar a meta é: {valor_mensal}')
        elif escolha == '2'
            meta = float(input('Digite a meta financeira: '))
            valor_mensal = float(input('Digite o valor mensal necessário para alcançar a meta: '))
            tempo_necessario = calcular_tempo_necessario(meta, valor_mensal)
            print(f'O tempo necessário para alcançar a meta é: {tempo_necessario} meses')
        elif escolha == '3'
            meta = float(input('Digite a meta financeira: '))
            tempo = float(input('Digite o tempo necessário para alcançar a meta: '))
            metas[meta] = tempo
            salvar_metas(metas)
            print('Metas financeiras salvas com sucesso!')
        elif escolha == '4'
            metas = carregar_metas()
            print('Metas financeiras carregadas com sucesso!')
            print(metas)
        elif escolha == '5'
            break
        else
            print('Opção inválida!')

if __name__ == '__main__'
    main()