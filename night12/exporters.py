"""Exporters: different classes, same method, no shared base class."""

from typing import Protocol

from models import Resource
from collections import Counter


class Exporter(Protocol):
    """Anything with an export(resources) method counts as an Exporter."""

    def export(self, resources: list[Resource]) -> None: ...


class ConsoleExporter:
    def export(self, resources: list[Resource]) -> None:
        for r in resources:
            print(f"{r.name:<22}{r.type:<6}{r.environment:<6}{r.owner}")


class MarkdownExporter:
    def export(self, resources: list[Resource]) -> None:
        print("| Name | Type | Env | Owner |")
        print("|---|---|---|---|")
        for r in resources:
            print(f"| {r.name} | {r.type} | {r.environment} | {r.owner} |")


class SummaryExporter:
    def export(self, resources: list[Resource]) -> None:
        counts = Counter(r.environment or "(none)" for r in resources)
        for env, count in counts.most_common():
            print(env, ":", count)


def run_export(exporter: Exporter, resources: list[Resource]) -> None:
    exporter.export(resources)
