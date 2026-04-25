# Diagnóstico e Correção do Código `explicacao_debug.py`

## Código original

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

## Problemas encontrados

### 1. Nome da função e variáveis pouco claros
- `c` e `l` não dizem o que a função faz.
- `t`, `m`, `mx`, `mn` são nomes curtos demais, gerando ambiguidade.

### 2. Falta de tratamento para lista vazia
- O código assume que `l` tem pelo menos um elemento.
- Em uma lista vazia:
  - `t/len(l)` causa `ZeroDivisionError`
  - `l[0]` causa `IndexError`
- Esse é o principal erro funcional do código.

### 3. Retorno confuso e uso de variáveis no chamador
- A função retorna `t, m, mx, mn`, mas o chamador usa `c2` para o terceiro valor.
- Nomes como `a`, `b`, `c2`, `d` não mostram o que representam.

## Causa dos erros

O código funciona apenas para listas não vazias. Quando uma lista vazia é passada, a divisão por `len(l)` e o acesso a `l[0]` quebram o programa.

Além disso, o estilo reduz a legibilidade e aumenta a chance de erro ao manter nomes não descritivos.

## Correção proposta

- Renomear a função para `calcular_estatisticas`
- Usar parâmetros e variáveis descritivos
- Tratar o caso de lista vazia antes de qualquer cálculo
- Usar funções built-in para tornar o código mais claro e eficiente

## Código corrigido

```python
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
```

## Resultado esperado

```text
total: 346
media: 34.6
maior: 89
menor: 2
```

## Nota adicional

Se você quiser testar também o caso de lista vazia, pode chamar a função assim:

```python
soma, media, maior, menor = calcular_estatisticas([])
print(soma, media, maior, menor)
```
