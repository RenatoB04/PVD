"""Resume os logs dos grafos e das cadeias em report/evidencias.md."""
import json

from common import FIGURES, ROOT

LOGS = FIGURES / "logs"
(ROOT / "report").mkdir(exist_ok=True)
L = ["# Evidências dos grafos e cadeias", "",
     "## Grafo gerador → validador → executor → crítico", "",
     "| Figura | Estado | Iterações | Rejeições do validador | Erros do executor | Reprovações do crítico |",
     "|---|---|---|---|---|---|"]

for p in sorted(LOGS.glob("*.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    if "eventos" not in d:
        continue
    ev = d["eventos"]
    val = sum(1 for e in ev if e["node"] == "validator" and e.get("issues"))
    exe = sum(1 for e in ev if e["node"] == "executor" and e.get("issues"))
    cri = sum(1 for e in ev if e["node"] == "critic" and e.get("approved") is False)
    L.append(f"| {d['name']} | {d['status']} | {d['iteracoes']} | {val} | {exe} | {cri} |")

L += ["", "## Auditoria de cores (nó P1F1)", "", "| Figura | Invocações | Rejeições |", "|---|---|---|"]
for p in sorted(LOGS.glob("audit_*.json")):
    recs = json.loads(p.read_text(encoding="utf-8"))
    L.append(f"| {p.stem[6:]} | {len(recs)} | {sum(1 for r in recs if r.get('issues'))} |")

L += ["", "## Seletor de geometria (P1F2)", "",
      "| Figura | Tipo de análise | Geometria | top_n | log | Tentativas |", "|---|---|---|---|---|---|"]
for p in sorted(LOGS.glob("selector_*.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    e = d["escolha_final"]
    L.append(f"| {d['name']} | {e.get('analysis_type', '-')} | {e['geometry']} | {e['top_n']} | "
             f"{e['log_scale']} | {d['tentativas']} |")

L += ["", "## Prompt chaining (P2F1)", "", "| Texto | Tentativas | Rejeições |", "|---|---|---|"]
for p in sorted(LOGS.glob("captions_*.json")):
    d = json.loads(p.read_text(encoding="utf-8"))
    t = d["tentativas"]
    L.append(f"| {d['name']} | {len(t)} | {sum(1 for a in t if a['problemas'])} |")

out = ROOT / "report" / "evidencias.md"
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
print(f"\nGuardado em {out}")