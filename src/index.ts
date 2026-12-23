import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export const REPOSITORY = "chromobius";

const SRC = fileURLToPath(new URL(".", import.meta.url));

interface Versions {
  chromobius: string;
  stim: string;
}

export interface SteaneCorrection extends Versions {
  repository: string;
  name: "steane";
  qubits: number;
  total: number;
  corrected: number;
  correctsAnySingle: boolean;
}

export interface RepetitionCode extends Versions {
  repository: string;
  code: "bit_flip";
  channel: "bit_flip";
  physicalError: number;
  shots: number;
  seed: number | null;
  logicalErrors: number;
  logicalError: number;
}

export interface QuantumlibMetadata {
  repository: string;
  upstream: string;
  package: string;
  version: string;
  functions: string[];
}

function runPython<T>(args: string[]): T {
  const python = process.env.PYTHON ?? "python3";
  const run = spawnSync(python, ["-m", "chromobius_qpu", ...args], {
    encoding: "utf8",
    env: { ...process.env, PYTHONPATH: [SRC, process.env.PYTHONPATH].filter(Boolean).join(":") },
  });
  if (run.error) throw run.error;
  const out = JSON.parse(run.stdout || "{}");
  if (run.status !== 0) throw new Error(out.error ?? run.stderr);
  return out as T;
}

export function quantumlibMetadata(): QuantumlibMetadata {
  return runPython<QuantumlibMetadata>(["metadata"]);
}

export function steaneCorrection(p?: number): SteaneCorrection {
  return runPython<SteaneCorrection>(["steane_correction", ...(p === undefined ? [] : [String(p)])]);
}

export function repetitionCode(p = 0.1, shots?: number, seed?: number): RepetitionCode {
  const rest = shots === undefined ? [] : seed === undefined ? [String(shots)] : [String(shots), String(seed)];
  return runPython<RepetitionCode>(["repetition_code", String(p), ...rest]);
}
