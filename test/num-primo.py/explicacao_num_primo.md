# Explicação da Função `eh_primo()`

## O que é um número primo?

Um **número primo** é um número natural maior que 1 que possui exatamente dois divisores distintos: 1 e ele mesmo. Por exemplo:
- **2, 3, 5, 7, 11, 13** são primos
- **4, 6, 8, 9, 10** não são primos (têm mais divisores)

---

## Análise da Função

```python
def eh_primo(numero):
    """
    Verifica se um número é primo.
    
    Args:
        numero: Um número inteiro a ser verificado
        
    Returns:
        True se o número é primo, False caso contrário
    """
```

A função `eh_primo()` recebe um número como parâmetro e retorna:
- **True** → se o número é primo
- **False** → se o número não é primo

---

## Passo a Passo do Código

### 1️⃣ Verificação de Números Menores ou Iguais a 1

```python
if numero <= 1:
    return False
```

- Números menores ou iguais a 1 **nunca são primos** por definição
- Retorna `False` imediatamente

### 2️⃣ Verificação do Número 2

```python
if numero == 2:
    return True
```

- O número **2 é o único número primo par**
- Como é um caso especial, retornamos `True` logo

### 3️⃣ Verificação de Números Pares

```python
if numero % 2 == 0:
    return False
```

- Se o número é divisível por 2 (resto = 0), ele é par
- **Todo número par > 2 não é primo**
- Retorna `False` imediatamente

### 4️⃣ Verificação de Divisores Ímpares

```python
for i in range(3, int(numero ** 0.5) + 1, 2):
    if numero % i == 0:
        return False

return True
```

**Por que até a raiz quadrada?**

Se um número $n$ tem um divisor maior que $\sqrt{n}$, ele também tem um divisor menor que $\sqrt{n}$. Portanto, basta verificar até $\sqrt{n}$.

**Exemplo:** Para verificar se 49 é primo:
- $\sqrt{49} = 7$
- Verificamos: 3, 5, 7
- 49 ÷ 7 = 7 (divisível!) → não é primo

**Detalhes do loop:**
- `range(3, int(numero ** 0.5) + 1, 2)` → começa em 3, vai até a raiz quadrada, pulando de 2 em 2 (números ímpares)
- Se encontrar um divisor, retorna `False`
- Se passar por todos sem encontrar divisor, retorna `True`

---

## Exemplos de Execução

```python
eh_primo(1)   # False (não é primo por definição)
eh_primo(2)   # True  (único primo par)
eh_primo(3)   # True  (primo)
eh_primo(4)   # False (divisível por 2)
eh_primo(17)  # True  (primo)
eh_primo(20)  # False (divisível por 2)
eh_primo(29)  # True  (primo)
eh_primo(100) # False (divisível por 2)
```

---

## Complexidade

- **Tempo:** $O(\sqrt{n})$ → muito eficiente mesmo para números grandes
- **Espaço:** $O(1)$ → usa apenas variáveis simples

---

## Como Usar

Execute o arquivo Python:

```bash
python num_primos.py
```

Ou importe a função em outro arquivo:

```python
from num_primos import eh_primo

print(eh_primo(7))    # True
print(eh_primo(10))   # False
```
