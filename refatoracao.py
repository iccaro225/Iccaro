def calcular_estatisticas(numeros):
    """
    Calcula estatísticas básicas de uma lista de números.

    Args:
        numeros: Lista de números (int ou float)

    Returns:
        Tupla com (soma_total, media, maior_valor, menor_valor)
        Se a lista estiver vazia, retorna (0, 0, None, None)
    """
    if not numeros:
        return 0, 0, None, None

    # Calcula a soma total usando função built-in
    soma_total = sum(numeros)

    # Calcula a média
    media = soma_total / len(numeros)

    # Encontra o maior e menor valores usando funções built-in
    maior_valor = max(numeros)
    menor_valor = min(numeros)

    return soma_total, media, maior_valor, menor_valor


# Exemplo de uso
lista_numeros = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]

# Chama a função e desempacota os resultados
soma, media, maior, menor = calcular_estatisticas(lista_numeros)

# Exibe os resultados de forma clara
print(f"Soma total: {soma}")
print(f"Média: {media:.2f}")
print(f"Maior valor: {maior}")
print(f"Menor valor: {menor}")

# Teste com lista vazia
print("\nTeste com lista vazia:")
soma_vazia, media_vazia, maior_vazio, menor_vazio = calcular_estatisticas([])
print(f"Soma: {soma_vazia}, Média: {media_vazia}, Maior: {maior_vazio}, Menor: {menor_vazio}")