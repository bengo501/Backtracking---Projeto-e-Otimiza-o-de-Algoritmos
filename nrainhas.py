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


def coluna_segura(
    tabuleiro: list[int], linha: int, coluna: int, m: metricas | None = None
) -> bool:
    for i in range(linha):
        if m:
            m.instrucoes += 2
        if tabuleiro[i] == coluna:
            return False
        if abs(tabuleiro[i] - coluna) == abs(i - linha):
            return False
    return True


def resolver_um(n: int, m: metricas | None = None) -> list[int] | None:
    """backtracking: primeira solução. tempo o(n!), espaço o(n)."""
    tabuleiro = [-1] * n

    def backtrack(linha: int) -> bool:
        if m:
            m.iteracoes += 1
            m.instrucoes += 1
        if linha == n:
            return True
        for coluna in range(n):
            if m:
                m.instrucoes += 1
            if coluna_segura(tabuleiro, linha, coluna, m):
                tabuleiro[linha] = coluna
                if backtrack(linha + 1):
                    return True
                tabuleiro[linha] = -1
        return False

    if backtrack(0):
        return tabuleiro
    return None


def resolver_todas(n: int, m: metricas | None = None) -> list[list[int]]:
    """backtracking: todas as soluções. tempo o(n!), espaço o(n·s)."""
    solucoes: list[list[int]] = []
    tabuleiro = [-1] * n

    def backtrack(linha: int) -> None:
        if m:
            m.iteracoes += 1
            m.instrucoes += 1
        if linha == n:
            solucoes.append(tabuleiro.copy())
            return
        for coluna in range(n):
            if m:
                m.instrucoes += 1
            if coluna_segura(tabuleiro, linha, coluna, m):
                tabuleiro[linha] = coluna
                backtrack(linha + 1)
                tabuleiro[linha] = -1

    backtrack(0)
    return solucoes


def posicoes_rainhas(tabuleiro: list[int]) -> list[tuple[int, int]]:
    """retorna (linha, coluna) em base 1, como no enunciado."""
    return [(i + 1, c + 1) for i, c in enumerate(tabuleiro)]


def formatar_tabuleiro(tabuleiro: list[int]) -> str:
    n = len(tabuleiro)
    linhas = []
    for i in range(n):
        linha = ["."] * n
        linha[tabuleiro[i]] = "Q"
        linhas.append(" ".join(linha))
    return "\n".join(linhas)


def exibir_uma(n: int) -> None:
    m = metricas()
    sol = resolver_um(n, m)
    print(f"n = {n}")
    if sol:
        print(f"disposição (linha, coluna): {posicoes_rainhas(sol)}")
        print(formatar_tabuleiro(sol))
    else:
        print("sem solução")
    print(f"iterações: {m.iteracoes} | instruções: {m.instrucoes}")


def exibir_todas(n: int) -> None:
    m = metricas()
    sols = resolver_todas(n, m)
    print(f"n = {n} | total de soluções: {len(sols)}")
    print(f"iterações: {m.iteracoes} | instruções: {m.instrucoes}\n")
    for i, sol in enumerate(sols, start=1):
        print(f"--- solução {i} ---")
        print(f"disposição (linha, coluna): {posicoes_rainhas(sol)}")
        print(formatar_tabuleiro(sol))
        print()


def rodar_demo() -> None:
    valores_n = [4, 6, 7, 8]
    print("=== n-rainhas: primeira solução ===\n")
    for n in valores_n:
        exibir_uma(n)
        print()
    print("=== n-rainhas: todas as soluções ===\n")
    for n in valores_n:
        exibir_todas(n)


def ler_n_interativo() -> int:
    while True:
        texto = input("informe n (>= 2): ").strip()
        try:
            n = int(texto)
        except ValueError:
            print("valor inválido.")
            continue
        if n < 2:
            print("n deve ser >= 2.")
            continue
        return n


def main() -> None:
    if "--demo" in sys.argv:
        rodar_demo()
        return

    if len(sys.argv) >= 2 and sys.argv[1] != "--demo":
        try:
            n = int(sys.argv[1])
        except ValueError:
            print("uso: python nrainhas.py [n] [--todas] [--demo]")
            sys.exit(1)
        if n < 2:
            print("erro: n deve ser >= 2")
            sys.exit(1)
        if "--todas" in sys.argv[2:]:
            exibir_todas(n)
        else:
            exibir_uma(n)
        return

    n = ler_n_interativo()
    todas = input("listar todas as soluções? (s/n): ").strip().lower() in ("s", "sim")
    if todas:
        exibir_todas(n)
    else:
        exibir_uma(n)


if __name__ == "__main__":
    main()
