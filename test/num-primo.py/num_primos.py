def eh_primo(numero):
    """
    Verifica se um número é primo.
    
    Args:
        numero: Um número inteiro a ser verificado
        
    Returns:
        True se o número é primo, False caso contrário
    """
    # Números menores ou iguais a 1 não são primos
    if numero <= 1:
        return False
    
    # 2 é o único número primo par
    if numero == 2:
        return True
    
    # Números pares maiores que 2 não são primos
    if numero % 2 == 0:
        return False
    
    # Verifica divisibilidade de 3 até a raiz quadrada do número
    for i in range(3, int(numero ** 0.5) + 1, 2):
        if numero % i == 0:
            return False
    
    return True


# Exemplos de uso
if __name__ == "__main__":
    numeros_teste = [1, 2, 3, 4, 5, 10, 17, 20, 29, 100]
    
    for num in numeros_teste:
        resultado = "primo" if eh_primo(num) else "não primo"
        print(f"{num} é {resultado}")
