# Standards mapping: the ISO and IEEE basis per element

Basis labels: **explicit** means the standard's published text names
the activity; **alignment** means the element implements a discipline
the standard defines; **choice** means the standard leaves the
mechanism open and this element is the standard's own decision. No row
claims an ISO or IEEE document prescribes a message format; none
does.

| Element                                               | Standard(s)                                                                           | Basis     |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------- | --------- |
| Commit as an identified unit of change                | ISO 10007 (configuration identification); IEEE 828                                    | alignment |
| Message grammar (type, scope, footers)                | none; Conventional Commits 1.0.0                                                      | choice    |
| Scope enum as controlled vocabulary                   | ISO 10007 (identification of configuration items); 12207 CM                           | choice    |
| Protected trunk; release baseline                     | ISO 10007 (baseline); IEEE 828; 12207 CM                                              | alignment |
| PR as change record: request, evaluation, disposition | ISO/IEC/IEEE 12207 CM process                                                         | explicit  |
| Review approval as recorded evidence                  | IEEE 1028 (documented review results); 12207                                          | alignment |
| Refs and Closes links (traceability)                  | ISO/IEC/IEEE 29148; ISO 10007                                                         | alignment |
| Revert as a recorded change                           | 12207 (track changes to the baseline); ISO 10007                                      | alignment |
| Squash policy; landed commit from reviewed fields     | 12207 (approved changes recorded into the baseline)                                   | choice    |
| Release tag + manifest of elements                    | 12207 release control; IEEE 828 release management                                    | explicit  |
| Changelog as status record                            | ISO 10007 (status accounting); IEEE 828                                               | alignment |
| Changelog dates YYYY-MM-DD                            | ISO 8601-1:2019, via Keep a Changelog                                                 | explicit  |
| Version algebra (major, minor, patch)                 | none; SemVer 2.0.0                                                                    | choice    |
| Enforcement tooling (lint, hooks, CI)                 | ISO/IEC/IEEE 90003 and ISO 9001 frame (control of changes and documented information) | choice    |
| Pre-release configuration audit                       | ISO 10007 (audit); IEEE 828 (CM auditing); IEEE 1028                                  | alignment |
| Status-accounting report per release                  | ISO 10007; IEEE 828                                                                   | alignment |
| CM plan as a controlled document                      | ISO 10007 (CM planning); IEEE 828 (CM plan)                                           | alignment |

Status caution: IEEE 828-2012 and IEEE 1028-2008 are
Inactive-Reserved. Conformance language anchors on the active ISO
documents; the IEEE texts serve as detailed process references.
