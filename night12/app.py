from datetime import date
from pathlib import Path

from exporters import ConsoleExporter, MarkdownExporter, SummaryExporter, run_export
from models import Environment, load_resources

DATA = Path(__file__).parent / "data" / "apps.csv"
TODAY = date(2026, 12, 18)


def main() -> None:
    resources = load_resources(DATA)

    prod = Environment("PROD")
    for r in resources:
        if r.environment == "PROD":
            prod.add(r)
    print(prod)
    print(resources[0])

    stale = [r for r in resources if r.is_stale(TODAY)]
    print(f"\n{len(stale)} stale items:")
    run_export(ConsoleExporter(), stale)
    print()
    run_export(MarkdownExporter(), stale)
    print()
    run_export(SummaryExporter(), resources)


if __name__ == "__main__":
    main()
