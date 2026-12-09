# Opportunity Intelligence Core

A Python library for deciding which opportunities in a list deserve a closer look. It checks eligibility, scores the evidence you give it, and suggests a small next step.

## Try three synthetic opportunities

With Git and Python 3.10+, run the local example. It uses only the standard library.

```sh
git clone https://github.com/Niyam-Paneru/opportunity-intelligence-core.git
cd opportunity-intelligence-core/src
python -m opportunity_intelligence.demo
```

| Input in the walkthrough | What you see |
| --- | --- |
| Eligible opportunity with evidence of paid work | `prepare_proof (80/100)` and the reasons for the score |
| The same listing with tracking parameters | `duplicate_skipped` |
| An expired listing | `reject (0/100)` |

Eighty points means the listing did well on the rubric. The spreadsheet still owes you that first paycheck.

## Read the decision

Eligibility comes first. The hand-chosen weights then prioritize eligible records by signals such as technical fit, freshness and whether a useful proof is possible. The proposed plan ends with human review before contact. It does not contact anyone.

The caller supplies eligibility and evidence, and stores the normalized URL-and-title keys used to spot duplicates. Query values can matter to identity. [Scoring weights](src/opportunity_intelligence/scoring.py) · [URL rules](src/opportunity_intelligence/normalization.py) · [Worked example](src/opportunity_intelligence/demo.py) · [Tests](docs/verification.md)
