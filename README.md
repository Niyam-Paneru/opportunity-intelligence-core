# Opportunity Intelligence Core

One job listing, three tracking links, and suddenly it looks like a very productive afternoon.

This Python library takes a list of opportunities, spots repeat listings, removes ineligible ones, and scores the rest using the evidence you supply.

**[Try three sample listings](RUN.md#try-three-synthetic-opportunities)** · [See how the score is calculated](src/opportunity_intelligence/scoring.py)

In the walkthrough, the first listing earns **80/100** and a suggestion to prepare a work sample. Its tracking-link twin gets skipped. The expired listing gets rejected before anyone spends the evening applying.

Two jobs can share a page. [The duplicate check](tests/test_normalization.py) keeps titles like `नेपाली बैकएन्ड` and `हिन्दी सहायता` distinct, even when both links go to the same URL.
