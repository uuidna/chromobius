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

## QPU capacity

The QPU register's capacity, read live and multiplied out level by level (122 qubits in one UUID, 32 in a handle, 2^32 handles): see [QPU-CAPACITY.md](QPU-CAPACITY.md) and `node qpu-capacity.mjs`.
