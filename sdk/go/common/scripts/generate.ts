import { execFileSync } from 'child_process';
import * as fs from 'fs';
import * as path from 'path';
import { renderTemplate } from './render-template';

/**
 * Generate one Go module from the committed OpenAPI spec.
 *
 * Run from the module's folder (`pnpm run generate` does this). There are two:
 *
 *   sdk/go         github.com/EulerStream/TikTok-Live-Api/sdk/go        TikTok LIVE only
 *   sdk/go/euler   github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler    everything
 *
 * A module's import path is the repository's address plus the folder it sits in,
 * so neither folder can move. Euler-Api-Sdk is this repository. TikTok-Live-Api is
 * an earlier name of it, which GitHub redirects here for as long as nobody creates
 * another repository under that name. The path is read from go.mod.
 *
 * The folder's sdk.json may name a `specPackage`: a key in spec/packages.json.
 * The spec is then cut down to that package's tags before generation. Without
 * it the module gets the full spec.
 *
 * What this writes (generated/, client.go, openapitools.json) is committed. A Go
 * release is a tag on this repository, so the code has to be in it.
 */

const COMMON_DIR = path.resolve(__dirname, '..');
const REPO_ROOT = path.resolve(COMMON_DIR, '..', '..', '..');
const SPEC_SCRIPTS_DIR = path.join(REPO_ROOT, '.github', 'scripts');

const moduleDir = process.cwd();
const configPath = path.join(moduleDir, 'sdk.json');

if (!fs.existsSync(configPath)) {
    throw new Error(`No sdk.json in ${moduleDir}. Run this from a Go module folder.`);
}

const config: { specPackage?: string } = JSON.parse(fs.readFileSync(configPath, 'utf-8'));
const modulePath = /^module (\S+)$/m.exec(fs.readFileSync(path.join(moduleDir, 'go.mod'), 'utf-8'))?.[1];

if (!modulePath) {
    throw new Error(`No module line in ${moduleDir}/go.mod.`);
}

function run(command: string, args: string[]): void {
    execFileSync(command, args, { cwd: moduleDir, stdio: 'inherit' });
}

// 1. Spec: copy, normalize, and cut down to this module's tags if it has any.
const buildSpec = path.join(moduleDir, 'build', 'openapi.json');
fs.mkdirSync(path.dirname(buildSpec), { recursive: true });
fs.copyFileSync(path.join(REPO_ROOT, 'spec', 'openapi.json'), buildSpec);
run('python3', [path.join(SPEC_SCRIPTS_DIR, 'normalize_spec.py'), buildSpec]);
if (config.specPackage) {
    run('python3', [
        path.join(SPEC_SCRIPTS_DIR, 'filter_spec.py'),
        buildSpec,
        path.join(REPO_ROOT, 'spec', 'packages.json'),
        config.specPackage,
    ]);
}

// 2. Generate. openapi-generator-cli reads its version pin from the working
//    directory, so the shared pin is copied in. The generated go.mod and go.sum
//    go: the code is a package of this module, not a module of its own.
fs.copyFileSync(path.join(COMMON_DIR, 'openapitools.json'), path.join(moduleDir, 'openapitools.json'));
const generatedDir = path.join(moduleDir, 'generated');
fs.rmSync(generatedDir, { recursive: true, force: true });
run('npx', [
    'openapi-generator-cli', 'generate',
    '-i', buildSpec, '-g', 'go', '-o', generatedDir,
    `--additional-properties=packageName=eulerapi,moduleName=${modulePath}`,
]);
fs.rmSync(path.join(generatedDir, 'go.mod'), { force: true });
fs.rmSync(path.join(generatedDir, 'go.sum'), { force: true });

// 3. Fix the enum constants and render the client wrapper.
run('npx', ['tsx', path.join(COMMON_DIR, 'scripts', 'fix-enum-conflicts.ts'), generatedDir]);
renderTemplate(moduleDir, modulePath);
