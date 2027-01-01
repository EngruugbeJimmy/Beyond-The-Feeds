# Provider Abstractions

AI models, ingestion sources, and storage backends will evolve independently of
editorial workflows. Keep those replaceable without building a speculative
plugin platform.

## Principles

- Define the smallest application-owned interface needed by a real use case.
- Pass domain-level inputs and return normalized results; keep vendor SDK
  objects and provider-specific response formats inside adapters.
- Keep provider selection, credentials, timeouts, retry policy, and error
  translation at the integration boundary.
- Make external calls observable and handle timeouts, rate limits, partial
  failure, and retry safety explicitly.
- Preserve provenance needed by editorial review, such as provider/model,
  source identifiers, timestamps, and relevant generation settings, subject to
  privacy and retention requirements.
- Test application behavior against the interface and test adapters separately
  with isolated fixtures or provider test environments.
- Add a second implementation before generalizing an abstraction beyond its
  demonstrated needs.

Do not leak provider credentials into browser code, logs, generated API
contracts, or checked-in configuration. Provider choice and data retention
policy require a separate decision when integrations are implemented.