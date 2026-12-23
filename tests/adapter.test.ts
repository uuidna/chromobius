import test from "node:test";
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { quantumlibMetadata, repetitionCode, REPOSITORY, steaneCorrection } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter computes locally through upstream chromobius`, () => {
  assert.equal(quantumlibMetadata().package, "chromobius");
  const steane = steaneCorrection();
  assert.equal(steane.corrected, 14);
  assert.equal(steane.correctsAnySingle, true);
  const p = 0.1;
  const exact = 3 * p ** 2 - 2 * p ** 3;
  const rep = repetitionCode(p, 200_000, 7);
  assert.ok(Math.abs(rep.logicalError - exact) < 5 * Math.sqrt((exact * (1 - exact)) / rep.shots), String(rep.logicalError));
  assert.throws(() => repetitionCode(-0.5), /between 0 and 1/);
  assert.equal(existsSync(new URL("../src/mcp-client.ts", import.meta.url)), false);
});
