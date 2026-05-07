from __future__ import annotations

from ipynb_linter.analysis import analyze_source
from ipynb_linter.graph import DirectedGraph
from ipynb_linter.models import (
    CellData,
    CycleViolation,
    EdgeWithVars,
    LintResult,
    MultipleDefinitionViolation,
    RuleViolation,
)
from ipynb_linter.notebook import load_code_cells
from ipynb_linter.rules import detect_useless_rules, load_rule_settings


def lint_notebook(
    ipynb_path: str,
    rules_config_path: str | None = None,
) -> LintResult:
    graph = DirectedGraph()
    parse_violations: list[RuleViolation] = []

    for index, (cell_id, source) in enumerate(load_code_cells(ipynb_path)):
        try:
            defs, refs, deleted_refs = analyze_source(source)
        except SyntaxError as error:
            defs, refs, deleted_refs = set(), set(), set()

            location = ""
            if error.lineno is not None:
                location = f" at line {error.lineno}"
                if error.offset is not None:
                    location += f", column {error.offset}"

            parse_violations.append(
                RuleViolation(
                    code="UNPARSEABLE_CELL",
                    cell_id=cell_id,
                    message=(
                        f"Cell could not be parsed as Python{location}: "
                        f"{error.msg}"
                    ),
                    severity="error",
                )
            )

        graph.register_cell(
            CellData(
                cell_id=cell_id,
                index=index,
                source=source,
                defs=defs,
                refs=refs,
                deleted_refs=deleted_refs,
            )
        )

    result = LintResult(
        cells=dict(graph.cells),
        parents={cid: set(parents) for cid, parents in graph.parents.items()},
        children={cid: set(children) for cid, children in graph.children.items()},
        definitions={
            name: set(definers) for name, definers in graph.definitions.items()
        },
    )

    rule_settings = load_rule_settings(rules_config_path)

    directional_violations: list[RuleViolation] = []
    directional_rule = rule_settings.get("DIRECTIONAL_ENFORCEMENT")
    if directional_rule is not None and directional_rule.enabled:
        for cell in sorted(result.cells.values(), key=lambda item: item.index):
            for name in sorted(cell.refs):
                definers = sorted(
                    result.definitions.get(name, set()),
                    key=lambda cid: result.cells[cid].index,
                )
                if not definers:
                    continue

                if any(result.cells[cid].index < cell.index for cid in definers):
                    continue

                directional_violations.append(
                    RuleViolation(
                        code="DIRECTIONAL_ENFORCEMENT",
                        cell_id=cell.cell_id,
                        message=(
                            f"Cell references '{name}' before it is defined in "
                            f"later cell(s): {', '.join(definers)}."
                        ),
                        severity=directional_rule.severity,
                    )
                )

    for name, definers in sorted(graph.definitions.items()):
        if len(definers) > 1:
            result.multiple_definitions.append(
                MultipleDefinitionViolation(
                    name=name,
                    cells=tuple(sorted(definers)),
                )
            )

    for cycle in sorted(graph.cycles):
        edges_with_vars: list[EdgeWithVars] = []
        for parent, child in cycle:
            vars_linking = tuple(
                sorted(
                    (graph.cells[parent].defs & graph.cells[child].refs)
                    | (graph.cells[parent].refs & graph.cells[child].deleted_refs)
                )
            )
            edges_with_vars.append(
                EdgeWithVars(parent=parent, variables=vars_linking, child=child)
            )

        result.cycles.append(
            CycleViolation(edges_with_vars=tuple(edges_with_vars))
        )

    cells_in_order = [
        (
            cell.cell_id,
            cell.source,
            set(cell.defs),
            set(cell.refs),
        )
        for cell in sorted(result.cells.values(), key=lambda item: item.index)
    ]

    useless_rule_violations = [
        RuleViolation(
            code=violation.code,
            cell_id=violation.cell_id,
            message=violation.message,
            severity=violation.severity,
        )
        for violation in detect_useless_rules(cells_in_order, rule_settings)
    ]

    result.rule_violations = [
        *parse_violations,
        *directional_violations,
        *useless_rule_violations,
    ]

    return result
