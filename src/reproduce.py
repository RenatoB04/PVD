"""Reprodução completa do projeto SEM chamadas ao LLM.

    python src/reproduce.py               # extrai da E-REDES e refaz tudo
    python src/reproduce.py --from-clean  # parte de data/clean/consumos_concelho.csv (sem rede)

Os scripts de figura em figures/code/ são o resultado final dos grafos LangGraph.
O plano de limpeza (cleaning_plan.json) e as legendas (p2f1_texts.json) são reutilizados.
Para voltar a gerar com LLM: parte1_fase1.py, parte1_fase2.py, parte2_fase1.py, parte2_fase2.py.
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(script: Path, label: str) -> None:
    print(f"\n>>> {label}")
    t0 = time.time()
    r = subprocess.run([sys.executable, str(script)], cwd=ROOT)
    if r.returncode != 0:
        sys.exit(f"FALHOU: {label} ({script.name})")
    print(f"    ok ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-clean", action="store_true",
                    help="Salta a extração e a limpeza; usa data/clean/consumos_concelho.csv")
    args = ap.parse_args()
    src = ROOT / "src"

    if not args.from_clean:
        run(src / "00_extract.py", "Extração E-REDES")
        run(src / "01_clean_llm.py", "Limpeza (reutiliza o plano guardado)")
    elif not (ROOT / "data" / "clean" / "consumos_concelho.csv").exists():
        sys.exit("Falta data/clean/consumos_concelho.csv")

    for s in ["03_prepare_part1.py", "04_prepare_part1_f2.py",
              "05_prepare_part2.py", "06_prepare_part2_f2.py"]:
        run(src / s, f"Preparação de dados: {s}")

    scripts = sorted((ROOT / "figures" / "code").glob("p*.py"))
    for s in scripts:
        run(s, f"Figura: {s.stem}")

    run(src / "cvd_report.py", "Simulação de daltonismo e conformidade das paletas")
    run(src / "cvd_pairs.py", "Pares de cores mais próximos")
    run(src / "audit_all.py", "Auditoria de integridade (barras)")
    run(src / "collect_evidence.py", "Resumo das evidências dos grafos")
    print(f"\nConcluído: {len(scripts)} figuras regeneradas.")