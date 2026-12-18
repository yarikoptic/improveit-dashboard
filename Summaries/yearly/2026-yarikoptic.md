# yarikoptic in 2026: a year of codespell PRs

*Generated 2026-12-18 from `data/repositories.json`, with the state of every PR touched in 2026 refreshed live from the GitHub API. The dashboard data includes the full re-discovery run of 2026-12-18, which recovered 34 PRs that the incremental search had missed since September. Renamed/moved repositories (e.g. google/A2UI → a2ui-project/a2ui) are counted once.*

**@yarikoptic did not approve since I think there is a problem with discovery now**

> *Update 2026-12-18:* the problem was real. The incremental search skipped every PR updated on the day of the previous run, and the update runs every 6 hours. It is fixed in 21cbd12, and a full re-discovery run added the missing PRs. All numbers below are regenerated.

[< Back to Dashboard](../../README.md) · [yarikoptic report](../../READMEs/yarikoptic.md)

## One-sentence summary

In 2026 yarikoptic opened 170 codespell/shellcheck PRs across 162 repositories, got 69 merged (57 new ones in a median of 5.5d, plus 12 backlog PRs that waited a median of 459d), saw 75 closed unmerged (of which 16 were adopted anyway by maintainers and 11 died without a word), left 9 maintainer requests from 2026 unanswered (15 in total), and 68 of this year's PRs still sit with zero human response.

## Headline numbers

| Metric                                                  | Value                                           |
| ------------------------------------------------------- | ----------------------------------------------- |
| New PRs opened in 2026                                  | 170 (168 codespell, 2 shellcheck)               |
| Repositories touched by new PRs                         | 162                                             |
| … merged                                                | 57 (34%)                                        |
| … closed unmerged                                       | 38 (22%)                                        |
| … still open                                            | 75 (44%), 68 of them never got a human response |
| PRs merged during 2026 (any age)                        | 69 = 57 from 2026 + 12 from the backlog         |
| PRs closed unmerged during 2026 (any age)               | 75 = 38 from 2026 + 37 from the backlog         |
| … "merged in spirit" (maintainer applied it themselves) | 16                                              |
| Median time to merge, 2026-opened PRs                   | 5.5d (mean 26d, max 240d)                       |
| Median time to merge, backlog PRs merged in 2026        | 459d (oldest: 950d)                             |
| Median time to first human response, 2026 PRs           | 1.8d (93 PRs responded to, 77 never)            |
| Maintainer requests yarikoptic never answered           | 9 from 2026 + 6 older, all still open           |
| Total open PRs at year end (all years)                  | 239                                             |

## Month by month

"…" columns describe the fate (as of 2026-12-18) of PRs opened that month. The last two columns count merges/closes that happened in the month regardless of PR age.

| Month     | Opened | …merged | …closed | …still open | Merged (any age) | Closed (any age) |
| --------- | ------ | ------- | ------- | ----------- | ---------------- | ---------------- |
| 2026-01   | 9      | 3       | 5       | 1           | 4                | 3                |
| 2026-02   | 15     | 4       | 3       | 8           | 2                | 3                |
| 2026-03   | 23     | 11      | 6       | 6           | 10               | 6                |
| 2026-04   | 19     | 8       | 5       | 6           | 6                | 8                |
| 2026-05   | 18     | 9       | 3       | 6           | 12               | 5                |
| 2026-06   | 9      | 3       | 3       | 3           | 7                | 9                |
| 2026-07   | 12     | 2       | 2       | 8           | 2                | 7                |
| 2026-08   | 23     | 9       | 6       | 8           | 7                | 6                |
| 2026-09   | 7      | 2       | 0       | 5           | 5                | 5                |
| 2026-10   | 7      | 2       | 1       | 4           | 3                | 4                |
| 2026-11   | 10     | 2       | 2       | 6           | 6                | 13               |
| 2026-12   | 18     | 2       | 2       | 14          | 5                | 6                |
| **Total** | 170    | 57      | 38      | 75          | 69               | 75               |

@yarikoptic looked at numbers and said 

> nah -- there were more than that open, so we must be missing some

> *Update 2026-12-18:* correct. The previous version of this table showed 136 PRs, with only 2 in November and 1 in December.

The spring was busy (March to May: 60 PRs) with a second burst in August (23). September was quiet, but October to December added another 35 PRs, while maintainers kept closing the backlog (28 closes in Sep–Dec, 19 merges).

## How long until merge?

| Time to merge  | 2026-opened PRs | Older PRs | All |
| -------------- | --------------- | --------- | --- |
| under 1 day    | 17              | 0         | 17  |
| 1 to 7 days    | 15              | 0         | 15  |
| 1 to 4 weeks   | 14              | 0         | 14  |
| 1 to 3 months  | 6               | 1         | 7   |
| 3 to 12 months | 5               | 4         | 9   |
| over 1 year    | 0               | 7         | 7   |
| **Median**     | 5.5d            | 459d      | 11d |

17 of the 57 new PRs that merged did so within 24 hours; 32 within a week. If a 2026 PR was not merged within a month, it mostly was not merged at all: only 11 merged after more than 30 days.

