from __future__ import annotations
import random
import time
from nrainhas import metricas as metricas_rainhas
from nrainhas import resolver_todas, resolver_um
from soma_subconjuntos import metricas as metricas_soma
from soma_subconjuntos import soma_zero_todos, soma_zero_um

def medir_rainhas_um(n: int) -> dict: #mede o tempo de execução para uma solução        
    m = metricas_rainhas()
    t0 = time.perf_counter() #inicia o cronômetro
    sol = resolver_um(n, m)  #primeira solução
    tempo = time.perf_counter() - t0 #tempo de execução
    return {
        "n": n,
        "solucoes": 1 if sol else 0,
        "iteracoes": m.iteracoes,
        "instrucoes": m.instrucoes,
        "tempo_s": tempo,
    }

def medir_rainhas_todas(n: int) -> dict: #mede o tempo de execução para todas as soluções
    m = metricas_rainhas() #mede o tempo de execução para uma solução
    t0 = time.perf_counter() #inicia o cronômetro
    sols = resolver_todas(n, m)  #todas as soluções
    tempo = time.perf_counter() - t0
    return { 
        "n": n, 
        "solucoes": len(sols),
        "iteracoes": m.iteracoes,
        "instrucoes": m.instrucoes,
        "tempo_s": tempo,
    }

def medir_soma_um(conjunto: list[int]) -> dict: #mede o tempo de execução para uma solução  
    m = metricas_soma() #mede o tempo de execução para uma solução
    t0 = time.perf_counter() #inicia o cronômetro
    sol = soma_zero_um(conjunto, m) #solução para o conjunto
    tempo = time.perf_counter() - t0 #tempo de execução
    return {
        "n": len(conjunto),
        "solucoes": 1 if sol else 0,
        "iteracoes": m.iteracoes,
        "instrucoes": m.instrucoes,
        "tempo_s": tempo,
    }

def medir_soma_todos(conjunto: list[int]) -> dict: #mede o tempo de execução para todas as soluções
    m = metricas_soma() #mede o tempo de execução para uma solução
    t0 = time.perf_counter() #inicia o cronômetro
    sols = soma_zero_todos(conjunto, m) #todas as soluções
    tempo = time.perf_counter() - t0 #tempo de execução
    return {
        "n": len(conjunto),
        "solucoes": len(sols),
        "iteracoes": m.iteracoes,
        "instrucoes": m.instrucoes,
        "tempo_s": tempo,
    }


def gerar_aleatorio(tamanho: int, semente: int = 42) -> list[int]:
    random.seed(semente)
    return [random.randint(-100, 100) for _ in range(tamanho)]


def gerar_sem_solucao(tamanho: int, semente: int = 42) -> list[int]:
    random.seed(semente)
    return [random.randint(1, 100) for _ in range(tamanho)]


def linha_md(r: dict) -> str: #formata a linha da tabela
    return (
        f"| {r['n']} | {r['solucoes']} | {r['iteracoes']} | "
        f"{r['instrucoes']} | {r['tempo_s']:.6f} |"
    )
 
def cabecalho() -> str: #formata o cabeçalho da tabela
    return "| n | soluções | iterações | instruções | tempo (s) |\n|---|----------|-----------|------------|-----------|"

def main() -> None: #função principal
    print("# resultados do benchmark\n")
    print("## n-rainhas - primeira solução\n")
    print(cabecalho())
    for n in [4, 6, 8, 10, 12]: #casos de teste automáticos
        print(linha_md(medir_rainhas_um(n)))
    print("\n## n-rainhas - todas as soluções\n")
    print(cabecalho())
    for n in [4, 6, 7, 8]: #casos de teste automáticos
        print(linha_md(medir_rainhas_todas(n)))
    print("\n## soma zero - primeira solução\n")
    print(cabecalho())
    casos = [[-7, -3, -2, 5, 8], [1, 2, 3, 4, 5, 10], [-5, 2, 3, -1, 1]]
    for c in casos:
        r = medir_soma_um(c)
        print(f"| `{c}` | {r['solucoes']} | {r['iteracoes']} | {r['instrucoes']} | {r['tempo_s']:.6f} |")

    print("\n## soma zero - todas as soluções\n")
    print(cabecalho())
    for c in casos:
        r = medir_soma_todos(c)
        print(f"| `{c}` | {r['solucoes']} | {r['iteracoes']} | {r['instrucoes']} | {r['tempo_s']:.6f} |")
    print("\n## soma zero - sem solução, pior caso o(2^n)\n")
    print("| tamanho | soluções | iterações | instruções | tempo (s) |")
    print("|---------|----------|-----------|------------|-----------|")
    for t in [10, 15, 18, 20]:
        print(linha_md(medir_soma_um(gerar_sem_solucao(t))))

    print("\n## soma zero - conjuntos grandes, aleatório (positivos e negativos)\n")
    print("| tamanho | soluções | iterações | instruções | tempo (s) |")
    print("|---------|----------|-----------|------------|-----------|")
    for t in [50, 100]:
        print(linha_md(medir_soma_um(gerar_aleatorio(t)))) 

if __name__ == "__main__":
    main() 
