# Security policy

## Scope

Skills are instructions for an AI agent, and some bundle scripts. A skill that makes an agent run
untrusted code, leak a secret, or skip a safety check is a security bug. So is a script that does
unsafe things with its input.

## Reporting

Report privately through the repository's Security tab ("Report a vulnerability"). Do not open a
public issue for it. Include the skill path, what an agent or a user could be made to do, and the
steps to reproduce.

You can expect a first reply within 7 days. This is a one-maintainer project, so there is no
service-level guarantee beyond that.

## Supported versions

Only the latest release and the `main` branch receive fixes.

## Third-party skills

Vendored skills are copies of upstream projects. If the flaw is in the upstream text, report it
there too; this repository will pick up the fix on the next sync.
