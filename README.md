# Adamson Conditional Operator Methodology

**IF-BUT-THEN | adamson-ibt | v1.0.0**

Greg Adamson, Adamson Research Institute. A reusable Python reference
library separating applicability, admissibility and authorised propagation.
Use it to model finite governance decisions and record why proposals are
admitted, held, modified, redirected or blocked.

Student educational use is free. Independent personal non-commercial research
is free. Commercial and institutional use requires a separate annual licence,
normally per named person, scaled by organisation size and deployment.
See [licence](LICENSE.txt), [commercial terms](COMMERCIAL-LICENSE.md)
and [pricing](docs/LICENSING.md). This is source-available, not open source.

## Install directly into a project

    python -m pip install "adamson-ibt @ git+https://github.com/aussiedictator-stack/Conditional-Operator-Methodology.git@main"

For reproducibility replace main with a reviewed full commit SHA from
the repository history. The package is not asserted to be published on PyPI.
Python 3.9+; no runtime dependencies. For offline installation after cloning,
with setuptools and wheel already installed:

    python -m pip install --no-build-isolation --no-deps .

## Example

    from adamson_ibt import Proposal, IF, BUT, THEN

    p = Proposal("publish", "approved", scores=(90, 85, 95, 80))
    p = IF(p, True)
    p = BUT(p, False)
    result = THEN("draft", [p], allowed=("publish",), version="policy-1")
    print(result["status"], result["value"])

Use explicit allowed actions and policy version outside toy examples.
Policy, scores and evidence are trusted inputs supplied by the host;
the library does not authenticate them. Default scores/allowed actions
are for demonstrations, not production authorisation. The package does
not execute commands, call models or send data anywhere.

## Integrations

- [Operator reference and API](docs/API.md)
- [Human approval and independent risk review](docs/INTEGRATION.md)
- [Student, government and enterprise licences](docs/LICENSING.md)
- [26 selected executable examples](examples/README.md)
- Run all local tests: sh run_all.sh

Indicative annual quotation, not a purchase:

    adamson-ibt quote --people 2000 --seats 20 --sector government --deployment human_approval

No mandatory activation, network call or telemetry. No payment service is
enabled. For institutional licences see [request guidance](docs/REQUEST.md).
Reference implementation only; no certified safety, security, legal
compliance, originality or superiority claim is made.
