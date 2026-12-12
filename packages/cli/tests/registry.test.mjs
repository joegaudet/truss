// The registry of this repo: copy.config.json gives the packages of Truss that a user can own,
// and a copy of each one has every file that it imports. Now it is only the spec. The model
// builder and the rules packages join it when they land.
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { existsSync, mkdtempSync, readFileSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { buildRegistry } from '../lib/build-registry.mjs'
import { run } from '../lib/copy.mjs'

const pkg = join(dirname(fileURLToPath(import.meta.url)), '..')
const root = join(pkg, '../..')
const version = dir => JSON.parse(readFileSync(join(root, dir, 'package.json'), 'utf8')).version
const outDir = mkdtempSync(join(tmpdir(), 'truss-registry-'))
const manifest = buildRegistry({ configFile: join(pkg, 'copy.config.json'), outDir })

/** Runs the CLI on the registry of this test, and returns the exit code and the output. */
async function cli(argv, io = {}) {
  let out = ''
  const code = await run(argv, {
    registryDir: outDir,
    isTTY: false,
    stdout: text => (out += text),
    stderr: text => (out += text),
    install: () => assert.fail('the spec has no npm dependencies'),
    ...io,
  })
  return { code, out }
}

test('the registry has the spec, and not the test support', () => {
  assert.deepEqual(Object.keys(manifest.items), ['spec'])
  assert.equal(manifest.command, 'truss')
  assert.equal(manifest.config, 'truss.json')
  assert.equal(manifest.path, 'app/truss')
  assert.equal(manifest.version, version('packages/cli'))
})

test('the CLI has the version of the packages that it copies (the fixed group)', () => {
  assert.equal(manifest.version, version('packages/spec'))
})

test('each file of each item is in the registry', () => {
  for (const [name, item] of Object.entries(manifest.items)) {
    for (const file of item.files)
      assert.ok(existsSync(join(outDir, 'files', file)), `${name}: ${file}`)
    for (const other of item.registryDependencies)
      assert.ok(manifest.items[other], `${name}: ${other}`)
    for (const dependency of item.dependencies) {
      assert.ok(manifest.dependencies[dependency], `${name}: ${dependency}`)
    }
  }
})

test('the spec item is the source of @truss-ts/spec, in its own folder', () => {
  assert.deepEqual(manifest.items.spec, {
    package: '@truss-ts/spec',
    files: ['spec/index.ts'],
    registryDependencies: [],
    dependencies: [],
  })
  assert.equal(
    readFileSync(join(outDir, 'files/spec/index.ts'), 'utf8'),
    readFileSync(join(root, 'packages/spec/src/index.ts'), 'utf8'),
  )
})

test('list shows the items', async () => {
  assert.deepEqual(await cli(['list']), { code: 0, out: 'spec\n' })
})

test('add spec copies the spec into app/truss and writes truss.json', async () => {
  const cwd = mkdtempSync(join(tmpdir(), 'truss-app-'))
  writeFileSync(join(cwd, 'package.json'), JSON.stringify({ name: 'my-app' }))
  const { code, out } = await cli(['add', 'spec'], { cwd })
  assert.equal(code, 0, out)
  assert.equal(
    readFileSync(join(cwd, 'app/truss/spec/index.ts'), 'utf8'),
    readFileSync(join(outDir, 'files/spec/index.ts'), 'utf8'),
  )
  const record = JSON.parse(readFileSync(join(cwd, 'truss.json'), 'utf8'))
  assert.equal(record.path, 'app/truss')
  assert.deepEqual(Object.keys(record.files), ['spec/index.ts'])
  assert.match(out, /Created app\/truss\/spec\/index\.ts/)
})
