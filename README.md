# Opportunity Intelligence Core

A job-search spreadsheet can have thirty leads, six colors and a very satisfied owner. Applications sent: zero.

This little Python project helps me decide which opportunities are worth my time. It explains each lead's score and suggests the smallest useful proof I could prepare.

## Try three synthetic opportunities

Requires **Python 3.10+**, with no third-party dependencies, accounts, or API keys.

```sh
git clone https://github.com/Niyam-Paneru/opportunity-intelligence-core.git
cd opportunity-intelligence-core
```

From the repository root, on Linux/macOS:

```sh
PYTHONPATH=src python -m opportunity_intelligence.demo
```

Or Windows PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m opportunity_intelligence.demo
```

Expected output:

```text
eligible: prepare_proof (80/100)
  reasons: +22:explicit_paid_intent, +16:technical_fit, +12:outcome_fit, +12:proof_possible, +10:fresh, +8:urgent
  proof_plan: restate_problem_from_source -> produce_small_reversible_proof -> capture_before_after_evidence -> human_review_before_contact
tracking_duplicate: duplicate_skipped
expired: reject (0/100)
  reasons: expired
```

The [example](src/opportunity_intelligence/demo.py) creates local objects, uses a `seen` set to suppress duplicate keys, and calls `assess()`. It does not fetch the example URLs or contact anyone.

## From eligibility to proof

First come hard eligibility checks. Then eligible candidates get scored against explicit reasons and placed in a review band.

| Score | What the code suggests |
| --- | --- |
| 75–100 | Prepare a small proof |
| 55–74 | Verify missing evidence, then prepare |
| 35–54 | Research further |
| 0–34 | Deprioritize |
| Hard reject | Stop before scoring |

**The returned plan ends at human review before contact.** The code prepares a tuple of suggested steps; it does not generate the proof, enforce an approval workflow, apply, or send email.

## 80 points, not an 80% chance of a job

The weights (22, 16, 12, etc.) are hand-chosen **policy constants**, not probabilities learned from job outcomes. An 80 means “this rubric prioritizes it.” It does **not** mean an 80% chance of getting hired.

The rubric has geography and remote-status eligibility gates. The caller supplies those flags, along with freshness, budget evidence, trust, and other inputs. This core does not verify a listing or infer eligibility. Whether the gates fit a particular search is a policy decision, not evidence that cross-border work is impossible.

`duplicate_key()` combines a normalized URL and title. URL normalization removes known tracking parameters and fragments, preserves other query parameters, and keeps repeated query values in order. The caller must compare and store these keys; `assess()` does not deduplicate a collection itself. Treat this as an explicit identity policy: sites using fragments or trailing slashes as distinct identities need an adapted normalizer.

Open [eligibility](src/opportunity_intelligence/gates.py), [scoring](src/opportunity_intelligence/scoring.py), [planning](src/opportunity_intelligence/planning.py), [normalization](src/opportunity_intelligence/normalization.py), and [tests](tests/).

This is a **deterministic triage core**, not a validated hiring predictor or an autonomous job applicant. No recruiter messages, accounts, real submissions, or payments are included. The standard-library test commands are in [verification](docs/verification.md); the weight history and claim limits are in [provenance](PROVENANCE.md).

After getting a high score, the next step is reading the job. It would be nice if the spreadsheet could collect the paycheck too, but that's outside the current API.
