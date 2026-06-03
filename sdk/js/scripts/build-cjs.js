/**
 * Minimal CJS wrapper builder.
 * Reads index.js and emits cjs/index.cjs with module.exports.
 */
import { readFileSync, mkdirSync, writeFileSync } from 'node:fs';

const src = readFileSync(new URL('../index.js', import.meta.url), 'utf8');

const cjs = `'use strict';
// Auto-generated CJS wrapper for concept-byte. Do not edit directly.
${src
  .replace(/^export const /gm, 'const ')
  .replace(/^export function /gm, 'function ')
  .replace(/^'use strict';\n/m, '')
}

module.exports = { MAGIC, CONCEPTS, encode, decode, distance, isCompatible };
`;

mkdirSync(new URL('../cjs', import.meta.url), { recursive: true });
writeFileSync(new URL('../cjs/index.cjs', import.meta.url), cjs, 'utf8');
console.log('Built cjs/index.cjs');
