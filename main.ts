// news-image-20261206 entry (Node 22, standard library only).
// The picture lives beside this file as entry.png; the program copies it
// to the output directory so the grader receives exactly those bytes.
//
// Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, closeSync, fstatSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const sourceUrl = new URL('./entry.png', import.meta.url);
const destPath = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');
copyFileSync(sourceUrl, destPath);

// Friendly warnings only: the sealed gate is what refuses an oversize or
// malformed picture. Naming the problem here helps a local run catch it
// before submission. Limits: 1 MiB, 1024 x 1024 pixels.
for (const line of describeGateProblems(sourceUrl)) console.error(line);

function describeGateProblems(file: URL): string[] {
  const MAX_BYTES = 1048576;
  const MAX_W = 1024;
  const MAX_H = 1024;
  const fd = openSync(file, 'r');
  let total = 0;
  let head: Buffer;
  try {
    total = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(total, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const dims = readDimensions(head);
  const problems: string[] = [];
  if (total > MAX_BYTES) problems.push(`picture cap: entry.png is ${total} bytes (max ${MAX_BYTES})`);
  if (dims === null) {
    problems.push('picture: entry.png is neither a PNG nor a JPEG whose size can be read');
  } else if (dims.width > MAX_W || dims.height > MAX_H) {
    problems.push(`picture cap: entry.png is ${dims.width}x${dims.height} pixels (max ${MAX_W}x${MAX_H})`);
  } else if (dims.width < 1 || dims.height < 1) {
    problems.push(`picture cap: entry.png is ${dims.width}x${dims.height} pixels (min 1x1)`);
  }
  if (problems.length === 0) return [];
  const facts = dims === null ? `${total} bytes` : `${total} bytes, ${dims.width}x${dims.height} pixels`;
  return [`main.ts: copied entry.png (${facts}), but the gate refuses it:`, ...problems.map((p) => `  ${p}`)];
}

function readDimensions(b: Uint8Array): { width: number; height: number } | null {
  const be16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const be32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && pngSig.every((v, i) => b[i] === v) && String.fromCharCode(...b.subarray(12, 16)) === 'IHDR') {
    return { width: be32(16), height: be32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { width: be16(at + 7), height: be16(at + 5) };
    else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + be16(at + 2);
  }
  return null;
}
