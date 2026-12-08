import { describe, expect, it } from 'vitest'
import { SPEC_VERSION } from '@truss-ts/spec'

describe('SPEC_VERSION', () => {
  it('is version 1 of the JSON spec', () => {
    expect(SPEC_VERSION).toBe(1)
  })
})
