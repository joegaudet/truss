import { ComponentHarness, Harness, testId } from '@harnessed-ts/core'
import type { EnvConfig, Selector } from '@harnessed-ts/core'

/**
 * The base of the Truss harnesses. Each component harness extends it and sets its own host
 * with `@Harness({ host })`. The base reads the state of the host (its `data-state` attribute)
 * and its text.
 *
 * The base itself finds `data-test-truss` (or the test id attribute of the driver).
 * `TrussHarness.at(env, selector)` reads any element.
 */
@Harness({ host: testId('truss') })
export class TrussHarness extends ComponentHarness {
  /** A harness of this class on the element of `host`, in place of the host of the class. */
  static at<T extends TrussHarness>(
    this: new (env: EnvConfig, parentScope?: readonly Selector[]) => T,
    env: EnvConfig,
    host: Selector,
    parentScope: readonly Selector[] = [],
  ): T {
    const harness = new this(env, parentScope)
    harness._scope = [...parentScope, host]
    return harness
  }

  /** The `data-state` attribute of the host, or null. */
  async state(): Promise<string | null> {
    return this.self.attribute('data-state')
  }

  /** The text of the host, without the white space at the ends. */
  async text(): Promise<string> {
    return (await this.self.text()).trim()
  }
}
