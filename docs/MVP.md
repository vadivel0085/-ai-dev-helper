# MVP specification

## Audience
Designers and developers seeking practical feedback before handoff.

## Acceptance criteria
- Upload a PNG or JPEG with explicit notice before sending it to an AI provider.
- Return prioritized UX observations, rationale and suggested fixes; label uncertain observations.
- Calculate WCAG contrast from two user-selected colors without AI.
- Accept pasted code for explanation, review and documentation; never execute submitted code.
- Handle missing credentials, API failures and invalid input without exposing secrets.
- Provide local setup instructions and automated tests for deterministic calculations.

## Non-goals
Automated accessibility certification, patent-related proprietary evaluation algorithms, autonomous code execution and production integrations.

## Release gates
Run tests, review dependencies and privacy disclosures, validate the hosted demo, and obtain maintainer approval before merging.
