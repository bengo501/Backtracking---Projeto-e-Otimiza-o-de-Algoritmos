from __future__ import annotations

import sys
from dataclasses import dataclass


@dataclass
class metricas:
    iteracoes: int = 0
    instrucoes: int = 0

    def zerar(self) -> None:
        self.iteracoes = 0
        self.instrucoes = 0


def _ajustar_limite_recursao(n: int) -> None:
    necessario = n + 100
    if sys.getrecursionlimit() < necessario:
        sys.setrecursionlimit(necessario)


def soma_zero_um(conjunto: list[int], m: metricas | None = None) -> list[int] | None:
    """backtracking: primeiro subconjunto não vazio com soma zero. tempo o(2^n), espaço o(n)."""
    _ajustar_limite_recursao(len(conjunto))
    escolhidos: list[int] = []

    def backtrack(indice: int, soma: int) -> bool:
        if m:
            m.iteracoes += 1
            m.instrucoes += 1
        if soma == 0 and escolhidos:
            return True
        if indice == len(conjunto):
            return False
        elemento = conjunto[indice]
        if m:
            m.instrucoes += 1
        escolhidos.append(elemento)
        if backtrack(indice + 1, soma + elemento):
            return True
        escolhidos.pop()
        if backtrack(indice + 1, soma):
            return True
        return False

    if backtrack(0, 0):
        return escolhidos[:]
    return None


def soma_zero_todos(conjunto: list[int], m: metricas | None = None) -> list[list[int]]:
    """backtracking: todos os subconjuntos não vazios com soma zero. tempo o(2^n), espaço o(n + k·n)."""
    _ajustar_limite_recursao(len(conjunto))
    resultados: list[list[int]] = []
    escolhidos: list[int] = []
    vistos: set[tuple[int, ...]] = set()

    def backtrack(indice: int, soma: int) -> None:
        if m:
            m.iteracoes += 1
            m.instrucoes += 1
        if soma == 0 and escolhidos:
            chave = tuple(sorted(escolhidos))
            if chave not in vistos:
                vistos.add(chave)
                resultados.append(escolhidos.copy())

        if indice == len(conjunto):
            return

        elemento = conjunto[indice]
        if m:
            m.instrucoes += 1

        escolhidos.append(elemento)
        backtrack(indice + 1, soma + elemento)
        escolhidos.pop()
        backtrack(indice + 1, soma)

    backtrack(0, 0)
    return resultados


def formatar_conjunto(valores: list[int]) -> str:
    return "{" + ", ".join(str(v) for v in valores) + "}"


def exibir_um(conjunto: list[int]) -> None:
    m = metricas()
    sub = soma_zero_um(conjunto, m)
    print(f"entrada: {formatar_conjunto(conjunto)}")
    print(f"solução: {formatar_conjunto(sub) if sub else 'nenhuma'}")
    if sub:
        print(f"soma: {sum(sub)}")
    print(f"iterações: {m.iteracoes} | instruções: {m.instrucoes}")


def exibir_todos(conjunto: list[int]) -> None:
    m = metricas()
    sols = soma_zero_todos(conjunto, m)
    print(f"entrada: {formatar_conjunto(conjunto)}")
    print(f"total: {len(sols)} | iterações: {m.iteracoes} | instruções: {m.instrucoes}")
    for i, sub in enumerate(sols, start=1):
        print(f"  {i}. {formatar_conjunto(sub)} (soma = {sum(sub)})")


def parse_conjunto(texto: str) -> list[int]:
    partes = texto.replace(",", " ").split()
    return [int(p) for p in partes]


def rodar_demo() -> None:
    casos = [
        [-7, -3, -2, 5, 8],
        [1, 2, 3, 4, 5, 10],
        [-5, 2, 3, -1, 1],
    ]
    print("=== soma zero: primeira solução ===\n")
    for conjunto in casos:
        exibir_um(conjunto)
        print()
    print("=== soma zero: todas as soluções ===\n")
    for conjunto in casos:
        exibir_todos(conjunto)
        print()


def ler_conjunto_interativo() -> list[int]:
    while True:
        texto = input("informe os inteiros separados por espaço ou vírgula: ").strip()
        try:
            return parse_conjunto(texto)
        except ValueError:
            print("use apenas números inteiros.")


def main() -> None:
    if "--demo" in sys.argv:
        rodar_demo()
        return

    args = [a for a in sys.argv[1:] if a != "--demo"]
    todas = "--todas" in args
    nums = [a for a in args if a != "--todas"]

    if nums:
        try:
            conjunto = [int(x) for x in nums]
        except ValueError:
            print("uso: python soma_subconjuntos.py [n1 n2 ...] [--todas] [--demo]")
            sys.exit(1)
        if todas:
            exibir_todos(conjunto)
        else:
            exibir_um(conjunto)
        return

    conjunto = ler_conjunto_interativo()
    todas = input("listar todas as soluções? (s/n): ").strip().lower() in ("s", "sim")
    if todas:
        exibir_todos(conjunto)
    else:
        exibir_um(conjunto)


if __name__ == "__main__":
    main()