### Fastest merges

| PR                                                                                                       | Time to merge | Merged by      |
| -------------------------------------------------------------------------------------------------------- | ------------- | -------------- |
| [ReproNim/ReproInventory#39](https://github.com/ReproNim/ReproInventory/pull/39)                         | 2min          | likeajumprope  |
| [stamped-principles/stamped-examples#26](https://github.com/stamped-principles/stamped-examples/pull/26) | 2min          | yarikoptic     |
| [con/open-brain-consent#145](https://github.com/con/open-brain-consent/pull/145)                         | 8min          | yarikoptic     |
| [brainiak/rt-cloud#103](https://github.com/brainiak/rt-cloud/pull/103)                                   | 18min         | mihaic         |
| [SpikeInterface/spikeinterface-gui#269](https://github.com/SpikeInterface/spikeinterface-gui/pull/269)   | 27min         | alejoe91       |
| [nipreps/petprep#329](https://github.com/nipreps/petprep/pull/329)                                       | 1h            | mnoergaard     |
| [flyteorg/flyte#7104](https://github.com/flyteorg/flyte/pull/7104)                                       | 2h            | pingsutw       |
| [libfuse/pyfuse3#132](https://github.com/libfuse/pyfuse3/pull/132)                                       | 5h            | ThomasWaldmann |

6 of the 2026 merges were self-merges in own/affiliated repos ([con/eval-under#3](https://github.com/con/eval-under/pull/3), [con/open-brain-consent#145](https://github.com/con/open-brain-consent/pull/145), [dandi/dandi-cli#1853](https://github.com/dandi/dandi-cli/pull/1853), [datalad/datalad#7810](https://github.com/datalad/datalad/pull/7810), [spatialtopology/spacetop-prep#122](https://github.com/spatialtopology/spacetop-prep/pull/122), [stamped-principles/stamped-examples#26](https://github.com/stamped-principles/stamped-examples/pull/26)). The most frequent external mergers were alejoe91 (3), bpinsard (2), jrapin (2), pingsutw (2), GeiserX (1).

### Biggest merged PRs

| PR                                                                                   | Files | +/−       | Time to merge |
| ------------------------------------------------------------------------------------ | ----- | --------- | ------------- |
| [canlab/CanlabCore#53](https://github.com/canlab/CanlabCore/pull/53)                 | 259   | +485/−433 | 941d          |
| [grobidOrg/grobid#1365](https://github.com/grobidOrg/grobid/pull/1365)               | 83    | +275/−234 | 88d           |
| [apache/devlake#8761](https://github.com/apache/devlake/pull/8761)                   | 67    | +174/−107 | 7.9d          |
| [charmoniumQ/PROBE#169](https://github.com/charmoniumQ/PROBE/pull/169)               | 56    | +144/−136 | 32d           |
| [brainiak/rt-cloud#103](https://github.com/brainiak/rt-cloud/pull/103)               | 49    | +119/−90  | 18min         |
| [rave-ieeg/rave-pipelines#189](https://github.com/rave-ieeg/rave-pipelines/pull/189) | 46    | +91/−60   | 1.2d          |
| [beartype/beartype#645](https://github.com/beartype/beartype/pull/645)               | 38    | +97/−58   | 10h           |
| [dandi/dandi-cli#1853](https://github.com/dandi/dandi-cli/pull/1853)                 | 38    | +303/−303 | 14d           |

### Backlog PRs finally merged in 2026

12 PRs opened in earlier years were merged this year, four of them after more than two years. Two of them ([stratusadv/dandy#75](https://github.com/stratusadv/dandy/pull/75), [apptainer/apptainer-userdocs#342](https://github.com/apptainer/apptainer-userdocs/pull/342)) needed a rebase or DCO sign-off first, which was delivered within a day of the ping.

| PR                                                                                                     | Opened     | Merged     | Age at merge | Merged by         |
| ------------------------------------------------------------------------------------------------------ | ---------- | ---------- | ------------ | ----------------- |
| [brainlife/abcd-spec#34](https://github.com/brainlife/abcd-spec/pull/34)                               | 2024-04-18 | 2026-11-25 | 950d         | francopestilli    |
| [canlab/CanlabCore#53](https://github.com/canlab/CanlabCore/pull/53)                                   | 2023-11-28 | 2026-06-26 | 941d         | torwager          |
| [gogs/gogs#7514](https://github.com/gogs/gogs/pull/7514)                                               | 2023-07-24 | 2026-01-31 | 922d         | unknwon           |
| [spatialtopology/spacetop-prep#122](https://github.com/spatialtopology/spacetop-prep/pull/122)         | 2024-11-06 | 2026-12-16 | 770d         | yarikoptic        |
| [jonbmartin/pulpy#26](https://github.com/jonbmartin/pulpy/pull/26)                                     | 2024-12-03 | 2026-09-04 | 640d         | jonbmartin        |
| [apptainer/apptainer-userdocs#342](https://github.com/apptainer/apptainer-userdocs/pull/342)           | 2025-06-22 | 2026-10-12 | 478d         | DrDaveD           |
| [v4l2loopback/v4l2loopback#650](https://github.com/v4l2loopback/v4l2loopback/pull/650)                 | 2025-09-09 | 2026-11-22 | 439d         | umlaeute          |
| [p2p-ld/numpydantic#54](https://github.com/p2p-ld/numpydantic/pull/54)                                 | 2025-08-06 | 2026-08-01 | 360d         | sneakers-the-rat  |
| [UNFmontreal/forbids#69](https://github.com/UNFmontreal/forbids/pull/69)                               | 2025-10-01 | 2026-03-16 | 166d         | bpinsard          |
| [SpikeInterface/spikeinterface-gui#215](https://github.com/SpikeInterface/spikeinterface-gui/pull/215) | 2025-11-24 | 2026-03-13 | 109d         | alejoe91          |
| [stratusadv/dandy#75](https://github.com/stratusadv/dandy/pull/75)                                     | 2025-11-21 | 2026-02-20 | 92d          | nathanjstratusadv |
| [kestra-io/kestra#12912](https://github.com/kestra-io/kestra/pull/12912)                               | 2025-11-12 | 2026-01-15 | 64d          | loicmathieu       |

## Cohort comparison: is 2026 different?

| Cohort (created) | PRs | Merged | Merge rate | Closed | Still open | Median time to merge |
| ---------------- | --- | ------ | ---------- | ------ | ---------- | -------------------- |
| 2021             | 7   | 7      | 100%       | 0      | 0          | 19h                  |
| 2022             | 14  | 13     | 93%        | 0      | 1          | 14h                  |
| 2023             | 353 | 236    | 67%        | 66     | 51         | 3.5d                 |
| 2024             | 223 | 119    | 53%        | 54     | 50         | 3.7d                 |
| 2025             | 218 | 114    | 52%        | 42     | 62         | 2.3d                 |
| 2026             | 170 | 57     | 34%        | 38     | 75         | 5.5d                 |

The 2026 cohort's merge rate (34%) is well below previous years, but 44% of it is still open and the oldest 2026 PRs are under a year old, so it will keep converting slowly the way older cohorts do (12 backlog merges this year alone). Still, the median time to merge for merged PRs crept up from about 2 to 3.5 days in 2023 to 2025 to 5.5d.

## The 75 PRs closed unmerged in 2026

Who clicked close: maintainers 61, bots 7, yarikoptic 7. Grouped by what actually happened:

#### Adopted anyway (merged in spirit) (16)

| PR                                                                                           | Opened     | Closed     | Note                                                                                         |
| -------------------------------------------------------------------------------------------- | ---------- | ---------- | -------------------------------------------------------------------------------------------- |
| [EpicGames/lore#68](https://github.com/EpicGames/lore/pull/68)                               | 2026-06-24 | 2026-12-08 | approved, then closed by bot as "closed by mirrored commit" (landed internally)              |
| [cosanlab/py-feat#207](https://github.com/cosanlab/py-feat/pull/207)                         | 2024-02-26 | 2026-05-03 | re-applied by maintainer in #290 with Co-Authored-By credit                                  |
| [pyinfra-dev/pyinfra#1431](https://github.com/pyinfra-dev/pyinfra/pull/1431)                 | 2025-08-12 | 2026-06-11 | shellcheck re-derived by maintainer in #1827                                                 |
| [linkml/PyShEx#91](https://github.com/linkml/PyShEx/pull/91)                                 | 2024-11-22 | 2026-10-11 | typo fixes re-applied in #111 with co-author credit                                          |
| [Leaflet/Leaflet#10021](https://github.com/Leaflet/Leaflet/pull/10021)                       | 2025-12-21 | 2026-11-09 | maintainer ran codespell on v2 main and fixed typos themselves                               |
| [Old-Man-Programmer/tree#27](https://github.com/Old-Man-Programmer/tree/pull/27)             | 2026-01-12 | 2026-03-16 | typos corrected by author, no CI wanted                                                      |
| [aces/EEG2BIDS#121](https://github.com/aces/EEG2BIDS/pull/121)                               | 2024-02-12 | 2026-07-16 | config and CI concerns moved to #133                                                         |
| [PyAV-Org/PyAV#2201](https://github.com/PyAV-Org/PyAV/pull/2201)                             | 2026-03-16 | 2026-03-16 | superseded by maintainer PR #2202                                                            |
| [google/styleguide#951](https://github.com/google/styleguide/pull/951)                       | 2025-11-14 | 2026-10-14 | typo fixes landed internally; CI not wanted                                                  |
| [fradav/quarto-revealjs-animate#4](https://github.com/fradav/quarto-revealjs-animate/pull/4) | 2025-02-17 | 2026-12-12 | "out of scope, but thanks for the typo"                                                      |
| [schappim/macOCR#37](https://github.com/schappim/macOCR/pull/37)                             | 2024-07-21 | 2026-04-20 | config and workflow adapted on master with credit                                            |
| [SPAROntologies/cito#7](https://github.com/SPAROntologies/cito/pull/7)                       | 2026-01-31 | 2026-09-03 | codespell integrated by maintainers, PR had conflicts                                        |
| [photoprism/photoprism-docs#191](https://github.com/photoprism/photoprism-docs/pull/191)     | 2025-01-06 | 2026-07-28 | every typo fixed independently before review                                                 |
| [Pagefind/pagefind#1028](https://github.com/Pagefind/pagefind/pull/1028)                     | 2026-03-03 | 2026-04-05 | no CI wanted; maintainer fixing the highlighted typos                                        |
| [authelia/authelia#11607](https://github.com/authelia/authelia/pull/11607)                   | 2026-04-01 | 2026-04-01 | maintainer took over to adapt to lefthook/reviewdog                                          |
| [boyter/lc#53](https://github.com/boyter/lc/pull/53)                                         | 2026-10-20 | 2026-12-13 | lc 2.0 replaced the code; config and remaining fixes landed in c66f6a1 with changelog credit |

#### Switched to crate-ci/typos (2)

| PR                                                                                       | Opened     | Closed     | Note                                                   |
| ---------------------------------------------------------------------------------------- | ---------- | ---------- | ------------------------------------------------------ |
| [fastapi/sqlmodel#588](https://github.com/fastapi/sqlmodel/pull/588)                     | 2023-04-26 | 2026-05-05 | adopted crate-ci/typos pre-commit hook instead (#1899) |
| [BIC-MNI/mni-7t-dicom-to-bids#7](https://github.com/BIC-MNI/mni-7t-dicom-to-bids/pull/7) | 2025-08-28 | 2026-07-04 | went with crate-ci/typos (#16)                         |

#### Declined: tool not wanted (25)

| PR                                                                                                                   | Opened     | Closed     | Note                                                                                    |
| -------------------------------------------------------------------------------------------------------------------- | ---------- | ---------- | --------------------------------------------------------------------------------------- |
| [entireio/cli#357](https://github.com/entireio/cli/pull/357)                                                         | 2026-02-16 | 2026-02-16 | not changing CI workflow                                                                |
| [ESIPFed/science-on-schema.org#286](https://github.com/ESIPFed/science-on-schema.org/pull/286)                       | 2026-06-16 | 2026-06-16 | no need; declined even a typo-only PR                                                   |
| [K-Dense-AI/scientific-agent-skills#123](https://github.com/K-Dense-AI/scientific-agent-skills/pull/123)             | 2026-04-06 | 2026-07-25 | 52 hits, 1 real typo; false-positive ratio too high                                     |
| [arp242/goatcounter#926](https://github.com/arp242/goatcounter/pull/926)                                             | 2026-08-26 | 2026-08-27 | ok with occasional typos; no Python in CI                                               |
| [quarto-dev/quarto#576](https://github.com/quarto-dev/quarto/pull/576)                                               | 2024-10-17 | 2026-10-22 | no need for typo checking                                                               |
| [harbor-framework/terminal-bench-science#1542](https://github.com/harbor-framework/terminal-bench-science/pull/1542) | 2026-08-21 | 2026-11-11 | scientific terms too dense; typos covered by rubric                                     |
| [awslabs/open-data-registry#2991](https://github.com/awslabs/open-data-registry/pull/2991)                           | 2026-01-07 | 2026-06-10 | not accepting this type of change; a fix altered a correct name                         |
| [cmusatyalab/openface#470](https://github.com/cmusatyalab/openface/pull/470)                                         | 2026-07-15 | 2026-07-15 | no workflow, but would accept a typo-only PR                                            |
| [chaoss/grimoirelab#830](https://github.com/chaoss/grimoirelab/pull/830)                                             | 2026-03-13 | 2026-03-13 | no workflow wanted; typo-only #831 opened instead (still open)                          |
| [open-retina/open-retina#155](https://github.com/open-retina/open-retina/pull/155)                                   | 2025-09-15 | 2026-11-05 | "decided to live with occasional typos"                                                 |
| [rave-ieeg/ravecore#2](https://github.com/rave-ieeg/ravecore/pull/2)                                                 | 2026-08-24 | 2026-11-09 | uses spelling::spell_check_package() for CRAN                                           |
| [tabulator-tables/tabulator#4707](https://github.com/tabulator-tables/tabulator/pull/4707)                           | 2025-03-05 | 2026-09-29 | not something they want to integrate                                                    |
| [pulse2percept/pulse2percept#616](https://github.com/pulse2percept/pulse2percept/pull/616)                           | 2024-05-05 | 2026-08-06 | keep CI lean; decided after 2 years                                                     |
| [dbpedia/databus#174](https://github.com/dbpedia/databus/pull/174)                                                   | 2024-02-11 | 2026-11-11 | no Python tool in a JS project                                                          |
| [pyparsing/pyparsing#540](https://github.com/pyparsing/pyparsing/pull/540)                                           | 2024-02-14 | 2026-08-03 | "will do better at spell-checking in future"                                            |
| [caddyserver/caddy#6872](https://github.com/caddyserver/caddy/pull/6872)                                             | 2025-03-04 | 2026-03-01 | "not that picky about spelling"; closed as inactive after 1 year of silence             |
| [oasis-tcs/sarif-spec#787](https://github.com/oasis-tcs/sarif-spec/pull/787)                                         | 2026-07-20 | 2026-08-07 | called the PR "spam"                                                                    |
| [a2ui-project/a2ui#822](https://github.com/a2ui-project/a2ui/pull/822)                                               | 2026-03-12 | 2026-07-26 | policy: PRs must address an existing issue                                              |
| [brain-score/vision#1987](https://github.com/brain-score/vision/pull/1987)                                           | 2025-08-21 | 2026-06-12 | closed without comment; question why went unanswered                                    |
| [arp242/zstd#6](https://github.com/arp242/zstd/pull/6)                                                               | 2026-08-28 | 2026-08-28 | closed without comment (same day)                                                       |
| [openclaw/openclaw#1692](https://github.com/openclaw/openclaw/pull/1692)                                             | 2026-01-25 | 2026-01-31 | one fix hit an intentional example typo; not worth reincarnating                        |
| [NAU-CCL/Epymorph#333](https://github.com/NAU-CCL/Epymorph/pull/333)                                                 | 2026-12-16 | 2026-12-16 | want to integrate dev tools "in our own way"; typo-commit request unanswered            |
| [alphaXiv/OpenResearch#1254](https://github.com/alphaXiv/OpenResearch/pull/1254)                                     | 2026-12-01 | 2026-12-01 | "there were no spelling mistakes to fix" (closed same day)                              |
| [biopragmatics/curies#253](https://github.com/biopragmatics/curies/pull/253)                                         | 2026-11-12 | 2026-11-12 | "Not considering PRs with AI"; script-only resubmission #254 merged next day without CI |
| [libguestfs/libguestfs#415](https://github.com/libguestfs/libguestfs/pull/415)                                       | 2026-11-25 | 2026-11-27 | CI not worth it; would accept typo-only PRs                                             |

#### Stale / codebase moved on / stale-bot (13)

| PR                                                                                                                 | Opened     | Closed     | Note                                                                |
| ------------------------------------------------------------------------------------------------------------------ | ---------- | ---------- | ------------------------------------------------------------------- |
| [potpie-ai/potpie#407](https://github.com/potpie-ai/potpie/pull/407)                                               | 2025-05-22 | 2026-02-23 | never picked up, went stale                                         |
| [zylon-ai/private-gpt#2191](https://github.com/zylon-ai/private-gpt/pull/2191)                                     | 2025-12-28 | 2026-05-29 | major rewrite; invited to reopen                                    |
| [zylon-ai/private-gpt#2229](https://github.com/zylon-ai/private-gpt/pull/2229)                                     | 2026-05-30 | 2026-06-01 | resubmission, closed again for the same rewrite                     |
| [a2ui-project/a2ui#546](https://github.com/a2ui-project/a2ui/pull/546)                                             | 2026-01-25 | 2026-03-11 | stale with conflicts (resubmitted as #822, also declined)           |
| [datalab-to/marker#961](https://github.com/datalab-to/marker/pull/961)                                             | 2025-12-22 | 2026-11-04 | Marker 2.0 architecture change                                      |
| [prusa3d/PrusaSlicer#10529](https://github.com/prusa3d/PrusaSlicer/pull/10529)                                     | 2023-05-10 | 2026-11-24 | refactored codebase; closed after 3.5 years                         |
| [harbor-framework/harbor#2731](https://github.com/harbor-framework/harbor/pull/2731)                               | 2026-08-13 | 2026-11-18 | asked to split into two PRs (missed), then closed for conflicts     |
| [derailed/k9s#3719](https://github.com/derailed/k9s/pull/3719)                                                     | 2025-12-12 | 2026-01-20 | stale bot, zero human response                                      |
| [duckdb/duckdb#19817](https://github.com/duckdb/duckdb/pull/19817)                                                 | 2025-11-17 | 2026-04-18 | LGTM from maintainer, then stale-bot closed it                      |
| [mlflow/mlflow#10683](https://github.com/mlflow/mlflow/pull/10683)                                                 | 2023-12-13 | 2026-12-12 | stale bot after 1094 days (DCO never resolved)                      |
| [github/github-mcp-server#1072](https://github.com/github/github-mcp-server/pull/1072)                             | 2025-09-09 | 2026-07-02 | stale bot; "we will get back to it" never happened                  |
| [harbor-framework/terminal-bench-science#919](https://github.com/harbor-framework/terminal-bench-science/pull/919) | 2026-08-11 | 2026-08-21 | asked to fix static checks, closed 9 days later (replaced by #1542) |
| [mermaid-js/mermaid#5294](https://github.com/mermaid-js/mermaid/pull/5294)                                         | 2024-02-16 | 2026-06-01 | changes requested Feb 2024 never addressed; closed Jun 2026         |

#### Closed by yarikoptic himself (7)

| PR                                                                       | Opened     | Closed     | Note                                                    |
| ------------------------------------------------------------------------ | ---------- | ---------- | ------------------------------------------------------- |
| [pypa/hatch#1726](https://github.com/pypa/hatch/pull/1726)               | 2024-09-18 | 2026-01-27 | refreshed, found no typos left, closed                  |
| [nilearn/poia#9](https://github.com/nilearn/poia/pull/9)                 | 2026-02-24 | 2026-02-24 | wrong target repo                                       |
| [readthedocs/common#212](https://github.com/readthedocs/common/pull/212) | 2024-03-08 | 2026-04-01 | approved Jul 2025, never merged; replaced by #294       |
| [fsfe/reuse-tool#1283](https://github.com/fsfe/reuse-tool/pull/1283)     | 2026-04-26 | 2026-04-27 | project moved to Codeberg                               |
| [pleiszenburg/refuse#36](https://github.com/pleiszenburg/refuse/pull/36) | 2023-03-29 | 2026-09-10 | dead project                                            |
| [gc3pie/gc3pie#673](https://github.com/gc3pie/gc3pie/pull/673)           | 2023-01-09 | 2026-09-10 | dead project ("so it doesn't hang dead over our heads") |
| [flyteorg/flyte#7121](https://github.com/flyteorg/flyte/pull/7121)       | 2026-03-31 | 2026-05-29 | v2 branch gone; resubmitted as #7463 (merged in 2 days) |

#### Closed silently, no human comment (11)

| PR                                                                                                 | Opened     | Closed     | Note                                  |
| -------------------------------------------------------------------------------------------------- | ---------- | ---------- | ------------------------------------- |
| [IHTSDO/sct-browser-frontend#89](https://github.com/IHTSDO/sct-browser-frontend/pull/89)           | 2025-12-01 | 2026-11-26 | closed without a single human comment |
| [MRI-Lab-Graz/prism-studio#37](https://github.com/MRI-Lab-Graz/prism-studio/pull/37)               | 2026-04-18 | 2026-05-11 | closed without a single human comment |
| [cmd-ntrf/jupyter-lmod#84](https://github.com/cmd-ntrf/jupyter-lmod/pull/84)                       | 2025-06-21 | 2026-03-27 | closed without a single human comment |
| [ctxrs/ctx#4](https://github.com/ctxrs/ctx/pull/4)                                                 | 2026-05-12 | 2026-06-13 | closed without a single human comment |
| [gbook/squirrel#2](https://github.com/gbook/squirrel/pull/2)                                       | 2023-07-13 | 2026-11-19 | closed without a single human comment |
| [jimmc414/Kosmos#83](https://github.com/jimmc414/Kosmos/pull/83)                                   | 2026-02-12 | 2026-04-04 | closed without a single human comment |
| [kucherenko/jscpd#782](https://github.com/kucherenko/jscpd/pull/782)                               | 2026-04-07 | 2026-09-17 | closed without a single human comment |
| [sourcebot-dev/sourcebot#1055](https://github.com/sourcebot-dev/sourcebot/pull/1055)               | 2026-03-28 | 2026-06-08 | closed without a single human comment |
| [yuezk/GlobalProtect-openconnect#617](https://github.com/yuezk/GlobalProtect-openconnect/pull/617) | 2026-06-10 | 2026-10-21 | closed without a single human comment |
| [pyiron/pysqa#457](https://github.com/pyiron/pysqa/pull/457)                                       | 2025-08-29 | 2026-04-11 | closed without a single human comment |
| [git-ai-project/git-ai#1314](https://github.com/git-ai-project/git-ai/pull/1314)                   | 2026-05-08 | 2026-06-26 | closed without a single human comment |

#### Duplicate (1)

| PR                                                                         | Opened     | Closed     | Note              |
| -------------------------------------------------------------------------- | ---------- | ---------- | ----------------- |
| [postmanlabs/httpbin#695](https://github.com/postmanlabs/httpbin/pull/695) | 2023-02-16 | 2026-11-09 | duplicate of #580 |

Takeaways: a "closed" PR is far from a wasted one. 16 of the 75 closes ended with the maintainer applying the config or the typo fixes themselves, often with co-author credit, so the effective success rate for 2026 (merged + adopted) is 85/144 = 59% of resolved PRs. The most common rejection reason is not false positives but not wanting another CI workflow or a Python tool in a non-Python project; several maintainers explicitly said they would take typo-only PRs. Two projects switched to [crate-ci/typos](https://github.com/crate-ci/typos) instead. Bots closed 7 PRs, four of them stale-bots, including [duckdb/duckdb#19817](https://github.com/duckdb/duckdb/pull/19817) *after* a maintainer's "looks good to me".

## Where yarikoptic did not follow up

Of the 239 PRs still open, the last human word belongs to: no human response ever: 161; yarikoptic spoke last (waiting on maintainer): 50; maintainer spoke last: 26; unknown (repo gone): 2.

### Maintainer asked for something in 2026, no reply yet (9)

| PR                                                                                                 | Opened     | Last maintainer message | What was asked                                                      |
| -------------------------------------------------------------------------------------------------- | ---------- | ----------------------- | ------------------------------------------------------------------- |
| [Google-Health/medsiglip#28](https://github.com/Google-Health/medsiglip/pull/28)                   | 2026-11-23 | 2026-12-16              | asked to reduce PR to typo fixes only                               |
| [NeverBlink-OSS/ohi#539](https://github.com/NeverBlink-OSS/ohi/pull/539)                           | 2026-12-03 | 2026-12-03              | changes requested: keep the typo fixes, drop the rest               |
| [ipython/ipython#15399](https://github.com/ipython/ipython/pull/15399)                             | 2026-09-17 | 2026-10-22              | review suggestion: pin actions/checkout, persist-credentials: false |
| [canlab/Neuroimaging_Pattern_Masks#8](https://github.com/canlab/Neuroimaging_Pattern_Masks/pull/8) | 2026-09-14 | 2026-09-16              | answered yarikoptic's question: "i would correct the spelling"      |
| [NousResearch/hermes-agent#61101](https://github.com/NousResearch/hermes-agent/pull/61101)         | 2026-07-08 | 2026-07-10              | review: pin action to SHA, other nits                               |
| [napari/napari#7619](https://github.com/napari/napari/pull/7619)                                   | 2025-02-18 | 2026-03-24              | pinged to rebase after 0.7.0 release, as previously agreed          |
| [neuroprismlab/BrainEffeX#33](https://github.com/neuroprismlab/BrainEffeX/pull/33)                 | 2025-06-06 | 2026-05-21              | "we are now ready to go!" after yarikoptic offered to update        |
| [postalserver/install#25](https://github.com/postalserver/install/pull/25)                         | 2026-05-28 | 2026-06-01              | review: bump actions/checkout to v6                                 |
| [ionelmc/pytest-benchmark#254](https://github.com/ionelmc/pytest-benchmark/pull/254)               | 2024-01-06 | 2026-03-24              | asked whether crate-ci/typos superseded it                          |

### Older requests still unanswered (6)

| PR                                                                                                     | Opened     | Last maintainer message | What was asked                                   |
| ------------------------------------------------------------------------------------------------------ | ---------- | ----------------------- | ------------------------------------------------ |
| [2i2c-org/jupyterhub-fancy-profiles#64](https://github.com/2i2c-org/jupyterhub-fancy-profiles/pull/64) | 2024-07-10 | 2024-07-10              | "Can you make it autofix as well?"               |
| [jupyterhub/jupyter-server-proxy#492](https://github.com/jupyterhub/jupyter-server-proxy/pull/492)     | 2024-07-10 | 2024-07-18              | add a comment explaining the `TE` ignore         |
| [singularityhub/singularity-hpc#670](https://github.com/singularityhub/singularity-hpc/pull/670)       | 2024-02-20 | 2025-06-27              | "Let me know when it's ready for review" (draft) |
| [schuetzgroup/fret-analysis#1](https://github.com/schuetzgroup/fret-analysis/pull/1)                   | 2025-07-31 | 2025-08-01              | why run codespell-problem-matcher explicitly?    |
| [paperwm/PaperWM#1074](https://github.com/paperwm/PaperWM/pull/1074)                                   | 2025-09-22 | 2025-09-28              | clarification about the `*shellcheck` string     |
| [nipy/nipype#3550](https://github.com/nipy/nipype/pull/3550)                                           | 2023-03-09 | 2024-03-20              | "Reran so you can check the output"              |

### Maintainer spoke last but asked nothing (11)

These are waiting on the maintainer despite the comment order; three of them were approved years ago and never merged.

| PR                                                                                                                     | Opened     | Situation                                          |
| ---------------------------------------------------------------------------------------------------------------------- | ---------- | -------------------------------------------------- |
| [lark-parser/lark#1392](https://github.com/lark-parser/lark/pull/1392)                                                 | 2024-02-14 | maintainer "leaning towards merging"               |
| [ietf-wg-jsonpath/draft-ietf-jsonpath-base#517](https://github.com/ietf-wg-jsonpath/draft-ietf-jsonpath-base/pull/517) | 2024-02-21 | maintainers want it kept open for reference        |
| [python/mypy#14831](https://github.com/python/mypy/pull/14831)                                                         | 2023-03-03 | approved Mar 2023, never merged                    |
| [boblemaire/IoTaWatt#348](https://github.com/boblemaire/IoTaWatt/pull/348)                                             | 2023-12-17 | approved Sep 2024, never merged                    |
| [neuroscout/neuroscout#1106](https://github.com/neuroscout/neuroscout/pull/1106)                                       | 2023-06-16 | "Awesome" after rebase, never merged               |
| [jonescompneurolab/hnn#339](https://github.com/jonescompneurolab/hnn/pull/339)                                         | 2023-11-11 | "no objection from my end"                         |
| [isomorphic-git/isomorphic-git#1877](https://github.com/isomorphic-git/isomorphic-git/pull/1877)                       | 2024-03-07 | "after migration to GitHub actions"                |
| [pvandyken/rsbids#5](https://github.com/pvandyken/rsbids/pull/5)                                                       | 2024-06-12 | "happy to incorporate, will look next week" (2024) |
| [holtzy/The-Python-Graph-Gallery#517](https://github.com/holtzy/The-Python-Graph-Gallery/pull/517)                     | 2025-06-21 | maintainer will apply progressively                |
| [openjournals/joss#1364](https://github.com/openjournals/joss/pull/1364)                                               | 2024-09-04 | supportive comment, no decision                    |
| [9001/copyparty#981](https://github.com/9001/copyparty/pull/981)                                                       | 2025-11-04 | non-maintainer discussion                          |

### Closed in 2026 where a missed follow-up played a role (5)

- [harbor-framework/terminal-bench-science#919](https://github.com/harbor-framework/terminal-bench-science/pull/919): asked on 2026-08-12 to address static checks, closed 9 days later. A replacement, #1542, was opened the same day and declined in November.
- [harbor-framework/harbor#2731](https://github.com/harbor-framework/harbor/pull/2731): asked on 2026-10-05 to split the PR; the comment was missed ("my bad") and the PR was closed for conflicts in November.
- [mermaid-js/mermaid#5294](https://github.com/mermaid-js/mermaid/pull/5294): changes requested in February 2024 were never addressed; closed in June 2026 ("fell off my radar").
- [cmusatyalab/openface#470](https://github.com/cmusatyalab/openface/pull/470): maintainer declined the workflow but invited a typo-only PR; none was sent.
- [libguestfs/libguestfs#415](https://github.com/libguestfs/libguestfs/pull/415): closed 2026-11-27 with the same invitation to send typo-only PRs; none was sent yet.

On the other side of the ledger, when a maintainer did ping for a rebase or sign-off, the turnaround was usually a day or less: [stratusadv/dandy#75](https://github.com/stratusadv/dandy/pull/75), [apptainer/apptainer-userdocs#342](https://github.com/apptainer/apptainer-userdocs/pull/342), [grobidOrg/grobid#1365](https://github.com/grobidOrg/grobid/pull/1365), [apache/devlake#8761](https://github.com/apache/devlake/pull/8761), [INCATools/odkcore#21](https://github.com/INCATools/odkcore/pull/21), [EpicGames/lore#68](https://github.com/EpicGames/lore/pull/68) all merged (or landed) shortly after such a refresh.

## Odds and ends

- Shortest-lived PR: [arp242/zstd#6](https://github.com/arp242/zstd/pull/6), closed the same day without a comment; the sibling [arp242/goatcounter#926](https://github.com/arp242/goatcounter/pull/926) got a polite explanation the next day.
- Harshest reception: [oasis-tcs/sarif-spec#787](https://github.com/oasis-tcs/sarif-spec/pull/787) was closed as "spam" and a spellcheck "attack".
- Warmest: [harvard-edge/cs249r_book#1215](https://github.com/harvard-edge/cs249r_book/pull/1215) added yarikoptic to all-contributors; [SpikeInterface/spikeinterface-gui#215](https://github.com/SpikeInterface/spikeinterface-gui/pull/215) was merged with the comment that a co-maintainer "intentionally makes a lot of typos".
- AI disclosure cut both ways: [biopragmatics/curies#253](https://github.com/biopragmatics/curies/pull/253) was closed with "Not considering PRs with AI", yet the resubmission [#254](https://github.com/biopragmatics/curies/pull/254), limited to the script-generated commits, was merged the next day (config and fixes only, no CI workflow).
- Feedback worth keeping: [restic/restic#21807](https://github.com/restic/restic/pull/21807) was merged, but the maintainer called an AI-expanded PR description "much worse" than the original 60-line one.
- Repeat customers (organisations with 3+ new PRs in 2026): flyteorg 4 (3 merged, 1 closed); harbor-framework 4 (3 closed, 1 open); DIDSR 3 (3 open); K-Dense-AI 3 (1 merged, 1 open, 1 closed); NAU-CCL 3 (2 open, 1 closed); obophenotype 3 (2 open, 1 merged).
- Two tracked repositories now return 404: TimeleapLabs/ghostfs (PR from 2025) and dbic/DBIC-autoBIDS (PR from 2026-09-18). Both PRs are counted as open from the dashboard data but could not be refreshed.
- GitHub's title search misses [flyteorg/flyte#7463](https://github.com/flyteorg/flyte/pull/7463), titled ".codespellrc: …". The dashboard has it from earlier runs, so this report counts one more 2026 PR than a fresh search returns.

## Method

- Source: `data/repositories.json` (dashboard snapshot) plus a live GraphQL refresh on 2026-12-18 of all 392 yarikoptic PRs that were open, created, or closed in 2026.
- "Human response" excludes bot accounts (GitHub Apps and known CI/review bots such as codecov, coderabbit, gemini-code-assist, copilot-pull-request-reviewer, stale bots). yarikoptic, yarikoptic-test and yarikoptic-gitmate are all treated as the submitter.
- "Did not follow up" means a human maintainer's comment or review is the last human event on the PR and nobody from the submitter side replied; each case was then read and classified by whether anything was actually asked.
- Closed PRs were classified by reading the closing comment thread; the one-line notes paraphrase those comments.
