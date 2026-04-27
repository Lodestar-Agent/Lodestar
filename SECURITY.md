# Security Policy

## Supported versions

Lodestar follows [SemVer](https://semver.org). Security fixes are backported to the latest minor release line.

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |

## Reporting a vulnerability

If you believe you've found a security vulnerability in Lodestar, please **do not open a public issue**.

Instead, please open a [GitHub security advisory](https://github.com/jamdac/lodestar/security/advisories/new) on this repository, or contact the maintainer directly via the email listed on the GitHub profile.

We aim to respond within 5 business days. Once the issue is confirmed, we will:

1. Acknowledge receipt
2. Investigate and propose a fix
3. Coordinate a release timeline with you
4. Credit you in the changelog (unless you prefer to remain anonymous)

## Scope

The Lodestar codebase processes user input and makes outbound calls to LLM APIs. Reports we particularly care about:

- Input handling that could exfiltrate environment variables or secrets
- Prompt injection vectors that compromise downstream agent behavior in unexpected ways
- Any path where Lodestar could be used to abuse a user's API quota
- Insecure defaults in the HTTP server adapter

Out of scope: model behavior issues (those go to Anthropic), generic prompt injection from user-supplied input fields (this is inherent to LLM apps), and rate-limiting of the public HTTP adapter (it's intended for local/private use).
