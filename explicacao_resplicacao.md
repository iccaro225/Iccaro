# Explicação do Código `refatoracao.py`

Este arquivo contém uma função que calcula estatísticas básicas de uma lista de números: soma total, média, maior valor e menor valor.

## Código Completo

```python
def c(l):
    t=0
    for i in range(len(l)):
        t=t+l[i]
    m=t/len(l)
    mx=l[0]
    mn=l[0]
    for i in range(len(l)):
        if l[i]>mx:
            mx=l[i]
        if l[i]<mn:
            mn=l[i]
    return t,m,mx,mn

x=[23,7,45,2,67,12,89,34,56,11]
a,b,c2,d=c(x)
print("total:",a)
print("media:",b)
print("maior:",c2)
print("menor:",d)
```

## Explicação Linha por Linha

### 1. `def c(l):`
- Define uma função chamada `c` que recebe um parâmetro `l` (uma lista de números).
- O nome da função não é descritivo (deveria ser algo como `calcular_estatisticas`), mas funciona.

### 2. `    t=0`
- Inicializa uma variável `t` (total/soma) com o valor 0.
- Esta variável irá armazenar a soma de todos os elementos da lista.

### 3. `    for i in range(len(l)):`
- Inicia um loop que itera sobre os índices da lista `l`.
- `range(len(l))` cria uma sequência de números de 0 até o tamanho da lista - 1.
- `i` será 0, 1, 2, ..., len(l)-1 em cada iteração.

### 4. `        t=t+l[i]`
- Adiciona o valor do elemento na posição `i` da lista à variável `t`.
- `t = t + l[i]` é a forma expandida desta linha.
- Após todas as iterações, `t` conterá a soma de todos os elementos.

### 5. `    m=t/len(l)`
- Calcula a média `m` dividindo a soma total `t` pelo número de elementos `len(l)`.
- Esta é uma média aritmética simples.

### 6. `    mx=l[0]`
- Inicializa `mx` (máximo) com o primeiro elemento da lista `l[0]`.
- Assume que o primeiro elemento é o maior inicialmente.

### 7. `    mn=l[0]`
- Inicializa `mn` (mínimo) com o primeiro elemento da lista `l[0]`.
- Assume que o primeiro elemento é o menor inicialmente.

### 8. `    for i in range(len(l)):`
- Segundo loop que itera novamente sobre todos os índices da lista.
- Este loop encontra o maior e menor valores.

### 9. `        if l[i]>mx:`
- Verifica se o elemento atual `l[i]` é maior que o valor atual de `mx`.

### 10. `            mx=l[i]`
- Se a condição acima for verdadeira, atualiza `mx` com o novo valor maior.

### 11. `        if l[i]<mn:`
- Verifica se o elemento atual `l[i]` é menor que o valor atual de `mn`.

### 12. `            mn=l[i]`
- Se a condição acima for verdadeira, atualiza `mn` com o novo valor menor.

### 13. `    return t,m,mx,mn`
- Retorna uma tupla com quatro valores: soma, média, máximo e mínimo.
- A função termina aqui.

### 14. `x=[23,7,45,2,67,12,89,34,56,11]`
- Define uma lista `x` com 10 números inteiros para teste.

### 15. `a,b,c2,d=c(x)`
- Chama a função `c` passando a lista `x` como argumento.
- Desempacota o retorno da função em quatro variáveis: `a` (soma), `b` (média), `c2` (máximo), `d` (mínimo).
- Nota: `c2` é usado porque `c` já é o nome da função.

### 16. `print("total:",a)`
- Imprime a soma total da lista.

### 17. `print("media:",b)`
- Imprime a média da lista.

### 18. `print("maior:",c2)`
- Imprime o maior valor da lista.

### 19. `print("menor:",d)`
- Imprime o menor valor da lista.

## Exemplo de Execução

Para a lista `x = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]`:

- **Soma (total):** 23+7+45+2+67+12+89+34+56+11 = 346
- **Média:** 346 ÷ 10 = 34.6
- **Maior:** 89
- **Menor:** 2

Saída esperada:
```
total: 346
media: 34.6
maior: 89
menor: 2
```

## Observações

- O código funciona, mas poderia ser otimizado usando funções built-in do Python como `sum()`, `max()`, `min()`.
- A média usa divisão float (`/`), o que é correto em Python 3.
- Os loops poderiam ser combinados em um único para melhor eficiência.
- Nomes de variáveis como `c`, `t`, `m`, `mx`, `mn` não são descritivos - use nomes como `calcular_estatisticas`, `total`, `media`, `maximo`, `minimo`.

## Versão Refatorada (Melhorada)

```python
def calcular_estatisticas(lista):
    if not lista:
        return 0, 0, None, None
    
    total = sum(lista)
    media = total / len(lista)
    maximo = max(lista)
    minimo = min(lista)
    
    return total, media, maximo, minimo

# Exemplo de uso
numeros = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
soma, media, maior, menor = calcular_estatisticas(numeros)

print(f"Total: {soma}")
print(f"Média: {media}")
print(f"Maior: {maior}")
print(f"Menor: {menor}")
```
