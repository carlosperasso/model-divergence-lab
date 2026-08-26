# Model Divergence Lab

[English](README.md) | [Español](README.es.md)

A provider-neutral comparison lab for responses copied from any language model or local inference engine. It compares lexical overlap, response length, certainty language, and distinctive terms without calling an external API.

## Design goals

- Runs locally.
- Uses only the Python standard library.
- Requires no account, external service, or paid API.
- Produces deterministic output for the same input.
- States its limits instead of pretending to prove more than it can.

## Quick start
```bash
python -m pip install -e .
model-divergence-lab examples/response_a.txt examples/response_b.txt examples/response_c.txt
```
## Limits
Similarity does not equal correctness. The lab exposes divergence; it does not decide which response is true.
## Author
Carlos Perasso
