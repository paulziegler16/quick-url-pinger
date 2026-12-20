# quick-url-pinger

> Lightweight Python CLI utility (9b5a6b) for url pinger with clean stdout formatting.

## Installation

```bash
git clone https://github.com/paulziegler16/quick-url-pinger.git
cd quick-url-pinger
pip install .
```

## Usage

```bash
url-pinger --input "foxtrot; echo; alpha"
url-pinger --verbose
```

## Highlights

- Build `0.2.8` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 paulziegler16.
