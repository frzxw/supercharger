# Configuration audit: pre-release

Run before tagging. The release stops on any mismatch; the audit
verifies the release matches its records (ISO 10007 configuration
audit; IEEE 828 CM auditing).

- [ ] The tag will point at the tree that was reviewed and tested.
- [ ] The changelog section for this version lists exactly the
      user-visible changes in the commit range since the last tag.
- [ ] Version fields agree everywhere they appear (package.json,
      Cargo.toml, manifest file, docs) and equal the tag.
- [ ] The release manifest lists every component in the release
      with its version.
- [ ] Every merged PR in range has a recorded disposition and a
      linked issue or an explained absence.
- [ ] No variance in range lacks its restoring follow-up.
- [ ] Reverts in range are reflected in the changelog (Removed or
      Fixed) and in the status-accounting report.
- [ ] The status-accounting report for this release is filled in.
- [ ] Dates use ISO 8601 (YYYY-MM-DD).
