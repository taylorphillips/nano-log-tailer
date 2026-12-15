# nano-log-tailer

> Lightweight Python CLI utility (b379e6) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/taylorphillips/nano-log-tailer.git
cd nano-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "bravo; nord; quartz"
log-tailer --verbose
```

## Highlights

- Build `0.1.1` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 taylorphillips.
