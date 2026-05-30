def _fmt_num(value: float) -> str:
    """Render a number without a trailing .0 when it is whole."""

    if value == int(value):
        return str(int(value))
    return str(value)


def render_tsv(
    starting_volume: float,
    side_reading: float,
    dome_peak: float,
    targets: list[float],
) -> str:
    """Build a tab-separated block that pastes into Google Sheets as a
    self-contained calculator.

    Inputs live in fixed cells B1:B3. Everything else is a formula that
    references them, so changing an input recomputes the whole sheet.
    """

    rows: list[list[str]] = [
        ["Starting volume V0 (mL)", _fmt_num(starting_volume)],
        ["Side reading S (mL)", _fmt_num(side_reading)],
        ["Dome peak D (mL)", _fmt_num(dome_peak)],
        [],
        ["Current volume V (mL)", "=(B2+B3)/2"],
        ["Rise %", "=(B5-B1)/B1*100"],
        [],
        ["Target %", "Volume (mL)", "Status"],
    ]

    first_target_row = len(rows) + 1

    for offset, target in enumerate(targets):
        row = first_target_row + offset
        rows.append(
            [
                _fmt_num(target),
                f"=$B$1*(1+A{row}/100)",
                f'=IF($B$5>=B{row},"✓","-")',
            ]
        )

    return "\n".join("\t".join(row) for row in rows)
