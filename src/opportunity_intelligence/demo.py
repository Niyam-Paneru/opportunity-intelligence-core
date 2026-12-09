"""Triage synthetic opportunities: ``python -m opportunity_intelligence.demo``."""

from dataclasses import replace

from . import Opportunity, assess, duplicate_key


def main() -> None:
    candidate = Opportunity(
        title="Fix a failing webhook",
        source_url="https://example.test/requests?id=42&utm_source=demo",
        explicit_paid_intent=True,
        technical_fit=True,
        outcome_fit=True,
        proof_possible=True,
        fresh=True,
        urgent=True,
    )
    rows = [
        ("eligible", candidate),
        (
            "tracking_duplicate",
            replace(candidate, source_url="https://example.test/requests?id=42&utm_source=other"),
        ),
        (
            "expired",
            replace(candidate, source_url="https://example.test/requests?id=43", expired=True),
        ),
    ]
    seen: set[tuple[str, str]] = set()

    for label, opportunity in rows:
        key = duplicate_key(opportunity)
        if key in seen:
            print(f"{label}: duplicate_skipped")
            continue
        seen.add(key)

        result = assess(opportunity)
        print(f"{label}: {result.decision} ({result.score}/100)")
        print(f"  reasons: {', '.join(result.reasons)}")
        if result.proof_plan:
            print(f"  proof_plan: {' -> '.join(result.proof_plan)}")


if __name__ == "__main__":
    main()
