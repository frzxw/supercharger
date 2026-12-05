# Notice

The MIT license in [LICENSE](LICENSE) covers only the original work of this repository: the repo
tooling, templates, documentation, and every skill marked `original` in a plugin's `THIRD_PARTY.md`.

Many skills here come from other projects. Each keeps its own license and copyright. They are not
relicensed by this repository.

- Per plugin, `plugins/<plugin>/THIRD_PARTY.md` lists every skill with its source repository, the
  commit it was taken from, and its license.
- The upstream license texts are kept next to the skills, in `plugins/<plugin>/LICENSES/` and in a
  skill's own `licenses/` folder.
- Plugin manifests set `license` to `SEE LICENSE IN THIRD_PARTY.md` for this reason.

If you reuse a skill, check its row first. Some upstream licenses (Apache-2.0, AGPL-3.0) add
conditions that MIT does not.

If an attribution is wrong or missing, open an issue and it will be corrected.
