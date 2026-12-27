"""Auditoria global: aplica o nó de integridade a todos os scripts de figuras gerados."""
from agents.integrity_check import bar_axis_findings, count_bar_charts
from common import FIGURES

linhas = [
    "# Auditoria dos eixos dos gráficos de barras",
    "",
    "Verificação automática do código dos gráficos. «n/a» significa que o script não contém gráficos de barras. "
    "O contraexemplo com eixo truncado viola a regra de propósito.",
    "",
    "| Script | Gráficos de barras | Resultado |",
    "|---|---|---|",
]
for path in sorted((FIGURES / "code").glob("*.py")):
    code = path.read_text(encoding="utf-8")
    n = count_bar_charts(code)
    findings = bar_axis_findings(code)
    if n == 0:
        res = "não aplicável (sem barras)"
    elif not findings:
        res = "conforme"
    elif "contraexemplo" in path.stem:
        res = "viola (contraexemplo intencional)"
    else:
        res = "viola: " + findings[0]
    linhas.append(f"| {path.stem} | {n} | {res} |")

texto = "\n".join(linhas)
print(texto)
(FIGURES / "logs").mkdir(exist_ok=True)
(FIGURES / "logs" / "integrity_audit.md").write_text(texto + "\n", encoding="utf-8")