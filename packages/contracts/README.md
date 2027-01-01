# API Contracts

This package is reserved for generated frontend API types and client artifacts.
The backend OpenAPI specification is the source of truth; this package must not
become a separately maintained API schema.

When generation is introduced, document the tool, version, command, output
policy, and validation in the owning application workflow. Regenerate after API
contract changes and do not edit generated output by hand. No contracts or
generator dependencies are added in this milestone.