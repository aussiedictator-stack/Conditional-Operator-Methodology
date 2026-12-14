# Distribution validation

Date: 14 December 2026. Source commit: 395ef9ab2e4516223358ee03ba9a2247e1abcef1.

- 21 unit tests passed on Python 3.13.5, including the 576-case finite reference oracle and deterministic replay of 26 selected examples.
- The sorted path/Git blob manifest of 38 executable source, test and catalogue files matched the local reconstruction (FNV-1a 64-bit fingerprint 0xc95997aa300657c7). Core and new module blob hashes also matched individually.
- The pyproject.toml and all three licence/notice files matched their committed Git blob hashes.
- An offline wheel was built with setuptools 82.0.1 and wheel 0.46.3, installed into an isolated target directory and imported successfully. The wheel included the pricing data and all three licence/notice files. Installed operator example and advanced AI quotation returned expected results.

Direct GitHub cloning was unavailable in the sandbox due to DNS resolution failure; tests used a local reconstruction checked against the repository manifest, not a remote clone or GitHub Actions. Python 3.9-3.12 compatibility has not been executed. No PyPI upload, live payment, commercial licence issuance, production validation or external AI/SSH execution was performed.
