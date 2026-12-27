# chromobius · QPU Adapter

Open-source implementation of a Möbius decoder for color codes used in quantum error correction (QEC)

- **Upstream model**: <https://github.com/quantumlib/chromobius>
- **Primary language**: Python
- **QPU endpoint**: <https://qpu.uuidna.com/api/mcp>
- **QPU tools**: `quantum-error-correction`, `processor`, `algorithm`
- **QPU register address**: `c6b54b18-a616-1344-881f-a856749bb8f5`

## Test

```bash
npm run test:native   # PYTHONPATH=src python3 -m unittest discover -s tests -v
npm test              # node --test tests/adapter.test.ts
```

## Licence

CC-BY-NC-ND-4.0, the licence of the qpu service ([LICENSE](LICENSE)).

## Donate or partner

Donations, and partnerships that apply for grants together with us, go through psg.bg: [psg.bg/grants](https://psg.bg/grants) holds the partnership application. The author can also be supported directly through the links in [.github/FUNDING.yml](.github/FUNDING.yml).
