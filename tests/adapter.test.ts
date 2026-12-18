import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  for (const reqTool of ["quantum-error-correction", "processor", "algorithm"]) assert.ok(tools.some((t) => t.name === reqTool));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  const probe = await runModelProbe();
  assertProofReceipt(probe);
  assert.equal(probe.structuredContent.corrected, 14);

  const qec = await callQpuTool("quantum-error-correction", { code: "bit_flip", channel: "depolarize", sweep: [0.01, 0.05] });
  assertProofReceipt(qec);
  assert.equal((qec.structuredContent.sweep as unknown[]).length, 2);

  const willow = await callQpuTool("processor", { name: "Willow" });
  assertProofReceipt(willow);
  assert.equal(willow.structuredContent.qubits, 105);

  await callQpuToolExpectError("quantum-error-correction", { code: "bit_flip", channel: "bit_flip", p: -0.5 });
});
