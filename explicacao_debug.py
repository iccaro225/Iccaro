def calcular_estatisticas(numeros):
    """
    Calcula estatísticas básicas de uma lista de números.

    Args:
        numeros: Lista de valores numéricos

    Returns:
        Tupla com (soma_total, media, maior_valor, menor_valor).
        Se a lista estiver vazia, retorna (0, 0, None, None).
    """
    if not numeros:
        return 0, 0, None, None

    soma_total = sum(numeros)
    media = soma_total / len(numeros)
    maior_valor = max(numeros)
    menor_valor = min(numeros)

    return soma_total, media, maior_valor, menor_valor


x = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]

soma, media, maior, menor = calcular_estatisticas(x)

print("total:", soma)
print("media:", media)
print("maior:", maior)
print("menor:", menor)