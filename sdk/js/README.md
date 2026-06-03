# concept-byte (JavaScript)

JavaScript/ESM implementation of the concept-byte specification.
Works in browsers and Node.js 18+.

```sh
npm install concept-byte
```

```javascript
import { encode, decode, distance, isCompatible } from 'concept-byte';

const seq = encode("CAUSE EXIST BECOME");
// => Uint8Array [0xCB, 0x08, 0x00, 0x10]

console.log(decode(seq));
// => "CAUSE EXIST BECOME"

console.log(distance(8, 9)); // CAUSE vs PART_OF — same row
// => 1

console.log(isCompatible(seq));
// => true
```

See the [full specification](../../SPEC.md).
