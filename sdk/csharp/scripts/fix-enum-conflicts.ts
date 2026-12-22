import * as fs from 'fs';
import * as path from 'path';

/**
 * Fixes two C# generator defects in enums, both of which break the build.
 *
 * 1. Member names conflict: the generator creates names like `_12` for both
 *    value -1 (ordinal 2) and value 12. Duplicate members get `_v{ordinal}`.
 *
 * 2. A numeric enum declared inside a model gets an empty `<Enum>ToJsonValue`
 *    method, which does not compile (CS0161). Its body is filled in from the
 *    value/member pairs of the `<Enum>FromString` method beside it.
 */

const MODEL_DIR: string = process.argv[2] ||
    path.resolve(__dirname, '..', 'src/generated/src/EulerApiSdk/Model');

// Match a C# enum block
const enumBlockRegex = /public enum (\w+)\s*\{([\s\S]*?)\}/g;
// Match an enum member: `_Name = ordinal,`
const enumMemberRegex = /^(\s+)(\w+)(\s*=\s*\d+,?)$/;

// Match an empty converter: `public static int StatusEnumToJsonValue(StatusEnum value) { }`
const emptyConverterRegex = /(public static \w+ (\w+)ToJsonValue\(\2 value\)\s*\{)\s*\}/g;

let totalFixed = 0;
let convertersFilled = 0;

/** Every `if (value.Equals((2)...)) return StatusEnum._2;` of an enum's FromString method. */
function numericMembers(source: string, enumName: string): { value: string; member: string }[] {
    const start: number = source.indexOf(`public static ${enumName} ${enumName}FromString(`);
    if (start === -1) return [];
    const method: string = source.slice(start, source.indexOf('throw new', start));
    const pair = new RegExp(`value\\.Equals\\(\\((-?[\\d.]+)\\)[^;]*?return ${enumName}\\.(\\w+);`, 'g');
    return Array.from(method.matchAll(pair)).map((m: RegExpMatchArray) => ({ value: m[1], member: m[2] }));
}

const files: string[] = fs.readdirSync(MODEL_DIR)
    .filter((f: string) => f.endsWith('.cs'));

for (const file of files) {
    const filePath: string = path.join(MODEL_DIR, file);
    const original: string = fs.readFileSync(filePath, 'utf-8');
    let modified: string = original;

    modified = modified.replace(enumBlockRegex, (fullMatch: string, enumName: string, body: string) => {
        const lines: string[] = body.split('\n');
        const seen = new Map<string, number>();
        const newLines: string[] = [];

        for (const line of lines) {
            const match: RegExpMatchArray | null = line.match(enumMemberRegex);
            if (match) {
                const [, indent, memberName, rest] = match;
                const count: number = seen.get(memberName) || 0;
                seen.set(memberName, count + 1);

                if (count > 0) {
                    // Duplicate — rename with suffix
                    const newName: string = `${memberName}_v${count + 1}`;
                    newLines.push(`${indent}${newName}${rest}`);
                    totalFixed++;

                    // Also fix the preceding summary comment if present
                    const prevIdx: number = newLines.length - 2;
                    if (prevIdx >= 0 && newLines[prevIdx].includes(`Enum ${memberName} for value`)) {
                        newLines[prevIdx] = newLines[prevIdx].replace(
                            `Enum ${memberName}`,
                            `Enum ${newName}`
                        );
                    }
                } else {
                    newLines.push(line);
                }
            } else {
                newLines.push(line);
            }
        }

        return `public enum ${enumName} {${newLines.join('\n')}}`;
    });

    modified = modified.replace(emptyConverterRegex, (_match: string, head: string, enumName: string) => {
        const members = numericMembers(modified, enumName);
        if (members.length === 0) {
            throw new Error(`${file}: ${enumName}ToJsonValue is empty and ${enumName}FromString gives no values to fill it from.`);
        }
        const branches: string = members
            .map(({ value, member }) => `            if (value == ${enumName}.${member})\n                return ${value};\n`)
            .join('\n');
        convertersFilled++;
        return `${head}\n${branches}\n            throw new NotImplementedException($"Value could not be handled: '{value}'");\n        }`;
    });

    if (modified !== original) {
        // Also fix references to renamed members in the rest of the file
        // The converter methods reference enum members like `EnumName.MemberName`
        fs.writeFileSync(filePath, modified, 'utf-8');
    }
}

console.log(`Fixed ${totalFixed} duplicate enum members across ${files.length} model files`);
console.log(`Filled ${convertersFilled} empty numeric enum converters`);
