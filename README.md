# chromobius · QPU Adapter

Open-source implementation of a Möbius decoder for color codes used in quantum error correction (QEC)

- **Upstream model**: <https://github.com/quantumlib/chromobius>
- **Primary language**: Python
- **Computed by**: the upstream `stim` and `chromobius` packages, locally (`repetition_code`, `steane_correction`); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with stim and chromobius installed)
npm test              # node --test tests/adapter.test.ts
```
