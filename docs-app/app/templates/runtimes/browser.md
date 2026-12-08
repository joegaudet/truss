# Browser

**Status: Planned.** This runtime is not built yet.

In the browser, CP-SAT runs in WebAssembly. The default port is `or-tools-wasm`.

Threads need the COOP and COEP headers, and these headers can stop some third-party embeds. So
one thread is the default, and threads are an option.

All runtimes compile the same [JSON spec](../features/json-spec.md).
