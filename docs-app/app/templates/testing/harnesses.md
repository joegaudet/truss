# Harnesses

**Status: Planned.** There are no Truss components yet.

Each Truss component will have a Harnessed harness in `@truss-ts/test-support`. Each harness
extends `TrussHarness`. The base harness reads the state of the host (its `data-state`
attribute) and its text. Tests use the harnesses and the `@harnessed-ts/should` matchers:

```ts
await status.state.should.equal('optimal')
```

`TrussHarness.at(env, selector)` reads any element.
