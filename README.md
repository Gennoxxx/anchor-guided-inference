# anchor-guided-inference

Repositorio oficial de verificación reproducible para **Anchor-Guided Inference: Information Limits, Exact Verification, and Structured Residual Uncertainty**.

- **Autor:** Marcos Genaro Mendoza Morales (Research Director, Wayne Kapital / VamPay, Puebla)
- **ORCID:** https://orcid.org/0009-0009-1664-3864
- **Preprint en Zenodo (v1.0.0, 2026-12-28):** https://zenodo.org/records/25723921 (DOI: `10.5281/zenodo.25723921`)
- **GitHub:** https://github.com/Gennoxxx/anchor-guided-inference
- **LinkedIn:** https://www.linkedin.com/in/marcos-g-mendoza-morales-219915270

## Comandos exactos de verificación

```bash
python3 -m python.cli --seed 20261228 --semiprime-bits 64
python3 -m unittest discover -s tests -v
cd lean && lake build && cd ..
find . -type f ! -name 'SHA256SUMS.txt' ! -path './.git/*' | sort | xargs sha256sum > SHA256SUMS.txt
```

## Alcance y límites
- Verifica núcleos finitos/deterministas (`[1, 31]`, rueda mod 30, Mertens `B=13`, verificador *fail-closed*, `E(F_17)` con `[9]P=(7,6)` y BSGS, entropía finita) y teoremas elementales en Lean 4 (sin `sorry` ni `admit`).
- **No** demuestra H1 ni H2, **no** reproduce partidas P-30 contra Egaroucid L20 y **no** redistribuye Egaroucid (`GPL-3.0-or-later`), `primesieve` (`BSD-2-Clause`), `google/bert_uncased_L-2_H-128_A-2` (`Apache-2.0`) ni Ergo `yellow_aup`.
