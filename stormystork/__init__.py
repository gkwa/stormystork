import argparse

import stormystork.sheet


DEFAULT_TARGETS = list(range(10, 201, 5))


def calculate_rise(starting_volume, side_reading, dome_peak, targets=None):
    """Calculate dough volume and rise percentage."""

    if targets is None:
        targets = DEFAULT_TARGETS

    v0 = starting_volume
    s = side_reading
    d = dome_peak

    v = (s + d) / 2
    rise = (v - v0) / v0
    rise_pct = rise * 100

    print(f"""Observed: S = {s}mL, D = {d}mL, V0 = {v0}mL

  V = (S + D) / 2
    = ({s} + {d}) / 2
    = {v}mL

  Rise = (V - V0) / V0
       = ({v} - {v0}) / {v0}
       = {rise_pct:.1f}%

  Target   Volume   Status
  ------   ------   ------""")

    for target in targets:
        target_vol = v0 * (1 + target / 100)
        status = "✓" if v >= target_vol else "-"
        print(f"  {target:>5}%   {target_vol:>5.0f}mL   {status}")

    print()

    if rise_pct >= max(targets):
        print(f"Result: At {rise_pct:.1f}% rise — all targets reached.")
        return

    next_target = min(t for t in targets if v0 * (1 + t / 100) > v)
    next_vol = v0 * (1 + next_target / 100)
    remaining = next_vol - v
    print(
        f"Result: At {rise_pct:.1f}% rise — need {remaining:.0f}mL more to reach {next_target}%."
    )


def main():
    parser = argparse.ArgumentParser(description="Calculate dough rise percentage")
    parser.add_argument(
        "-v0",
        "--starting-volume",
        type=float,
        required=True,
        help="Starting volume in mL",
    )
    parser.add_argument(
        "-s",
        "--side-reading",
        type=float,
        required=True,
        help="Side reading in mL (where dough meets bowl wall)",
    )
    parser.add_argument(
        "-d",
        "--dome-peak",
        type=float,
        required=True,
        help="Dome peak in mL (highest point at center)",
    )
    parser.add_argument(
        "-t",
        "--targets",
        type=float,
        nargs="+",
        default=DEFAULT_TARGETS,
        help=f"Target rise percentages (default: {DEFAULT_TARGETS})",
    )
    parser.add_argument(
        "-f",
        "--format",
        choices=["text", "tsv"],
        default="text",
        help="Output format: text report, or tsv to paste into Google Sheets",
    )

    args = parser.parse_args()

    if args.format == "tsv":
        print(
            stormystork.sheet.render_tsv(
                starting_volume=args.starting_volume,
                side_reading=args.side_reading,
                dome_peak=args.dome_peak,
                targets=args.targets,
            )
        )
        return

    calculate_rise(
        starting_volume=args.starting_volume,
        side_reading=args.side_reading,
        dome_peak=args.dome_peak,
        targets=args.targets,
    )


if __name__ == "__main__":
    main()
