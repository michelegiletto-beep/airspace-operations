---
language: en
license: other
license_name: acknowledged-easa-and-eu-legal-text-reuse
license_link: https://www.easa.europa.eu/en/copyright-disclaimer
task_categories:
  - text-classification
pretty_name: System Lab source annotations
---

# System Lab source annotations

This dataset contains 288 actual English EU legal passages and their machine annotation records. Forty-two annotations are quarantined. The 246 accepted annotations remain unreviewed machine outputs, not expert ground truth.

This card retains the unchanged experimental source annotations and historical context for the published 0.3.8 application candidate. Existing artifacts, rights, training history and measured results are unchanged. Application release gates remain separate.



## Application 0.3.9: personal reminder verification

Version 0.3.9-rc.1 is a published engineering candidate from frozen source [77e96825075280e22e5bf5cd69f4082a0e165d69](https://github.com/michelegiletto-beep/airspace-operations/tree/77e96825075280e22e5bf5cd69f4082a0e165d69). All nine GitHub release assets were independently retrieved. The 17,868,500-byte ZIP has SHA-256 `2950b290188c559d8f01e180d9d223cab718aabd02f6e4803b85cf48a1cedf6a`. [Download the verified ZIP](https://github.com/michelegiletto-beep/airspace-operations/releases/download/v0.3.9-rc.1/System-Lab-Airspace-Operations-0.3.9-rc.1.zip), [inspect the release](https://github.com/michelegiletto-beep/airspace-operations/releases/tag/v0.3.9-rc.1) or [read CI 48869048368](https://github.com/michelegiletto-beep/airspace-operations/actions/runs/48869048368).

An explicit request to prepare a personal reminder now reaches a typed personal-task preview. Work mentioned inside that reminder does not start a case, workflow, communication or aircraft action. Saving still requires the current permitted actor's explicit confirmation. The changed policy is identified as `companion/1.4`; older or unversioned queued requests fail before new reply effects, including procedure-only turns. Completed historical replies and tasks remain readable, while stale action confirmations remain blocked. Actor, tenant, ownership, context-version and independent-approval controls remain authoritative.

The recorded Windows source suite passed 719 tests with 21 skipped. The interface passed 205 tests in 27 files and its build. The isolated Linux engineering source suite passed 720 tests with 20 skipped; current CI also passed 19 PostgreSQL checks and actual container, authenticated worker/API and backup/restoration gates. The published Linux archive separately passed its clean installation and 720 tests with 20 skipped and three warnings in 91.90 seconds. These are distinct, dated software checks. A separate unchanged default Windows verifier then installed the same exact public ZIP, verified all 1,249 source hashes, passed CLI and empty-workspace API-boundary checks, and passed 719 tests with 21 skipped and three warnings in 147.41 seconds (173.387 seconds for the complete verification). This is separate from the recorded Windows source run.

One recorded browser request under policy 1.4 used the pinned local Qwen3-1.7B controller once: 579 input tokens and 45 output tokens, 28.8734 seconds of generation and 89.3361 seconds of model loading. It produced one unsaved personal engineering task preview; no task was confirmed or saved. The two existing personal tasks and earlier records were preserved. These timings describe one observed run and are not a performance guarantee, training result or model-quality benchmark. [Read the UI and persistence evidence](https://github.com/michelegiletto-beep/airspace-operations/blob/77e96825075280e22e5bf5cd69f4082a0e165d69/release-evidence/v0.3.9-rc.1/cycle-20261211T200252Z-ui-verification.json).

Normal companion frames changed 1,534 pixels in the measured region; settled paused frames changed none, and resume returned the canvases to full motion. The initial capture interruption and last-draw mismatch remain recorded. Reduced-motion emulation and a forced renderer outage were not performed in this browser session. The screenshot below is a fixed capture of the actual mobile preview; the companion animates in the installed application.

![Actual 0.3.9 mobile personal-reminder preview awaiting explicit confirmation](https://raw.githubusercontent.com/michelegiletto-beep/airspace-operations/77e96825075280e22e5bf5cd69f4082a0e165d69/publication/media/0.3.9-rc.1/reminder-preview-mobile.jpg)

The source and development/neural profiles pin filelock 4.3.0; the frontend development dependency ws is 8.23.2. The generated development lock aligns its previously stale OpenTelemetry entry to the already-required 1.45.2 version. Dependency advisories and their repairs have separate dated evidence; a passing selected scan is not comprehensive security assurance. The installed audit checked 65 public dependencies with no findings, while the unpublished local application is outside the advisory service's coverage. Model files and the optional inference profile require explicit installation; a core installation alone does not install foundation-model weights.

Existing model weights, experimental-student artifacts, legal passages, dataset and annotation rows, splits, training history, rights notices and measured student results are unchanged. There is no new training result or student promotion. Companion artwork retains its reserved rights under the existing notices. No primary promotion, authority decision or operational record is added by this presentation. Original specification acceptance, stable release and operational acceptance remain incomplete. This static Space performs no live inference, authenticated workspace access, external action or operational approval. The separate System Lab project page retains its previously published 0.3.8 presentation; no 0.3.9 Site deployment is claimed here. All earlier release evidence below retains its historical scope.

## Historical application 0.3.8 database readiness

Version 0.3.8-rc.1 is a published engineering candidate from frozen source [dc43fa6856fc256ad0c16ca6d9b3ff79353d185e](https://github.com/michelegiletto-beep/airspace-operations/tree/dc43fa6856fc256ad0c16ca6d9b3ff79353d185e). All nine release assets were independently retrieved. The 17,715,262-byte ZIP has SHA-256 `c75ac401d6bafef7d858aa8b055c7f6c1d07cf75155b0df691c30e83b45ca857`. [Download the ZIP](https://github.com/michelegiletto-beep/airspace-operations/releases/download/v0.3.8-rc.1/System-Lab-Airspace-Operations-0.3.8-rc.1.zip) or [inspect the release](https://github.com/michelegiletto-beep/airspace-operations/releases/tag/v0.3.8-rc.1).

The database image pins PostgreSQL 17.12 together with rebuilt PostGIS 3.7.0 and pgvector 0.8.7 packages. Database readiness authenticates the restricted application role over TCP, checks its role restrictions and required access, and loads both extension libraries through read-only SQL. A listening server alone does not satisfy this check.

[CI for this source 43563061620](https://github.com/michelegiletto-beep/airspace-operations/actions/runs/43563061620) records actual image construction, a deliberately interrupted initialization that the production health command rejects, complete bootstrap, authenticated API and worker completion, PostgreSQL isolation and backup and restoration. The public archive also passed a separate default Windows installation, API check against an empty workspace and complete software suite. These are software checks; restoration for an actual deployment and operational acceptance remain separate.

The application pins `opentelemetry-api` to 1.45.2 for the upstream fix in [GHSA-mf5v-w3w3-f6cg](https://github.com/advisories/GHSA-mf5v-w3w3-f6cg), also identified as CVE-2026-126360. The affected trace-context parser can consume excessive CPU for certain crafted inputs. The initial failed dependency audit is retained, and the release evidence records the subsequent dependency checks.

The repair does not automatically complete an already interrupted database initialization. Preserve existing volumes, objects, configuration and the separate audit key; follow the controlled recovery runbook using a protected copy. Do not delete a volume because a service is unhealthy. Published earlier releases and failure evidence remain available.

Weights, source passages, annotation records, splits, rights notices and measured student results are unchanged. No new model call, training, operational record or improvement in model quality accompanies this presentation. The student remains experimental and unpromoted. Original acceptance, stable release and operational acceptance remain incomplete.

No new 0.3.8 application screenshot is claimed. The retained 0.3.6 confirmation-review image is historical software evidence; it does not verify the new database image. The installed application retains the owned animated companion and its pause and reduced-motion controls. This static Space performs no inference, authenticated workspace access, external action or operational approval.

## Historical 0.3.7 restore-source validation

Version 0.3.7-rc.1 is a published engineering candidate from frozen source [62f507d962cedda5c493c7639ecc230b5ef7b089](https://github.com/michelegiletto-beep/airspace-operations/tree/62f507d962cedda5c493c7639ecc230b5ef7b089). All nine release assets were independently retrieved. The 17,656,358-byte ZIP has SHA-256 `6efa4bec842092e8e87bf75b10514e009336c5cc35b68ca35f3aaaf16cdf7fd3`. [Download the ZIP](https://github.com/michelegiletto-beep/airspace-operations/releases/download/v0.3.7-rc.1/System-Lab-Airspace-Operations-0.3.7-rc.1.zip) or [inspect the release](https://github.com/michelegiletto-beep/airspace-operations/releases/tag/v0.3.7-rc.1).

The CLI restore command validates the existing backup before creating a destination. The archive verifier now selects and validates a unique isolated workspace on Windows and runs the complete installation and test sequence there. Earlier code could create an empty SOURCE at a missing or misspelled input path, create a NEW empty TARGET and falsely report success. Existing target files were already refused; this repair retains that refusal and does not address an ordinary existing-target overwrite. Missing, empty, invalid or unsupported application backups must fail before target creation. Backup provenance, the separate audit key and inspection of expected recovered records remain operator responsibilities.

Exact-source [CI 42783868306](https://github.com/michelegiletto-beep/airspace-operations/actions/runs/42783868306) passed 620 source tests with 20 skipped and 205 interface tests. Its successful engineering dependency verifies actual containers, PostgreSQL, worker completion and restoration. The exact downloaded archive installation in the release CI separately passed 620 tests with 20 skipped. Warnings and failed earlier commands remain in their actual receipts.

Frozen 0.3.6 retains the earlier missing-input false-success behavior. Verify that the intended backup exists and keep independent copies of the database, objects and audit key before using restore there. A separately recorded 0.3.6 Windows core check concerns that frozen version; it is distinct from the actual 0.3.7 archive verification reported here. No new 0.3.7 Windows installation is implied.

This candidate adds no model generation or training run. Existing experimental student weights, dataset rows and measured student results remain unchanged and unpromoted. No operational record, aircraft command, authority permission or external communication is added. The static Space performs no inference and accesses no operator workspace.

The original specification remains incomplete. Stable release and operational acceptance remain false; passing software checks do not establish aviation certification or live operational acceptance.

## Historical application 0.3.6 release evidence

Version 0.3.6-rc.1 is a published engineering candidate from frozen source [d36509ef90cdf72d08aa342ef87259d47ab71814](https://github.com/michelegiletto-beep/airspace-operations/tree/d36509ef90cdf72d08aa342ef87259d47ab71814). All nine release assets were independently retrieved. The 17,599,454-byte ZIP has SHA-256 `a5d8661dbfc635de631926ca3482a318999c5d7849efc91042b85be53ff5456e`. [Download the ZIP](https://github.com/michelegiletto-beep/airspace-operations/releases/download/v0.3.6-rc.1/System-Lab-Airspace-Operations-0.3.6-rc.1.zip) or [inspect the release](https://github.com/michelegiletto-beep/airspace-operations/releases/tag/v0.3.6-rc.1).

New replies display the registered task-review instruction once. Source facts, quotations, units and selected step identities remain intact. The preview remains Awaiting Confirmation until a permitted operator explicitly confirms it with current input versions. Existing replies are preserved. The initial field asks for the task or intended operation.

Exact-source [CI 42507531487](https://github.com/michelegiletto-beep/airspace-operations/actions/runs/42507531487) passed 583 Linux tests with 20 skipped, 205 interface tests, 19 PostgreSQL tests and actual container, worker and restoration checks. The exact archive installation separately passed 583 tests with 20 skipped. Warnings and earlier failed local commands remain in the evidence.

One actual offline Qwen3-1.7B request generated 45 output tokens from 582 input tokens. Before confirmation the restored engineering workspace retained three tasks. Explicit confirmation added one real personal engineering task; its audit 62 verifies. All twenty-five prior records and the separate 0.3.5 primary remained unchanged. This single software interaction is not training or a model-quality benchmark. No operational record was created.

The experimental student, model weights, dataset rows and measured student results are unchanged and unpromoted. The static Space runs no inference and accesses no operator workspace. Original acceptance, stable release and operational acceptance remain incomplete.

## Historical application 0.3.5 release

Version 0.3.5-rc.1 is a published engineering candidate from frozen source [9eead371e8afb5d38293e35d6e4ffef588ae7951](https://github.com/michelegiletto-beep/airspace-operations/tree/9eead371e8afb5d38293e35d6e4ffef588ae7951). All nine public release assets were independently downloaded and matched their published digests. The 16,605,809-byte ZIP has SHA-256 `4c326d37066d6d787aeebe48eeba9932122e3ce052b64dc5bc474bc9ea6e3794`. [Download the ZIP](https://github.com/michelegiletto-beep/airspace-operations/releases/download/v0.3.5-rc.1/System-Lab-Airspace-Operations-0.3.5-rc.1.zip) or [inspect the release](https://github.com/michelegiletto-beep/airspace-operations/releases/tag/v0.3.5-rc.1).

Workflow preparation uses the current server roles and explains who can prepare each task. Missing or invalid permission responses keep the controls disabled. Maintenance and sharing tools expose their required saved inputs, and sharing preparation can include its required saved schedule. These controls do not grant permissions, release maintenance, reserve aircraft or approve dispatch.

Saved workflow context now distinguishes loading, unavailable records and a successfully empty response. Creating a scope stays disabled while context is unknown. A manual retry performs only the nine current workspace-record GETs and preserves the unsent request. Request identity and abort checks prevent obsolete context and fetch timestamps from returning after an actor, organisation, role, token or revision change. Server permissions and saved input-version checks remain authoritative.

Current source CI 42452497352 passed 578 Linux tests with 20 skipped and 19 PostgreSQL tests, actual containers, authenticated worker/API completion and backup/restoration. The interface suite passed 205 tests in 27 files. TypeScript, the production build and three dependency audits passed. The exact archive installation separately passed 578 tests with 20 skipped. The downloadable receipts preserve timings, warnings and measured coverage. Two earlier publication attempts were blocked by the source-integrity gate; the repaired HTML input now produces the exact recorded output bytes. No publication, permission or independent-review gate was removed.

The actual isolated Chrome review forced permission and context read failures, recovered through the relevant GET-only controls, and preserved the real unsent engineering-review request. Exactly nine record GETs recovered the context; that retry sent no POST and created or started no workflow. Desktop, phone and keyboard checks passed, including closing the planner with Escape and restoring the launcher. Independent image-region checks demonstrated normal companion frame progression and stable settled paused frames. The current browser preference was normal; reduced-motion and fallback component coverage remains separate from this browser review.

The original 170 requirements and 28 revision requirements retain their texts and statuses. Original acceptance, stable release and operational acceptance remain incomplete. The experimental literal-language student remains unchanged and unpromoted. Weights, training records, dataset rows, machine labels, splits, rights notices and measured model results are unchanged. No new generation, training, annotation or benchmark result accompanies this presentation. The static Space performs no live inference, authenticated workspace access or external action.

## Historical application 0.3.4 release context

Version 0.3.4-rc.1 is a published engineering candidate from frozen source [f5dd93a7c5c7367101ea63147a5da99cb085addb](https://github.com/michelegiletto-beep/airspace-operations/tree/f5dd93a7c5c7367101ea63147a5da99cb085addb). Its 15,377,087-byte ZIP has SHA-256 `c34bca925553743ef6ce310c909b370a2662e5d5cd098f222d9a5ea6d28a7e57`. All nine public release assets were anonymously retrieved and matched their published digests. [Download the ZIP](https://github.com/michelegiletto-beep/airspace-operations/releases/download/v0.3.4-rc.1/System-Lab-Airspace-Operations-0.3.4-rc.1.zip) or [inspect the release and verification assets](https://github.com/michelegiletto-beep/airspace-operations/releases/tag/v0.3.4-rc.1).

The companion keeps an unsent request with the signed-in user after workspace navigation and reload. Changing the user, organisation, token or role resets its transient view. Draft storage and callback scope checks reject stale updates, including an A to B to A transition; an abandoned concurrent render does not disable the committed user's draft. The normal sign-out path already unmounts the companion. These are software boundary checks, not evidence of a production privacy incident.

The administrative `python -m airspace.cli check` command reports Windows long-path configuration as enabled, disabled or unknown, and calculates representative path lengths in UTF-16 code units. It does not create or migrate a database, create an audit key, change Windows settings or test storage writes. Its schema version identifies supported software, with the existing database explicitly Not Inspected. A setting or short example path does not establish usable storage. Earlier failed Windows attempts and their repair evidence remain recorded.

The frozen Linux source suite passed 576 tests with 20 skipped and 9 warnings. The interface suite passed 180 tests. The exact archive installation separately passed 576 tests with 20 skipped and 3 warnings in 64.01 seconds. [CI 41408782094](https://github.com/michelegiletto-beep/airspace-operations/actions/runs/41408782094) records current container, PostgreSQL, worker and restoration checks. These application results do not measure student quality or establish aviation certification, complete European coverage or operational acceptance.

The actual isolated browser review restored a real unsent software-review request through navigation and reload, and read two existing personal engineering tasks. No Send control was activated; no task or operational record was created and no model worker ran. Four distinct recorded frames demonstrated normal companion motion. Pause and resume controls were observed; capture-tool failures prevented a paused-pixel stability check. Actor changes and reduced motion have separate component-test evidence and are not presented as a two-account browser test.

The existing experimental literal-language student remains unchanged and unpromoted. Original weights, training records, dataset rows, machine labels, splits, rights notices and measured model results are unchanged. No new model generation, training, annotation or benchmark result accompanies this presentation update. The static Space is recorded evidence, performs no live inference and cannot access an authenticated operator workspace or approve an operation.

## Historical application 0.3.3 release context

Version 0.3.3-rc.1 is a published engineering candidate from source [6f8364df25b942d49eb1b4ccaa40f27f70578dbb](https://github.com/michelegiletto-beep/airspace-operations/tree/6f8364df25b942d49eb1b4ccaa40f27f70578dbb). Its 14,192,874-byte ZIP has SHA-256 `067c1b940d520177695402cd469823e35183e4a96d0bbc7af403fd9effb0d6f5`. All nine public assets were anonymously retrieved and matched their published digests. [Download the ZIP](https://github.com/michelegiletto-beep/airspace-operations/releases/download/v0.3.3-rc.1/System-Lab-Airspace-Operations-0.3.3-rc.1.zip) or [inspect the release and verification assets](https://github.com/michelegiletto-beep/airspace-operations/releases/tag/v0.3.3-rc.1).

A failed saved-task fetch now shows an unavailable state and a direct retry. One manual retry reloads only the task list; it does not resend a conversation, create a task, execute an action or call a model. Previous-account results and fetch timestamps are hidden as soon as request identity changes. The current server still enforces actor ownership, permissions and task versions.

The actual source suite passed 544 tests with 20 skipped; the interface suite passed 160 tests with 0 skipped. The exact archive suite separately passed 544 tests with 20 skipped. [CI 41301492234](https://github.com/michelegiletto-beep/airspace-operations/actions/runs/41301492234) identifies the successful engineering dependency job. The isolated browser review changed the first actual successful task read to a 503 and recovered the real response through one manual GET. It preserved the unsent draft, two existing personal engineering tasks and all existing records. These are software checks, not operational acceptance or aviation certification.

The historical experimental student remains unchanged and unpromoted. No model generation, training run, new dataset rows or model-performance improvement accompanies this presentation update. The static Space performs no live inference, operational action or authenticated workspace access. Earlier releases and media remain available unchanged.

## Historical 0.3.2 application context

The published 0.3.2 source is [2ebb8b20e515d9863a69b072bd963890e219e050](https://github.com/michelegiletto-beep/airspace-operations/tree/2ebb8b20e515d9863a69b072bd963890e219e050). It adds Operations role guidance and bounded publication-media checks. It also pins the upstream PDF parser to 6.21.4 for [GHSA-5849-834g-hvw5](https://github.com/py-pdf/pypdf/security/advisories/GHSA-5849-834g-hvw5), [GHSA-mfr5-77xh-9j7h](https://github.com/py-pdf/pypdf/security/advisories/GHSA-mfr5-77xh-9j7h), [GHSA-cggf-277g-3q54](https://github.com/py-pdf/pypdf/security/advisories/GHSA-cggf-277g-3q54); see the [upstream fixed release](https://github.com/py-pdf/pypdf/releases/tag/6.21.4). This dependency change does not relabel, regenerate or validate these historical annotations.

The 0.3.2 application release and all nine public assets are independently retrieved. Its 13,796,258-byte ZIP has SHA-256 `1634b9b7e36bd2b80b179a4e0429da7f0c9165434747fc9a62f03ede78cc772e`. Source and exact-archive software suites each passed 542 tests with 20 skipped; 132 interface tests and 19 PostgreSQL checks are recorded in [CI41275818880](https://github.com/michelegiletto-beep/airspace-operations/actions/runs/41275818880). These application checks do not qualify the historical annotations. No new weights, labels, splits or benchmark results are part of this presentation update.

## Sources

The source families are Regulations 2019/947, 2019/945 and 2021/664, extracted from actual EASA June 2026 UAS XML and May 2024 U-space XML reference consolidations. Rows retain source family, archive/XML checksum, edition, section/block anchors, source URL, upstream metadata and exact text.

These reference consolidations do not establish authentic Official Journal editions or complete current legal coverage. Material is attributed to the European Union Aviation Safety Agency, Easy Access Rules, copyright EASA 2003â€“2026; EU legal documents copyright European Union 1998â€“2026. EASA's acknowledged reproduction terms apply except where otherwise stated. Document-specific restrictions prevail.

The dataset contains no private operator material, paid standards, consented operational queries or fabricated flights, aircraft, authorisations, telemetry, incidents, customers or commercial results. Original source language and legal meaning are not changed to satisfy presentation style.

## Annotation

The local FLAN-T5-base teacher answered whether the passage contains the English word `shall`. `yes` maps to `explicit_shall`; `no` maps to `no_explicit_shall`. Validation checks the schema and exact source spans. Unsupported and contradictory annotations are quarantined.

Each record keeps raw teacher output, teacher identity, prompt version/checksum, output schema, source spans, validation findings and review state. All labels have `human_reviewed: false` and `ground_truth: false`.

Sampling and validation condition the task on literal support. A negative label does not mean that no obligation exists. A duty may be expressed in a list, condition or another wording.

## Splits and evaluation limits

Whole source families form the splits: 2019/947 training, 2019/945 validation and 2021/664 testing. Accepted counts are 82, 87 and 77. Exact case-normalised duplicate text was excluded across splits. Only one retrieved edition per family was available, so temporal and edition-transition generalisation remain untested.

The associated student reached 81.82% agreement on 77 machine labels, while a deterministic literal-word check reached 100%. The filter/task design explains the deterministic result. These are not legal correctness scores. Three failed earlier semantic annotation attempts remain documented.

This historical dataset does not train the application's Qwen controller or qualify maintenance, country permissions, scheduling, dispatch or flight decisions. The application changes through the 0.3.2 release do not add factual training evidence.

Read the [dataset documentation](https://github.com/michelegiletto-beep/airspace-operations/blob/v0.3.1-rc.1/docs/dataset-card.md), [source register](https://github.com/michelegiletto-beep/airspace-operations/blob/v0.3.1-rc.1/SOURCE_REGISTER.md), [student model card](https://huggingface.co/Magic51/system-lab-airspace-shall-router) and [recorded evidence viewer](https://huggingface.co/spaces/Magic51/system-lab-airspace-evaluation). The viewer performs no live inference or operational management.

Source documents retain their own terms. Application-code and model licences do not relicense them. Existing System Lab artwork and presentation files are not part of this dataset.

The 0.3.2 publication changes only the application presentation. No dataset rows, original checksums, annotations, weights or evaluation results are replaced by this card update. Application screenshots are kept outside the dataset records and do not become factual training evidence.
