# Security Policy

## Supported versions

| Version | Supported |
| ------- | --------- |
| 0.1.x (current `main`) | Yes |
| Anything older | No |

## Reporting a vulnerability

Do not open a public issue for a security problem.

Use GitHub's private reporting flow: go to the **Security** tab of this repository and choose **Report a vulnerability**. If that is unavailable, email meghpatel0009@gmail.com with:

- The affected file, tool, or dependency.
- Steps to reproduce, or a proof of concept.
- The impact you believe it has.
- Any suggested fix.

You can expect an acknowledgement within a few days. Please give time for a fix before public disclosure.

## Scope

revshield is a local CLI that sends campaign data to a model provider and writes allocation plans. Useful reports include:

- Secrets (especially `NVIDIA_API_KEY`) leaking into traces, logs, checkpoints, generated CSVs, or archives.
- Verifier bypasses: a plan that violates budget, caps, eligibility, secondary limits, or the `as_of` cutoff being accepted.
- Injection through tool arguments into SQL, file paths (media paths), or shell commands (ffmpeg invocation).
- Evidence reads past the case cutoff (`as_of`) presented as confirmed performance.

## Known, accepted limitations

These are documented design choices, not vulnerabilities:

- The challenge dataset and media are synthetic inputs owned by the challenge; they are not redistributed with this code, and runs point at a local dataset directory instead.
- Model output is nondeterministic: provider-side variance exists even at temperature 0. The deterministic verifier, not the model, is the correctness boundary.
- Free-tier provider degradation (HTTP 429/5xx, degraded functions) is an availability property of the upstream service; the fallback chain and checkpointing handle it operationally.
- `.env` files are local-only operator configuration. They are gitignored and must never be committed or archived.

## Secrets handling

`NVIDIA_API_KEY` is the only secret. It lives in the operator's environment or a local `.env` (repo-root `.env` or `code/.env`, both loaded at startup; `code/.env` wins). Never commit them. `.env` and `.env.*` are ignored; `.env.example` holds dummies only. Model names and endpoints are not secrets.
