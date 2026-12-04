# Changelog

All notable changes to coding-os are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

> Development began in April 2026 and the full history is preserved in
> this repository. Release automation (release-please) starts at the
> [0.3.0](#030--2026-05-20) baseline below; entries before the first
> tagged release were written by hand and describe the project *as it
> was on that date* — the current adapter/parity state lives in
> [docs/engineering/adapter-parity.md](docs/engineering/adapter-parity.md).

## [0.4.4](https://github.com/kouroshez/coding-os/compare/v0.4.3...v0.4.4) (2026-12-04)


### Fixed

* **adapters:** doctor checks Codex trust; init seeds the memory index; Claude memory slug ([c0d7140](https://github.com/kouroshez/coding-os/commit/c0d7140e43d60a2f25c56e81145aee9f2eb3377d))
* **cli:** a dangling image with empty alt text is stripped too; localized page lints clean ([5c01fec](https://github.com/kouroshez/coding-os/commit/5c01fece33392d38664dea62a7dafd65a2b10317))
* **cli:** doc-lint runs make only in its own checkout; fixed log types; safer CI/Makefile migration ([0e1020c](https://github.com/kouroshez/coding-os/commit/0e1020c77aa89c77147fe587a68a3852a856e2f2))
* **cli:** log-latest takes only a number; explicit old task-target map; keep included Makefile.base ([28e1a57](https://github.com/kouroshez/coding-os/commit/28e1a5786805b78b6d7701ab1debe9b9e2d480fe))
* **cli:** log-write --task takes a task number; anchor the legacy ci targets check ([70537bb](https://github.com/kouroshez/coding-os/commit/70537bb4cd734fad57b790ffb39c18a19ed9bd23))
* **cli:** migrate make-based ci.yml; warn only on cos-owned make names; one-line log-write ([9d0e4c4](https://github.com/kouroshez/coding-os/commit/9d0e4c45f32786c3fe0cd25443b27dcd9a23e990))
* **cli:** relocated globs stay out of skill tables; no stack forbids a root no stack declares ([0db6c2b](https://github.com/kouroshez/coding-os/commit/0db6c2bea24ff3647a1f43b4db186cee846ae197))
* **cli:** scaffold boundary and service relocation stay right as a project grows ([9636252](https://github.com/kouroshez/coding-os/commit/9636252a975c1f236bddf665d30291cb38e9018b))
* **cli:** stack-derived docs, indexes and verify map follow add-stack, remove-stack and update ([653a808](https://github.com/kouroshez/coding-os/commit/653a808bb3e5ad1b07b692f8f2f87bc8ccc3e423))
* **cli:** verify map keeps domains the project added; index order is independent of the filesystem ([822d3ab](https://github.com/kouroshez/coding-os/commit/822d3ab3f6acf27a23bc10abf814f0b4526f7012))
* **db:** v56 sweeps vectors whose source is gone; graph nodes and tasks take theirs on delete ([0590a53](https://github.com/kouroshez/coding-os/commit/0590a53082d3d7d540dbc83b297179041e8c8c51))
* **docs:** cos doc-lint checks every link and header in a project; a fresh scaffold lints clean ([4197af6](https://github.com/kouroshez/coding-os/commit/4197af6fd78881689a174fcbbddecefc99a73c34))
* **docs:** cos doc-lint finds the project root from any subfolder and never reads outside it ([17cfdfe](https://github.com/kouroshez/coding-os/commit/17cfdfe1bc6e8fc9440345b4618eb184537e5c77))
* **docs:** doc-lint skips ~~~ fences; missing images keep alt text; no dead style-guide links ([2ee49f7](https://github.com/kouroshez/coding-os/commit/2ee49f7edb35d4e9fdc76f65029e298ec9a81b49))
* **docs:** ship core/scripts/*.py in the wheel so cos doc-lint runs from PyPI; skip symlinked docs ([70aa2b8](https://github.com/kouroshez/coding-os/commit/70aa2b8c32e6a4f1507ab1664b55e50dad27955a))
* **docs:** the orphan check skips symlinked indexes; an anchor on a non-file .md is a broken link ([e6d6373](https://github.com/kouroshez/coding-os/commit/e6d637377a7614820462daed6b172df31dee8b53))
* **gates:** codex dispatchers fail closed without cos; cos run owns its lock atomically ([93e3aa7](https://github.com/kouroshez/coding-os/commit/93e3aa794463f80664fe1a17f9288ecf197b3073))
* **gates:** cos run gates and ledgers its own suites; blocking hooks fail closed without cos ([ea6fb48](https://github.com/kouroshez/coding-os/commit/ea6fb4821093ded7479a6572f31ff5cc45c5d65a))
* **gates:** cos run tries the exclusive lock create first and replaces only a stale holder ([4c03f2e](https://github.com/kouroshez/coding-os/commit/4c03f2ea0394ded460d67da493ffff19d829dd45))
* **gates:** shim fails closed only for default-blocking hooks and honours the bootstrap escape ([c679e5b](https://github.com/kouroshez/coding-os/commit/c679e5b705daa34545372ff9ea5263937ccf1730))
* **graph:** keep ingest/base.py within its 500-line budget ([7df56d0](https://github.com/kouroshez/coding-os/commit/7df56d094a364f188f5d9e8d0fe6d0eaec462f4a))
* **graph:** stale-files checks content hashes; resolve takes qualified names ([2b2200d](https://github.com/kouroshez/coding-os/commit/2b2200d142843a2041b71571ebcd500453694629))
* **graph:** stale-files reads only what the walker would; qualified lookup is case-sensitive ([a3874ff](https://github.com/kouroshez/coding-os/commit/a3874ff7f4e68b5a3375ecfc1172a9351350ae25))
* **graph:** the stored hash decides every nominated file; qualified lookup filters on label ([958c5a6](https://github.com/kouroshez/coding-os/commit/958c5a6aacdab27b1c54c07c217f9c16848453ab))
* **graph:** vector indexes rebuild on a swapped vector; chunks lose theirs on delete ([9eaeac8](https://github.com/kouroshez/coding-os/commit/9eaeac8ecdc80d75da2ecba1c782eefa63113203))
* **hooks:** a background suite launch frees the test-run lock again ([e92a242](https://github.com/kouroshez/coding-os/commit/e92a2427fabdf7afaac630400b9760cc8f50e4a7))
* **hooks:** boundary checks both path forms, folds case only where the volume does ([53019df](https://github.com/kouroshez/coding-os/commit/53019df177c22b9aec1dd7e69a1f3f832a9802d5))
* **hooks:** boundary ownership respects nested forbids; only sibling services claim a language ([13f2a04](https://github.com/kouroshez/coding-os/commit/13f2a043e32262f592a588e878f8a2d856f3235c))
* **hooks:** boundary patterns respect precise forbids; JS and TS are one language ([38a728f](https://github.com/kouroshez/coding-os/commit/38a728f13def61eb40cdb2faffa0c864223fd6b4))
* **hooks:** boundary root is the state dir's project; case and symlink spellings stay checked ([c84e771](https://github.com/kouroshez/coding-os/commit/c84e7714e363dee18af7c74743ae629b2efd30a9))
* **hooks:** linked hooks find their delegates; relative paths follow the agent's folder ([c65e294](https://github.com/kouroshez/coding-os/commit/c65e294108701119620cdb68352daba1fc783f26))
* **hooks:** scaffold-boundary hook runs with cos's python and owns files by root ([4a37e1d](https://github.com/kouroshez/coding-os/commit/4a37e1dbace6386b7b4ce0342782e7fb03e05f3a))
* **hooks:** scaffold-boundary hook runs with cos's python; rules and docs drop coding-os paths ([3ed0f42](https://github.com/kouroshez/coding-os/commit/3ed0f423b7a59d4d28a4412028716dd5f6dc536a))
* **hooks:** verify ledger skips a background suite launch and keeps its lock ([7864d14](https://github.com/kouroshez/coding-os/commit/7864d149198912d0d28c4988ff1013d9c62cf07c))
* **hooks:** worktree lookup survives a bad .git file and checks the written path too ([5611abe](https://github.com/kouroshez/coding-os/commit/5611abebf9aef1a177b68919f82a2cbf1e378385))
* **hooks:** write-state appends its bypass log only to a plain one-link file ([8a2bb4e](https://github.com/kouroshez/coding-os/commit/8a2bb4ebfb69bcd73455fc6df9731dea185ec796))
* **hooks:** write-state keeps multi-line values; the docs-first anchor needs them ([2abd6b6](https://github.com/kouroshez/coding-os/commit/2abd6b610e1768420d7c237dc99a5d138aec6ee8))
* **hooks:** write-state refuses audit logs and an agent dir outside the state dir ([e407ad5](https://github.com/kouroshez/coding-os/commit/e407ad58ea51f2c135c7a0f12d363693e0348a1f))
* **hooks:** write-state refuses dash-named audit logs such as the CLEAR-1 bypass log ([dc21b07](https://github.com/kouroshez/coding-os/commit/dc21b070cebeea1a8e949d680b5630a363fe6002))
* **hooks:** write-state removes its temp file when the write fails ([2a002e1](https://github.com/kouroshez/coding-os/commit/2a002e1f27a4caf00094d360081f3be2f4ae5684))
* **hooks:** write-state stays inside the state dir; trust check reads py3.10; memory notes announced ([366e77e](https://github.com/kouroshez/coding-os/commit/366e77effb803239539678a483ccaf849bfff7b1))
* **hooks:** write-state writes one-line dot markers under the agent dir only ([d005160](https://github.com/kouroshez/coding-os/commit/d0051609552ddd253cb19b7718258ffb99bed7c0))
* **hooks:** write-state writes only its own markers; one-line values except the doc anchor ([f68d6a8](https://github.com/kouroshez/coding-os/commit/f68d6a8dd78fc0e8ad31a1cadcd47d760387d5db))
* **hooks:** write-state's writable markers are a fixed list; no append through a hard-linked log ([308cacc](https://github.com/kouroshez/coding-os/commit/308cacc78b3ed573a84a470b45ecd795f62734e4))
* **rules:** publishing needs a yes in the Codex rule line; golden guards and no local settings ([f92969a](https://github.com/kouroshez/coding-os/commit/f92969ab1256637883d4beca141a8f5eaa8b36aa))
* **scaffold:** consumer pre-commit runs the installed hook body and fails closed ([28472bf](https://github.com/kouroshez/coding-os/commit/28472bf2100f879b2cef0a4682386c1375326e31))
* **scaffold:** consumer pre-commit scans with the install's hooks and blocks when they are missing ([1d3264c](https://github.com/kouroshez/coding-os/commit/1d3264c0d92b99ee0ee56585c7ae9e2260a2b9f3))
* **scaffold:** cos doc-lint satisfies the docs-lint gate; add/remove-stack keep cos run in step ([1203b57](https://github.com/kouroshez/coding-os/commit/1203b572e566b547dd34bef7a142188e3e2c4819))
* **scaffold:** exact cos match for verify suites; migrate legacy task/log make names ([9242167](https://github.com/kouroshez/coding-os/commit/92421678fef9b5277fd6cda9dbe1c01cadc266f1))
* **scaffold:** no shipped page links a missing file; doc-lint checks consumer agent pages ([fc827c7](https://github.com/kouroshez/coding-os/commit/fc827c7663f937da1dfc9eebd27267ed84958f61))
* **scaffold:** overlay stack rules stay copies; tests pin managed scan, remove-stack, restore ([f710240](https://github.com/kouroshez/coding-os/commit/f710240b985ab33ca729899bde960b7ffed7a34e))
* **scaffold:** stack rules are linked and managed like core rules; no template mirror ([c1deae9](https://github.com/kouroshez/coding-os/commit/c1deae9195f890fbce993551e5df9cd021d1ec15))
* **scaffold:** unlink dangling links only on pages the overlay wrote, after every file exists ([d9e2333](https://github.com/kouroshez/coding-os/commit/d9e2333da9b1fb86bdd076fcbf350733a24150c8))
* **skills:** folder links never write into the install; disabled stack skills unlink safely ([4f99330](https://github.com/kouroshez/coding-os/commit/4f993309a08852e4aa3698b89ec864053a37407a))
* **skills:** link each skill as a whole folder so Codex lists it ([86418df](https://github.com/kouroshez/coding-os/commit/86418df1e02b643c15614a783ccccdf0477b1170))
* **skills:** narrower link ownership, safe remove-stack and digest, kept edits on failed restore ([f10f358](https://github.com/kouroshez/coding-os/commit/f10f358126bd0ecfb4d6dcceef87478c8382c1b9))
* **templates:** anatomy names the project's merged scaffold-boundary file ([f1926e6](https://github.com/kouroshez/coding-os/commit/f1926e69a5103a52b53624616da4781365a66201))
* **templates:** boundary docs state what the hook does today; interpreter change gets its own task ([9a73e96](https://github.com/kouroshez/coding-os/commit/9a73e96b4335d12d8389b18a8f57cbc1c91efc1d))
* **templates:** consumer rules and docs carry no coding-os internals ([610090d](https://github.com/kouroshez/coding-os/commit/610090d29d423e7139852c97567d4c2de5139d75))
* **update:** a legacy overlay stack rule stays a copy; end-to-end update test ([b2a6da4](https://github.com/kouroshez/coding-os/commit/b2a6da494a8c562703b1cf9b80b153cb2bec0664))


### Changed

* **cli:** managed-files manifest IO and checks get their own module ([8c7fd02](https://github.com/kouroshez/coding-os/commit/8c7fd02baabee88b5ed17d3039043b336d49ce5f))
* **rules:** one owner per rule; Codex gets rule bodies from the core-rules skill ([5939787](https://github.com/kouroshez/coding-os/commit/5939787c9438ed39bbed82c17e09c41dc8f336cd))
* **scaffold:** consumers ship no Makefile; stack commands run through cos run ([7673bfe](https://github.com/kouroshez/coding-os/commit/7673bfe255d96b7ac3fdd8ecff45aece9bd34f49))


### Documentation

* **anatomy:** consumers ship no Makefile; stack commands run through cos run ([8ee11c7](https://github.com/kouroshez/coding-os/commit/8ee11c771419c4de1998aff475420f946216a968))
* **anatomy:** cos update rewrites the make commands it wrote into AGENTS.md ([e0655ce](https://github.com/kouroshez/coding-os/commit/e0655ced53f89651282363144453ee7492179b3d))
* **engineering:** audit cites every count; fix tasks link their sections and full acceptance ([eea0318](https://github.com/kouroshez/coding-os/commit/eea03185dfa70fe3c816a940e05fba630887c764))
* **engineering:** harness loading and single-source audit with fix checklist ([c68eee8](https://github.com/kouroshez/coding-os/commit/c68eee88c39dd4a894ecc75a69ba20ae571a24c8))
* **engineering:** the token-saving estimate spans startup, compact and resume ([2e374ed](https://github.com/kouroshez/coding-os/commit/2e374ed9c34befd36ff187e42abc5b1b695bcdba))
* **hooks:** plainer wording for the background-launch rule ([8eb704f](https://github.com/kouroshez/coding-os/commit/8eb704fa2ed742cd116f73c751f3bf4c6da048e5))
* **memory:** a Persian reply built from English terms still misses the user's language ([93d2c8e](https://github.com/kouroshez/coding-os/commit/93d2c8ec0339484742706af5148c0ab086ca0872))
* **memory:** keep the rule, trim the incident narrative ([8b4929d](https://github.com/kouroshez/coding-os/commit/8b4929d97a3f3d99002848399dfe380a1b89e459))
* **memory:** plan from the graph and scope a fix to where the bug shows ([468d9ec](https://github.com/kouroshez/coding-os/commit/468d9ecde69feeb51b6440d5cc12aab9124a3f0f))
* **rules:** META rule line names the publish gate; TASK-1141 owns audit L3 ([058a707](https://github.com/kouroshez/coding-os/commit/058a707bf7577eafe97210830e9459b7c9ae2087))
* **tasks:** close TASK-1094 with its work log ([fa13568](https://github.com/kouroshez/coding-os/commit/fa13568358dd30c4cf4e4d60cfcc16c3af4ec1b8))
* **tasks:** close TASK-1130 ([1f1ad2c](https://github.com/kouroshez/coding-os/commit/1f1ad2c188e172472aaf5f967bf7956de1c15dd5))
* **tasks:** close TASK-1131 ([edc8d9a](https://github.com/kouroshez/coding-os/commit/edc8d9aeb942086235f0b7f37a750ef85db435a1))
* **tasks:** close TASK-1132 ([d004eda](https://github.com/kouroshez/coding-os/commit/d004eda57723448dfa79249ff8d9cf24a9494d2a))
* **tasks:** close TASK-1133 ([c7a78a7](https://github.com/kouroshez/coding-os/commit/c7a78a7aebde46c30a83350d01de5a35abb4d607))
* **tasks:** close TASK-1135 ([34f3e3e](https://github.com/kouroshez/coding-os/commit/34f3e3e0182d1ef27a61d1ce673b0ab905a5fb05))
* **tasks:** close TASK-1136, 1137, 1139 and 1142 with their work logs ([5a3cb54](https://github.com/kouroshez/coding-os/commit/5a3cb54c5a65ed879b7b35a7bb3b9e70ad5b2121))
* **tasks:** close TASK-1138 with its work log ([7e4a1f3](https://github.com/kouroshez/coding-os/commit/7e4a1f380b189a2575b51cee764589f64ba8a251))
* **tasks:** close TASK-1140 with its work log ([da4b936](https://github.com/kouroshez/coding-os/commit/da4b936ada6e2a8570df32ca7c82460d967f993b))
* **tasks:** close TASK-1143 with its work log ([1fd6d8d](https://github.com/kouroshez/coding-os/commit/1fd6d8d070d954624d69129be064610cc603156c))
* **tasks:** close TASK-1144 with its work log ([a3435b3](https://github.com/kouroshez/coding-os/commit/a3435b387abca644df0d632d23cc638275046689))
* **tasks:** close TASK-1145 with its work log ([55f7639](https://github.com/kouroshez/coding-os/commit/55f76393c74c6ada8019801823fe652da70af705))
* **tasks:** open TASK-1141 for audit L3 ([d36e153](https://github.com/kouroshez/coding-os/commit/d36e153a8e6acbb4c34ef823ddce7e3e6d84eb78))
* **tasks:** record the scaffold spike and fixes (TASK-1127..1129) and the consumer pre-commit bug ([6376f39](https://github.com/kouroshez/coding-os/commit/6376f39a8e184f8db4aead41cbd20d3d119812bf))
* **tasks:** TASK-1131 work log ([07222f7](https://github.com/kouroshez/coding-os/commit/07222f7db116117c16a8bc404cb55717347376cb))
* **tasks:** TASK-1131 work log ([fc250ac](https://github.com/kouroshez/coding-os/commit/fc250ac5ca06a17fbeb1dcade692a3031e09763c))
* **tasks:** TASK-1131 work log ([114be5f](https://github.com/kouroshez/coding-os/commit/114be5f23c721f74d662c90e4dbf573bcdae9f2f))
* **templates:** anatomy contract and react-native pages name the project's merged boundary file ([69ed263](https://github.com/kouroshez/coding-os/commit/69ed263a98beebe500696d7bc2f622c5e87a3f53))

## [0.4.3](https://github.com/kouroshez/coding-os/compare/v0.4.2...v0.4.3) (2026-11-25)


### Added

* **board:** a task cannot close while its review runs or reports findings ([f41f4ec](https://github.com/kouroshez/coding-os/commit/f41f4ecfcd9962164c2f28b3a683fef29734dba4))
* **board:** every testing round is reviewed, and rework is exempt from the WIP cap ([1c427c1](https://github.com/kouroshez/coding-os/commit/1c427c1d60ae266b37e0cc733b919f63c6c4315f))
* **board:** one complete review per round, every finding at once, capped at three rounds ([68a4dbb](https://github.com/kouroshez/coding-os/commit/68a4dbbccbff5cfc3aa88e879e44251360e173e9))
* **hooks:** the agent echoes each live board line in its reply, like the banner ([41b8d10](https://github.com/kouroshez/coding-os/commit/41b8d102dacc07c1041495b0fcd6f687b46b0dd8))
* **review:** Claude-side reviews run as native subagents visible under the session ([390cdf8](https://github.com/kouroshez/coding-os/commit/390cdf8516b51275f6d602908ff8c7ce0fd87fe1))
* **review:** the review model follows the task's weight, up to the session's own model ([400d6de](https://github.com/kouroshez/coding-os/commit/400d6de21d8f624a4609741f15ba48da5e70993d))
* **review:** the reviewer gets the task's own diff and acceptance criteria ([cafd25a](https://github.com/kouroshez/coding-os/commit/cafd25a0921d427a229cd554f9eeabf266e5bb90))


### Fixed

* **adapters:** cache CLI version probes by mtime and accept only absolute claude paths ([227dbb1](https://github.com/kouroshez/coding-os/commit/227dbb12e2e492046c7360a8b74f57cbd2fb8c50))
* **adapters:** the bundled codex runtime only upgrades an installed codex ([913dea6](https://github.com/kouroshez/coding-os/commit/913dea6b3e18da4a1d5978242d0be2744375bb0d))
* **board:** attribute a CLI or MCP task write to its own panel, not the last prompter ([d847422](https://github.com/kouroshez/coding-os/commit/d847422e559c2ef2038668aeed006ce6f50da0a3))
* **board:** keep the runtime-panel step in the CLI only, scoped to the detected agent ([0bf50ae](https://github.com/kouroshez/coding-os/commit/0bf50aeee27a4353cd4a295dafce08f12bfa78e8))
* **board:** severity needs its label, the cap keeps the worst first, escalation restarts on unblock ([78b0e5a](https://github.com/kouroshez/coding-os/commit/78b0e5a4f210108442fa7df8e55a23fc930f8c85))
* **board:** task create keeps the sections the caller gave even when the kind does not require them ([46ac6d6](https://github.com/kouroshez/coding-os/commit/46ac6d6e9f094d051b387f29343219b39b3fe3c4))
* **board:** the test-modules verify suite names test classes that exist ([6b2197f](https://github.com/kouroshez/coding-os/commit/6b2197f994b683c96de965bb92e758cb4a550b7b))
* **cli:** cos update never calls an older published version newer ([34eb6d3](https://github.com/kouroshez/coding-os/commit/34eb6d318ed21d144d925a8b60aaccb5a354c487))
* **db:** a write that loses a lock race no longer pins the WAL for the life of the process ([bec4ca1](https://github.com/kouroshez/coding-os/commit/bec4ca16d77b804543db2e7423ad334e8a134548))
* **dispatch:** resolve the role tier in the session catalog; routed path picks the newest id ([efd30ba](https://github.com/kouroshez/coding-os/commit/efd30ba336db8bb31e68697ff22b1536e0d05e4a))
* **dispatch:** the set-aside hint falls back to the role's model_pref, not the account default ([a906601](https://github.com/kouroshez/coding-os/commit/a9066018b1c61af8e21a453933aae7ae7ab63534))
* **dispatch:** with routing off, another adapter's model and effort never ride onto the session's ([6599111](https://github.com/kouroshez/coding-os/commit/65991118eab7533d47354514d9c85d9923e09253))
* **doctor:** a disabled module's hook left wired is flagged for both agents ([7467a43](https://github.com/kouroshez/coding-os/commit/7467a43b9f9115864701a069dd2e357cc04fb731))
* **graph:** a directory at the reindex sentinel path is removed; the job writes its PID by rename ([fb2f4dd](https://github.com/kouroshez/coding-os/commit/fb2f4dd179c5857327dad3b130fd00a056190053))
* **graph:** a file planted at the reindex lock path no longer blocks every takeover ([86460c0](https://github.com/kouroshez/coding-os/commit/86460c0d0f5cbeb4828d2e0dd5e0db0b3f1ded5e))
* **graph:** a reindex sentinel that is not a regular file is replaced; read it with a size cap ([c165ae7](https://github.com/kouroshez/coding-os/commit/c165ae7f5318d1f18937a1e408469070decbd87c))
* **graph:** a reindex takeover backs off when the sentinel changed; a long run keeps its claim ([d5fa398](https://github.com/kouroshez/coding-os/commit/d5fa3988337ceed6aab61e95da7454c1a8a06a92))
* **graph:** a sentinel gone at the check is never removed; a future mtime counts as stale ([e2c24f2](https://github.com/kouroshez/coding-os/commit/e2c24f2c5cb2916f28293f5b0b50c7867f228ccf))
* **graph:** a takeover never removes a sentinel that is already gone; test the 2-hour cap ([0416f9b](https://github.com/kouroshez/coding-os/commit/0416f9b8204cc4a1fd053b10333fcb30e610b0b4))
* **graph:** an aged plant at the reindex lock path is removed, not only an empty dir ([30e5082](https://github.com/kouroshez/coding-os/commit/30e50822c2aaffe955eaa84c70cee4f4a9243a88))
* **graph:** clearing a crashed reindex lock never removes a fresh one; match the job exactly ([767974e](https://github.com/kouroshez/coding-os/commit/767974e50702fe9b13f7786ca12dddce070f4fbf))
* **graph:** drop the unsound scratch skip; take a stale reindex sentinel over under a lock ([a9b139a](https://github.com/kouroshez/coding-os/commit/a9b139a9f11c447c3ba590f6b97a1133d6f8434b))
* **graph:** every operand counts as a possible path; the reindex job owns its sentinel ([2addb55](https://github.com/kouroshez/coding-os/commit/2addb55e9e08bf2b79de312bac770e09bdd9371e))
* **graph:** remove a planted reindex sentinel under the takeover lock; PID 0 or 1 is no job ([e78dd60](https://github.com/kouroshez/coding-os/commit/e78dd606e459a430433e587ca676a1b875c09250))
* **graph:** skip a reindex only for provable scratch work, atomically, detached from hook stdio ([6b817be](https://github.com/kouroshez/coding-os/commit/6b817be935040ccd98d93937b40a1e874ea32bdf))
* **graph:** the reindex job writes its PID through mktemp and a no-follow rename ([44feced](https://github.com/kouroshez/coding-os/commit/44feced8e41f0ca03138e4e772c4278e1d00d0ed))
* **graph:** the shell reconcile hook runs one full reindex at a time and none for scratch work ([020ce11](https://github.com/kouroshez/coding-os/commit/020ce1168104eacb6960ffe92d2eac388b740e4f))
* **hooks:** a task title can never forge a board line the agent echoes ([eaf7f95](https://github.com/kouroshez/coding-os/commit/eaf7f95294707b6dc6d2b02638144f849c1d59cb))
* **hooks:** link commits to their task with cos's own Python ([06198ee](https://github.com/kouroshez/coding-os/commit/06198eea019275b257a0b6454b850db5cbc40104))
* **hooks:** sort the routing policy before hashing it, and test the rendered banner ([c84fb4e](https://github.com/kouroshez/coding-os/commit/c84fb4e8e8ebe8876bce459fb409ece7b18b133b))
* **hooks:** the banner drops the supervision route when supervision is off or its policy changes ([1a19e14](https://github.com/kouroshez/coding-os/commit/1a19e14b0b9e31a4e2376eee1e13615b10324f9a))
* **hooks:** the humanizer audit message tells the agent to reply in the user's language ([a9a0547](https://github.com/kouroshez/coding-os/commit/a9a0547384593d030f422d5b26c8b5217d1e4a4f))
* **review:** a malformed verify ledger timestamp never stops the review from starting ([bb33b7a](https://github.com/kouroshez/coding-os/commit/bb33b7a3fd44880f091e6514d612b748bd05b8b9))
* **review:** a native review start picks and claims under one lock ([6d50a0c](https://github.com/kouroshez/coding-os/commit/6d50a0c8eb4499415f783e7e8f11e73214c57c8b))
* **review:** a native verdict needs a boolean passed, and the guard binds the call to its request ([c6fbb2a](https://github.com/kouroshez/coding-os/commit/c6fbb2a083f5b07c1f44d00925d6e6aad87f93eb))
* **review:** a refused move to testing plans no review ([37a02bf](https://github.com/kouroshez/coding-os/commit/37a02bfcbb4f6c1d2c2629fae6b204dfeb00841a))
* **review:** a session older than the review agents gets the detached review ([406209d](https://github.com/kouroshez/coding-os/commit/406209d72a381c4c2d74667e22fbc44f07b92304))
* **review:** a weighty review gets full intensity, twice the turns and 420 seconds ([ae93ae9](https://github.com/kouroshez/coding-os/commit/ae93ae97eab078ddf484f2333e422bbeb6d25f7d))
* **review:** an unreadable task status still plans the review ([4f86c46](https://github.com/kouroshez/coding-os/commit/4f86c46025bef383d1bf311c5b9661f7486268c8))
* **review:** hand the reviewer the suites the author ran; unverifiable claims are info ([9dc74b3](https://github.com/kouroshez/coding-os/commit/9dc74b3620295f5856d410379c6e236350866f3a))
* **review:** honour model-only pins, validate the session model, keep a Sonnet floor ([4f000ff](https://github.com/kouroshez/coding-os/commit/4f000ffee6ad72d182d02e6674ca482ffd4f6dfe))
* **review:** native review requests are written under a lock and approvals queue ([bc5e4d4](https://github.com/kouroshez/coding-os/commit/bc5e4d44acf9874768c35719bacc3dd7103eae0f))
* **review:** native reviews record the hand-back and run only as planned ([0ca2520](https://github.com/kouroshez/coding-os/commit/0ca252049328c4db46c90f3cd08120a5645112bf))
* **review:** scope from the Work Log only, project root from the resolver, no generic-subject links ([4092e6e](https://github.com/kouroshez/coding-os/commit/4092e6e29bc95ce0a1fc6e16141c36e46585e908))
* **review:** testing dispatches only review roles; security auditor runs on sensitive diffs ([9f2e80c](https://github.com/kouroshez/coding-os/commit/9f2e80c4821f6d19dba13f037fd130823054a295))
* **review:** the session model weights reviews only with routing off, at effort high ([0827f58](https://github.com/kouroshez/coding-os/commit/0827f583d2aaccf821aac6f685659277da7c7332))
* **review:** type the review weighting helpers and the catalog lookup ([d6454a8](https://github.com/kouroshez/coding-os/commit/d6454a86fef26a9ba8f78056e418ace0bac392a7))
* **review:** unquoted paths, wider sensitive list, and a review plan that cannot cost the round ([6034ebf](https://github.com/kouroshez/coding-os/commit/6034ebf7a1ecf0c3cf606aaf64654ac8417eb97e))
* **rules:** shipped contract and timestamp rules stop sending consumers to src/core paths ([de8a86b](https://github.com/kouroshez/coding-os/commit/de8a86b6f6305f9d45c5efa4f34122b80fa92e36))
* **scaffold:** Codex hooks.json also drops a disabled module's hooks; doctor flags one left wired ([10f570a](https://github.com/kouroshez/coding-os/commit/10f570a0b428512e13575db92cb101efbe99ccfb))
* **scaffold:** consumer AGENTS.md names only cos task commands that do what it says ([8c4c707](https://github.com/kouroshez/coding-os/commit/8c4c707c2929c270cb5018e0a9d5e6fdc9cea814))
* **scaffold:** disabled-module hooks and role commands stay out; Codex gets no unread commands dir ([e706597](https://github.com/kouroshez/coding-os/commit/e706597194c3e5d3a9119c9888e8658ddd5fa922))
* **scaffold:** install only the skills a project's stacks declare, not the whole core catalog ([b3c8a66](https://github.com/kouroshez/coding-os/commit/b3c8a662f20bc4af98322d50e845a8f16595e79e))
* **scaffold:** last critical-rules pointers name coding-os; link test covers commands ([78d972b](https://github.com/kouroshez/coding-os/commit/78d972b5f1339dfc540ccb7d70e911f107a6aa54))
* **scaffold:** migrate legacy Codex manifests, keep alias edits shared, gate sync-all and re-init ([f1e3e86](https://github.com/kouroshez/coding-os/commit/f1e3e8687a9df86d0d8459af06190977c5fbd1f1))
* **scaffold:** never probe a copied page's link outside the project ([88067d6](https://github.com/kouroshez/coding-os/commit/88067d6ec34b4d7cd08508552a68f930938d3bb0))
* **scaffold:** review round 1 — remedies every gate accepts, adapter-scoped paths, missing tests ([c1aec4a](https://github.com/kouroshez/coding-os/commit/c1aec4a7759f6f94181bab89c756c75101fb6760))
* **scaffold:** shipped rules say where the removed governance docs live ([75b1680](https://github.com/kouroshez/coding-os/commit/75b16803002313ee0ada104d30e0af1d1593f438))
* **scaffold:** skills are stored once in .agents/skills; Claude links its copies there ([e0511fb](https://github.com/kouroshez/coding-os/commit/e0511fb0ace96fcc9ab427ab64c906b0854685f3))
* **scaffold:** skip local-only state and leave every code-span form untouched ([8470003](https://github.com/kouroshez/coding-os/commit/8470003c2902d3d89f8d0038f6e3d6c4267bf7c8))
* **scaffold:** stop shipping caches, off-module rules, unscoped stack rules and dead links ([b71c011](https://github.com/kouroshez/coding-os/commit/b71c01135d4a7f95863c9898df848f859b6c6965))
* **scaffold:** validate managed-file paths, keep parked edits, and read installed agents from config ([0058934](https://github.com/kouroshez/coding-os/commit/0058934ce4fba5968bb30394225602668801fd9f))


### Performance

* **tests:** no test init loads the embedding model, in process or as a subprocess ([aab84bb](https://github.com/kouroshez/coding-os/commit/aab84bb79b91b0215d13c1c369927986986d80c2))
* **tests:** set the index opt-out at pytest start so class and module scaffolds see it ([8d01971](https://github.com/kouroshez/coding-os/commit/8d0197195345d33222b0bfac2ce051f6254d23b8))


### Changed

* **db:** drop restating comments around the open-transaction release ([184f202](https://github.com/kouroshez/coding-os/commit/184f202326678ebec690f5879783fb3915331caa))
* **graph:** read the reindex sentinel quietly and match the job without a pipe ([6247a67](https://github.com/kouroshez/coding-os/commit/6247a67cca38fea887d91f28d5a973f29a4afffa))
* **scaffold:** one tool-output list for both copy paths, and a test for the template mirror ([4ace363](https://github.com/kouroshez/coding-os/commit/4ace363109ae28970a09eabe43596db3f0668b71))
* **scaffold:** stop shipping coding-os's own governance docs into projects ([86f7b24](https://github.com/kouroshez/coding-os/commit/86f7b245a73d0d7dad2a96e97b78d23368d0dfb0))


### Documentation

* **memory:** ask before spending the operator's other provider plan ([45e8674](https://github.com/kouroshez/coding-os/commit/45e867420b2764575ed788977a835f3a27e181a3))
* **memory:** the verify ledger records only matrix commands run standalone ([72f75ce](https://github.com/kouroshez/coding-os/commit/72f75ceb432549487221f0b70dff3dc1494197b9))
* **playbooks:** an aged plant at the reindex lock path is removed with rm -rf ([5abb15d](https://github.com/kouroshez/coding-os/commit/5abb15dbb866ec6c6b4868a1493d37b8eea6179d))
* **playbooks:** plain wording for the reindex single-flight anti-pattern ([1fba3cc](https://github.com/kouroshez/coding-os/commit/1fba3cc39f2426a11f0ccf288b1d853e2c57fb81))
* **playbooks:** refresh the index entry for template-authoring ([76acf75](https://github.com/kouroshez/coding-os/commit/76acf754c71511473fd031f921b7034d34b5c20e))
* **review:** correct the measured review costs and state the rules as they are ([f500856](https://github.com/kouroshez/coding-os/commit/f5008560c44478701f94a3e2d88be643e2f6551f))
* **review:** state the dispatch rule as it is, not as it was ([9e3b0bd](https://github.com/kouroshez/coding-os/commit/9e3b0bd276b45fd583730493f8cf75a5ccc3d9ee))
* **rules:** shipped banner and git rules keep the agent contract; coding-os internals move to docs ([5e9751b](https://github.com/kouroshez/coding-os/commit/5e9751bcdfbdf9b9e410b94f98fe82771930a97e))
* **scaffold:** rag-config no longer names the removed thinking_os origin spec ([bb1edae](https://github.com/kouroshez/coding-os/commit/bb1edae0c2180d79dafd3844bb0a777266ea3333))
* **tasks:** mark TASK-1100 complete ([037ada1](https://github.com/kouroshez/coding-os/commit/037ada126248f5f5631e6aeaf25f2801e39c92f8))
* **tasks:** mark TASK-1101 complete ([2b866d5](https://github.com/kouroshez/coding-os/commit/2b866d5c6a07cfe76000a3289905fa9b7ee7c3f5))
* **tasks:** mark TASK-1102 complete ([020ece1](https://github.com/kouroshez/coding-os/commit/020ece13c3bdcb9f72de306dd78657ca7c222fc4))
* **tasks:** mark TASK-1103 and TASK-1104 complete ([9f59dbe](https://github.com/kouroshez/coding-os/commit/9f59dbe749ebed4dea12415691e1d7154ba06f38))
* **tasks:** mark TASK-1105 complete ([e899497](https://github.com/kouroshez/coding-os/commit/e899497442f75404f6134445ea373006f1e1e3a0))
* **tasks:** mark TASK-1106 and TASK-1107 complete ([e2b256a](https://github.com/kouroshez/coding-os/commit/e2b256a6d18278c68e435dd6a063fd073a1789ea))
* **tasks:** mark TASK-1108 complete ([6a63ac9](https://github.com/kouroshez/coding-os/commit/6a63ac97a6dd231b142bf98c8f29f9748436047f))
* **tasks:** mark TASK-1109 and TASK-1110 complete ([3def69f](https://github.com/kouroshez/coding-os/commit/3def69f803d48225ca6422207aae5b87323ee10d))
* **tasks:** mark TASK-1111 complete ([bdc2323](https://github.com/kouroshez/coding-os/commit/bdc2323d131c111c3d983c1cdd1eb40891c11e57))
* **tasks:** mark TASK-1112 and TASK-1113 complete ([7ba4971](https://github.com/kouroshez/coding-os/commit/7ba4971963bc3ad190bc7b0b7266add4a0ac3ac5))
* **tasks:** mark TASK-1114 and TASK-1117 complete ([a74e294](https://github.com/kouroshez/coding-os/commit/a74e294b9a79ee05bf0c0252b50f535ac2e8c747))
* **tasks:** mark TASK-1115 complete ([1c5f6a7](https://github.com/kouroshez/coding-os/commit/1c5f6a7dfc93b9489ff949414a78fcbfb4538474))
* **tasks:** mark TASK-1118 complete ([1afa3cf](https://github.com/kouroshez/coding-os/commit/1afa3cf1440cb4ac911a04a3ec61482b78a1e866))
* **tasks:** mark TASK-1122 complete ([8837a1d](https://github.com/kouroshez/coding-os/commit/8837a1dc02462490f84d9ec40cd9f28c4a4d839a))
* **tasks:** record TASK-1119 to TASK-1126 ([d0e1baa](https://github.com/kouroshez/coding-os/commit/d0e1baa0162f544eebfadbba4d4e18b435e63c5a))
* **tasks:** TASK-1114 blocked after three review rounds; TASK-1115 and TASK-1116 designed ([818a383](https://github.com/kouroshez/coding-os/commit/818a38352b0222443770003392d558195e0042f6))

## [0.4.2](https://github.com/kouroshez/coding-os/compare/v0.4.1...v0.4.2) (2026-11-24)


### Added

* **hooks:** show each task create and move live, one plain event per line ([6c41f25](https://github.com/kouroshez/coding-os/commit/6c41f2524e85493ffb8887edf31bf6fabbadec8c))
* **hooks:** show the session's board transitions each turn and the task status in the banner ([53b5521](https://github.com/kouroshez/coding-os/commit/53b552153f66dd3e86cda48096ec8a668dfd8a12))


### Fixed

* **adapters:** show the live board line for every MCP task tool, not only cos_task_move ([6d2b786](https://github.com/kouroshez/coding-os/commit/6d2b7868be2a5d3f3752bfbba2ee62c44c973adc))
* **cli:** cos update never reports or prunes a user-owned skill dir ([cf27b17](https://github.com/kouroshez/coding-os/commit/cf27b178392956c051e14a17d8169474a83c7294))
* **cli:** keep emoji literal when cos update rewrites settings.json ([c4fb1c9](https://github.com/kouroshez/coding-os/commit/c4fb1c9df662d3d87ee649163f74723074a7c0a9))
* **hooks:** code edits always run under the session's in_progress task ([aaa871c](https://github.com/kouroshez/coding-os/commit/aaa871c13886878ae90752eaa52dfc50375719d1))
* **scripts:** never overwrite a hand-written 00-index.md that has no auto-index fence ([ab368d8](https://github.com/kouroshez/coding-os/commit/ab368d8172f27bb49d54602037c658df67af0505))
* **templates:** brand-design states the raster/vector rule only in docs/brand.md ([d78062c](https://github.com/kouroshez/coding-os/commit/d78062c7c7abe4bfbb8e10d9a00b7575846a5931))
* **verify:** point the adapter and template suites at their split test files ([24bccf6](https://github.com/kouroshez/coding-os/commit/24bccf610e6ecdb9c3f62d4444a7f59527c1181f))


### Documentation

* **tasks:** mark TASK-1091, TASK-1092 and TASK-1093 complete ([0bec7c1](https://github.com/kouroshez/coding-os/commit/0bec7c182bb6bedbdb3b3f580b9481823f761ea0))
* **tasks:** mark TASK-1095 and TASK-1096 complete ([f5c9c7b](https://github.com/kouroshez/coding-os/commit/f5c9c7b9d7f3e1c34ca874f0e2c652a810b667ba))
* **tasks:** mark TASK-1097 complete ([47af2f1](https://github.com/kouroshez/coding-os/commit/47af2f1f7c304115c51c25e4e9deb375ec10279d))
* **tasks:** mark TASK-1098 complete ([a5c0563](https://github.com/kouroshez/coding-os/commit/a5c0563b8b8670ca6e2b6e653d2dfb3d201f1809))
* **tasks:** mark TASK-1099 complete ([79b0c3a](https://github.com/kouroshez/coding-os/commit/79b0c3a8368696247cb2b262912bc7a6a131ff9b))

## [0.4.1](https://github.com/kouroshez/coding-os/compare/v0.4.0...v0.4.1) (2026-11-23)


### Added

* **templates:** add brand-design stack for non-code brand and design projects ([3b4ce68](https://github.com/kouroshez/coding-os/commit/3b4ce68939fa16b7bbba77e3435b4ae24211feea))


### Fixed

* **adapters:** anchor Claude hook commands on CLAUDE_PROJECT_DIR ([12a641b](https://github.com/kouroshez/coding-os/commit/12a641bb144b6e2bdab3ed3d2ec892ad834099aa))

## [0.4.0](https://github.com/kouroshez/coding-os/compare/v0.3.25...v0.4.0) (2026-11-07)


### ⚠ BREAKING CHANGES

* **cognition:** drop the cognition tables, retire Rules 15 and 17, clean Hub modules and settings
* **cognition:** remove the automatic role chain and its six hooks
* **cognition:** remove trajectory, metrics, learning, backtrack and ambiguity tools
* **hub:** drop the Roles view and /api/roles; split Skills and MCP into project vs global
* **hub:** drop Cognition traces/cost/quota, Search, Design and Marketplace; Roles join Config
* **memory:** delete the DB-backed agent memory tools, hooks, code and Hub page

### Added

* **adapters:** move to claude-agent-sdk 0.2.174 and openai-codex 0.163 with current model catalogs ([4734767](https://github.com/kouroshez/coding-os/commit/473476791bf5951726b878f05fa5c5b41bf95cb8))
* **cli:** commit adapter dirs so a fresh clone of a project is agent-ready ([9e579bf](https://github.com/kouroshez/coding-os/commit/9e579bf43df8f0d98aa77e7ef702bc0b57bf8268))
* **graph_os:** ratchet duplicate code so verify fails on a new copy-paste ([d4d7f38](https://github.com/kouroshez/coding-os/commit/d4d7f380d4348b67c5744bc430feb2242dbad2ed))
* **graph:** catch the graph up at session start with files changed outside the agent ([1f670f8](https://github.com/kouroshez/coding-os/commit/1f670f8df9c5fc512513862b10e77a914cd05845))
* **hooks:** block edits to shared files without a graph consult in new projects ([a3f06d6](https://github.com/kouroshez/coding-os/commit/a3f06d6e337a4db015c9e48fc3e88e591bfb09b7))
* **hooks:** checkpoint an oversized WAL at Stop with wal-guard ([003e5d6](https://github.com/kouroshez/coding-os/commit/003e5d60a6c9e0ad9feb9bcdec4be6ef84182243))
* **hub:** bring back the Memory tab as a read-only view of the .agents/memory files ([bba86f6](https://github.com/kouroshez/coding-os/commit/bba86f6390a58423b241fc9aec01273f8f80f784))
* **hub:** drop the Roles view and /api/roles; split Skills and MCP into project vs global ([d94dd1b](https://github.com/kouroshez/coding-os/commit/d94dd1b85c05571b5e54e3a4a3f175f1c470c237))
* **hub:** redesign Sessions, group MCP servers by adapter, restyle the Roles roster ([4753d5a](https://github.com/kouroshez/coding-os/commit/4753d5a340586ec9db6de735fe9bd58e797f68b4))
* **memory:** give every agent the .agents/memory index, Dana-style, with a structural lint ([4cacdb6](https://github.com/kouroshez/coding-os/commit/4cacdb617d916351fd1ccced9d90b77d1f281549))


### Fixed

* **adapters:** render trusted lessons without a seen-counter so MEMORY.md stops churning ([f716109](https://github.com/kouroshez/coding-os/commit/f716109ad0e426d6d801155334309326c2f33fa6))
* **board:** archive aged cards in the DB only so the nightly job stops committing them ([b6e344d](https://github.com/kouroshez/coding-os/commit/b6e344dd9e4cf47a70da8956908635a49beea71e))
* **ci:** clear the 18 root-suite failures the earlier red step had hidden ([1d5887d](https://github.com/kouroshez/coding-os/commit/1d5887d6e06cce85b351ef3583c5d9a0a17b173a))
* **ci:** stop running the deleted scheduled suite in CI and the verification matrix ([4506373](https://github.com/kouroshez/coding-os/commit/45063733189415d51c92820166fc92c8213cd100))
* **cli:** drop the retry promise from the blocked-checkpoint warning ([a65af74](https://github.com/kouroshez/coding-os/commit/a65af74151cc0fffc8eb2e5f023fea17f11226c2))
* **cli:** link a project's own skill from its repo source and vendor library skills ([6691498](https://github.com/kouroshez/coding-os/commit/66914988565004607c02a4f7bab440e75efa3f1d))
* **cli:** never copy a template's __pycache__ into a scaffolded project ([cb31d9e](https://github.com/kouroshez/coding-os/commit/cb31d9e41329d3254d0500d6778b631fc9e09f8c))
* **deps:** cap mcp below 2 so a fresh tool install keeps FastMCP ([291a93f](https://github.com/kouroshez/coding-os/commit/291a93f06fafaec94461f992b12d923079e541dd))
* **graph_os:** count only dotted heads, not prose or units, in string annotations ([87c2946](https://github.com/kouroshez/coding-os/commit/87c2946d6207256089e7fc7a411d619067c1f583))
* **graph_os:** keep Astro calls inside template literals, after void tags and near regexes ([2844fc0](https://github.com/kouroshez/coding-os/commit/2844fc02263722bea01db716cf097e6d988ca9e8))
* **graph_os:** keep stack build caches, virtualenvs and build wrappers out of the graph ([a036f81](https://github.com/kouroshez/coding-os/commit/a036f81bd1aec9a19cfcdbdbc0ea38234fbe7776))
* **graph_os:** read tsconfig include and files entries against the config's folder ([98678ec](https://github.com/kouroshez/coding-os/commit/98678ec1d8558cb20086404e620aeefa33a3b7f7))
* **graph:** resolve typed receivers and core. facades; stop dead_code, resolve and search misleading ([f1ce3b3](https://github.com/kouroshez/coding-os/commit/f1ce3b393627c38d62651dbfebf013d413e86b93))
* **hooks:** record no verify PASS when a pipe or ; could have hidden the suite failing ([4ec47ae](https://github.com/kouroshez/coding-os/commit/4ec47ae703ed8bdfa75950bf6dd69f9f773a0ef3))
* **hooks:** reject a flag where write-state.sh expects a state file ([66365c9](https://github.com/kouroshez/coding-os/commit/66365c92cd220281c8cae501bb0f39d1623cab59))
* **hooks:** run board and verify gates through the cos interpreter in consumer projects ([88b7842](https://github.com/kouroshez/coding-os/commit/88b7842eee60daed3578c4fef05965616c62fa0c))
* **hooks:** run dependency-needing helpers under the cos interpreter, not bare python3 ([c1ae240](https://github.com/kouroshez/coding-os/commit/c1ae2404fa8a324d5812d2f8c1b48405c5130de8))
* **hub:** close SSE streams in hidden tabs so open tabs stop exhausting the socket pool ([8065846](https://github.com/kouroshez/coding-os/commit/8065846c6e9a0d34451f582980b4951c1019a9ce))
* **hub:** keep tests away from the operator's hub via COS_HUB_DIR ([d72486b](https://github.com/kouroshez/coding-os/commit/d72486bcdd618de73e2b34dc71575b6b191cca03))
* **hub:** list the verified codex catalog instead of the one model in config.toml ([254a2af](https://github.com/kouroshez/coding-os/commit/254a2afc969b2a956e6d7cb10d3eb8dd6c366bae))
* **hub:** stop the header overflowing narrow screens and lift low-contrast text to AA ([0f76e21](https://github.com/kouroshez/coding-os/commit/0f76e2163d1e29e095c289490291029032526d09))
* **search:** match any query word in the lexical fallback of task, memory and doc search ([5340a9e](https://github.com/kouroshez/coding-os/commit/5340a9e164587ad84e40a8f559ae3eee54458b3a))
* **tests:** stop replaying migrations past v55 and drop the removed situation tests ([6371324](https://github.com/kouroshez/coding-os/commit/6371324754d55e7919d087df9c37db9572dd12c7))
* **web:** refuse an off-loopback Hub bind by the host run_server binds, not only COS_WEB_HOST ([cfa6ab8](https://github.com/kouroshez/coding-os/commit/cfa6ab8e1dcfeb975838d4f0763df984134a9c0c))


### Performance

* **hooks:** source cos-env.sh and log a hook in ~19ms instead of ~60ms ([47ae55d](https://github.com/kouroshez/coding-os/commit/47ae55d18ebc9e40e3679a0a1ae9819fabde0c2d))


### Changed

* **cognition:** drop the cognition tables, retire Rules 15 and 17, clean Hub modules and settings ([4d05ab3](https://github.com/kouroshez/coding-os/commit/4d05ab399a4c95c5fc3b2e0cad5426ff83bed2f0))
* **cognition:** remove the automatic role chain and its six hooks ([6c5b64c](https://github.com/kouroshez/coding-os/commit/6c5b64c06f85974a867fd04ed6f7394f39eb0937))
* **cognition:** remove trajectory, metrics, learning, backtrack and ambiguity tools ([df3d111](https://github.com/kouroshez/coding-os/commit/df3d1112dbd63248dc7881fcd6d4313a89ab8015))
* **cognition:** resolve dispatch models from policy and role prefs only ([bc353e9](https://github.com/kouroshez/coding-os/commit/bc353e9f87f4851db1238108897ae039a8a7857d))
* **hub:** drop Cognition traces/cost/quota, Search, Design and Marketplace; Roles join Config ([aa64683](https://github.com/kouroshez/coding-os/commit/aa646839a421cbb3c57219a68554a008c6672f0a))
* **memory:** delete the DB-backed agent memory tools, hooks, code and Hub page ([a90944b](https://github.com/kouroshez/coding-os/commit/a90944be06567a4c7c055b512d838352b3dc136f))
* remove the nightly maintenance job and age-based task archiving ([f597d64](https://github.com/kouroshez/coding-os/commit/f597d64b6d64de510941c456ee1a2efab939865f))


### Documentation

* **governance:** close the two bounded risks as known limitations and narrow RISK-004 ([5d43bca](https://github.com/kouroshez/coding-os/commit/5d43bcab90831aa3f76841c5da18a119ff1bd6ec))
* **governance:** name the slow suites that really run only nightly in RISK-004 ([634f336](https://github.com/kouroshez/coding-os/commit/634f33680d610d279e8b1e4026148808cdb54204))
* **governance:** re-triage RISK-001/002/004 and lower the table-count floor after v55 ([d75eee7](https://github.com/kouroshez/coding-os/commit/d75eee79b5e3e28ba8f2a36d8f29ac35d0881ffe))
* **graph_os:** record the WAL staying bounded in a -j 4 build under load ([48ae5f3](https://github.com/kouroshez/coding-os/commit/48ae5f3cce1e1786e52c2b1e2934ef5ea616ab65))
* **memory:** carry foreign WIP across a clean-clone fast-forward ([2ada752](https://github.com/kouroshez/coding-os/commit/2ada752105e46e5cb5eae61efd598b7b863fb174))
* **memory:** record that the Playwright extension tab is hidden and shares the socket pool ([4367478](https://github.com/kouroshez/coding-os/commit/4367478624a7aee0e009ddd6bfa61b307e2c4b2b))
* **tasks:** close TASK-1053 ([6003f9c](https://github.com/kouroshez/coding-os/commit/6003f9c157445892e9c6dc4d5535a70c8013daa9))
* **tasks:** close TASK-1055 ([5bf8f3b](https://github.com/kouroshez/coding-os/commit/5bf8f3b6dc98b41f7b8ebc3f810ef23ba402af81))
* **tasks:** close TASK-1056 ([a11e137](https://github.com/kouroshez/coding-os/commit/a11e1372c68d82193c058d5aa15f23fabaafec03))
* **tasks:** close TASK-1058 ([3cc0a2a](https://github.com/kouroshez/coding-os/commit/3cc0a2a5cab6520b3ce35a2c7421a11c13874f37))
* **tasks:** close TASK-1059 ([53df62a](https://github.com/kouroshez/coding-os/commit/53df62a3f07f0d1889274eef032e6ff336593edb))
* **tasks:** close TASK-1065 and TASK-1066 with their work logs ([c7e2d59](https://github.com/kouroshez/coding-os/commit/c7e2d59909c3045264daecf3181f4f42457353ce))
* **tasks:** close TASK-1074 with its verification log ([9e43400](https://github.com/kouroshez/coding-os/commit/9e434000398c57c100181ac52252dea026f60f2f))
* **tasks:** close TASK-1075 with its verification log ([f4a60f5](https://github.com/kouroshez/coding-os/commit/f4a60f5343fcbad5ea5e600fa1683075950f6130))
* **tasks:** close TASK-1076 ([67873c7](https://github.com/kouroshez/coding-os/commit/67873c75938c06820f8fa208d29fccab2b726941))
* **tasks:** close TASK-1077 ([01be4e1](https://github.com/kouroshez/coding-os/commit/01be4e15c95941f8f5303d21fdc9b1fad1f7f92d))
* **tasks:** close TASK-1078 ([758c9f1](https://github.com/kouroshez/coding-os/commit/758c9f1d4b6a3b5e3ae96ced9799e669b7ada2c2))
* **tasks:** close TASK-1079 ([eaf8c3f](https://github.com/kouroshez/coding-os/commit/eaf8c3fd78902fc2001bbe9270bdbceed5633b6b))
* **tasks:** close TASK-1080 ([24614f2](https://github.com/kouroshez/coding-os/commit/24614f24a5610b3d6d8d7f629a8861553565e674))
* **tasks:** close TASK-1081 ([6c07df9](https://github.com/kouroshez/coding-os/commit/6c07df9ee9e83d0d918f43f2bb4cbb4967eb3d79))
* **tasks:** close TASK-1082 ([74cc26b](https://github.com/kouroshez/coding-os/commit/74cc26b8225f81339bf0bae1e4be37558db7c590))
* **tasks:** close TASK-1085 ([791f98f](https://github.com/kouroshez/coding-os/commit/791f98fd83be792378061d78d765213b7ebbf3bc))
* **tasks:** close TASK-1086 ([e933a30](https://github.com/kouroshez/coding-os/commit/e933a30c1d2fb139d0674cb8c97b4bb5a0db693f))
* **tasks:** close TASK-1087 ([a0a3d17](https://github.com/kouroshez/coding-os/commit/a0a3d178944a733a37b58b9a99897cb8a872e29a))
* **tasks:** close TASK-1088 ([7c06d1d](https://github.com/kouroshez/coding-os/commit/7c06d1d03468e8b9aa0fd95088e8e714196f1157))
* **tasks:** close TASK-1089 ([fe6edde](https://github.com/kouroshez/coding-os/commit/fe6eddeb6f77b02e9e7a1e6deb68124e34ea0a99))
* **tasks:** close TASK-1090 ([a70dcfa](https://github.com/kouroshez/coding-os/commit/a70dcfa8ed674bc43b7a853c81e34d9ad83279ee))
* **tasks:** drop a private repo name from the TASK-1048 file name and work log ([7e33987](https://github.com/kouroshez/coding-os/commit/7e33987486e7064c7433d1afef293291101d19cf))
* **tasks:** mark TASK-1075 complete ([1da7017](https://github.com/kouroshez/coding-os/commit/1da7017850b7065964316b8e5067229263546a1b))
* **tasks:** mark TASK-1090 complete ([8957954](https://github.com/kouroshez/coding-os/commit/8957954539f8354ddc5dbb7e241bfc4823ec1c80))
* **tasks:** record the consumer-readiness audit fixes TASK-1060..1071 ([f4954cc](https://github.com/kouroshez/coding-os/commit/f4954cc37e942411a4a1c1e9a4565a3039f8ccd1))

## [0.3.25](https://github.com/kouroshez/coding-os/compare/v0.3.24...v0.3.25) (2026-10-07)


### Added

* **graph_os:** find blocks copied inside different code with opt-in fragment clones ([5b30b2c](https://github.com/kouroshez/coding-os/commit/5b30b2c4b41e7ed71c18c966931648f86141ffa5))
* **graph_os:** find copy-pasted code from per-symbol body fingerprints ([41194fb](https://github.com/kouroshez/coding-os/commit/41194fbdf1edab65cb2c10116ef7896518d80d80))
* **graph_os:** give Go interface methods nodes and link the types that implement them ([ead0480](https://github.com/kouroshez/coding-os/commit/ead0480c1a17b3d3105ab1361e81a40b15023e97))
* **graph_os:** index Astro, MDX, .mts/.cts, .bash/.zsh and shebang scripts ([af7ee0e](https://github.com/kouroshez/coding-os/commit/af7ee0e452f143292c0b471ee7d3d1d174c33f7a))
* **graph_os:** index go.mod requires and report undeclared and unused Go modules ([5142dbe](https://github.com/kouroshez/coding-os/commit/5142dbe2ca5c4777bf62d40074d314826107d199))
* **graph_os:** link the components an Astro template renders and the functions it calls ([4c4207e](https://github.com/kouroshez/coding-os/commit/4c4207e46f9faecbd1e613a94342409eb8918b65))
* **graph_os:** page cos_graph_references with an offset past the token-budget trim ([cd4e0d2](https://github.com/kouroshez/coding-os/commit/cd4e0d2db85e12aa4c1d096d16ee7941f41371d7))
* **graph_os:** page impact and duplicates past the token budget with offset ([9c7ad2e](https://github.com/kouroshez/coding-os/commit/9c7ad2e9501a740ca64ca8cbfa8b5665ee976dc9))
* **graph_os:** read Expo Router, Astro and TanStack file routes by the package's router ([f826013](https://github.com/kouroshez/coding-os/commit/f82601303b7ca439ae443292da4d2cc8f2de3ae5))
* **graph_os:** read Fiber routes on struct fields, inline groups, Add, RouteChain and Domain ([7ff8240](https://github.com/kouroshez/coding-os/commit/7ff8240527606e48c3ca7978589e9d292b1ff3d1))
* **graph_os:** report a Python import of a name its repo module does not define ([c6407c6](https://github.com/kouroshez/coding-os/commit/c6407c6013c730b96dccc9781ad4eef725ace350))
* **graph_os:** report Go calls into packages never imported and index grouped var blocks ([669f5e7](https://github.com/kouroshez/coding-os/commit/669f5e70d9f7722a65ad54d55d520aa96d71e206))
* **graph_os:** report names the code uses but never defines or imports ([4c60c9d](https://github.com/kouroshez/coding-os/commit/4c60c9d5111becf142b011fb9ecf395516a1b544))
* **graph_os:** report undeclared npm and Python dependencies and unused npm dependencies ([42f1cde](https://github.com/kouroshez/coding-os/commit/42f1cdedca3c8e36abe18f6d1229701ea9d061a5))
* **graph_os:** resolve Go method calls through the declared type of their receiver ([9e1038a](https://github.com/kouroshez/coding-os/commit/9e1038a0781ea79de93a5c1c4f6a1bc60ec3ad13))
* **graph_os:** resolve site-absolute MDX links and link MDX imports and components ([3fb0d56](https://github.com/kouroshez/coding-os/commit/3fb0d562a9347085f2e7c84283d45c1a88c3141a))


### Fixed

* **cli:** checkpoint the WAL during a serial graph-reindex and after its link pass ([d881977](https://github.com/kouroshez/coding-os/commit/d8819774dc5bfd7bea64db7dfadb8add121b3e61))
* **cli:** give up a reader-blocked graph-reindex WAL checkpoint after 3 s and warn about it ([fe6165b](https://github.com/kouroshez/coding-os/commit/fe6165b7cce3a87bdf979145da442a7f2e1969a8))
* **cli:** stop killed graph-reindex -j workers from orphaning and make Ctrl+C cancel queued work ([a32ab10](https://github.com/kouroshez/coding-os/commit/a32ab101fd74b6910572e950cf3c803f996f4dd4))
* **graph_os:** annotate the new walk and Go resolver helpers for mypy ([19f11b0](https://github.com/kouroshez/coding-os/commit/19f11b038dd75ea01ab9067747770dd77df766b8))
* **graph_os:** bind from-package imports of a submodule to its file, also at edit time ([1256030](https://github.com/kouroshez/coding-os/commit/125603013062384d48a1fe846c6f3a7e4ee85281))
* **graph_os:** bind inherited self, cls and super calls to the base method that defines them ([bb62646](https://github.com/kouroshez/coding-os/commit/bb62646d535f42d29c1a2ce648de18d4d9df2530))
* **graph_os:** bind names destructured from a TS dynamic import like an import ([f601f90](https://github.com/kouroshez/coding-os/commit/f601f90ed7e3956810bbd9d43bffd98b1e69208f))
* **graph_os:** bind only self.m() and cls.m() to the enclosing class's own method ([3d74eb2](https://github.com/kouroshez/coding-os/commit/3d74eb219f5732ad577dc3478b142e99d8394be3))
* **graph_os:** bind TS imports by exported name and give exported values a node ([b172f46](https://github.com/kouroshez/coding-os/commit/b172f4641cb0deac13a4b34307e3dca23e2a3770))
* **graph_os:** check TS names through barrels and trust CommonJS exports and ambient globals ([fa012dc](https://github.com/kouroshez/coding-os/commit/fa012dcea68288fd7ea6d3533cce03035ab7c6cf))
* **graph_os:** clear the 13 mypy errors that held CI red and guard ast.TypeAlias on py3.10 ([d284e3b](https://github.com/kouroshez/coding-os/commit/d284e3b7801bcdc94d8a173164a65cc35940c041))
* **graph_os:** compare Go method signatures, ambiguous promotion and package clauses for implements ([eba1fcf](https://github.com/kouroshez/coding-os/commit/eba1fcf2e3f6641b8234423235a780653ce52d7c))
* **graph_os:** compose a Fiber sub-app at every mount and through an *fiber.App parameter ([a2cdedf](https://github.com/kouroshez/coding-os/commit/a2cdedf0175d60a19cd0f206cab46574e0ac8614))
* **graph_os:** compose FastAPI route paths across the files that build them ([fbfc535](https://github.com/kouroshez/coding-os/commit/fbfc5359312ce60136f3f532dbea2e3d8e3a3cdb))
* **graph_os:** compose FastAPI routes through constants, every mount, app.mount and sub-projects ([237aa14](https://github.com/kouroshez/coding-os/commit/237aa140ecc3a3eb12179926d160421ffbd8573c))
* **graph_os:** compose Fiber route prefixes passed in from another file or package ([3b3674f](https://github.com/kouroshez/coding-os/commit/3b3674f368548b269bca5da3a3cec7ddd0d6fe1c))
* **graph_os:** count a file's dependents through every node it defines, not only its module ([783d400](https://github.com/kouroshez/coding-os/commit/783d400cf074daeae2c117fe5f71c62fdbb7d8b7))
* **graph_os:** count astro:* virtual-module imports toward astro's fan-in ([4ec8b77](https://github.com/kouroshez/coding-os/commit/4ec8b77e0c62c580ab4348c1f5dd3ce27958caad))
* **graph_os:** count every file that imports a library, deep and type-only imports included ([f56d195](https://github.com/kouroshez/coding-os/commit/f56d195407cbbe6f0011faf4b7eaa6f1fd1755d3))
* **graph_os:** count renders and calls through variables in default references ([24c5c47](https://github.com/kouroshez/coding-os/commit/24c5c47809dd9510680c4bd1398fa09c107d59a3))
* **graph_os:** derive inherited Python calls afresh each run along the C3 method order ([054b8ec](https://github.com/kouroshez/coding-os/commit/054b8ece168b94b11a3cca33cc15755d436146a8))
* **graph_os:** follow Python facade re-imports to the defining function ([8260c9b](https://github.com/kouroshez/coding-os/commit/8260c9bf8d971570adca55027572a27dd234f236))
* **graph_os:** follow renamed TS re-exports, find barrel cycles, link platform twins ([7b79e6a](https://github.com/kouroshez/coding-os/commit/7b79e6a599aebc3f6acbbdedc312cfe620a8997b))
* **graph_os:** follow shell sources, helper runs and library calls across files ([e945c7e](https://github.com/kouroshez/coding-os/commit/e945c7ee7e42bc4aab8a9cf65930c5d0639e6f77))
* **graph_os:** forget a deleted file's cache rows so restoring it reindexes ([dda4322](https://github.com/kouroshez/coding-os/commit/dda4322164e1c57dd67a4d6029d8320d6c84318f))
* **graph_os:** give Python module-level names a node their importers bind to ([827adc7](https://github.com/kouroshez/coding-os/commit/827adc7b6ab184922fd874d752ef9ef2b3844699))
* **graph_os:** give TS class expressions and mixin classes their methods ([a905a10](https://github.com/kouroshez/coding-os/commit/a905a10e45c791d68f004ea75a16bc74880adcc8))
* **graph_os:** guard a type switch without an alias and drop an unused type ignore ([a1237b7](https://github.com/kouroshez/coding-os/commit/a1237b7a0690c9e4d443c78bf090fb261f4f3e97))
* **graph_os:** hang Go methods declared apart from their type off the type itself ([6b7a239](https://github.com/kouroshez/coding-os/commit/6b7a23906b9bad1d0fc05aefe20e108550729cac))
* **graph_os:** honour go.mod ignore directories and pin C3 to python.org's example ([c9ccfb9](https://github.com/kouroshez/coding-os/commit/c9ccfb9b7c4376dd92981c75e89f35ce6718a682))
* **graph_os:** index Python defs under compound statements and bind class, star and submodule calls ([e8b5ea5](https://github.com/kouroshez/coding-os/commit/e8b5ea5c8f41898648ebc95dbfc05186835a5f58))
* **graph_os:** keep a Go type's methods from sibling files across a reindex of its file ([16c5780](https://github.com/kouroshez/coding-os/commit/16c578074a81c04de3694e940643bd490cc45cca))
* **graph_os:** keep a node's kind and label when an importer upserts its stub ([ebb8ea4](https://github.com/kouroshez/coding-os/commit/ebb8ea4e80c22950af8ca3e4a1297e4901aedb2b))
* **graph_os:** keep abstract interface methods out of dead-code and test-gap lists ([400a57a](https://github.com/kouroshez/coding-os/commit/400a57a6a1a25fc0463efeafde3248371580d4c4))
* **graph_os:** keep declared Python dependencies off same-named repo files, drop self-loops ([85611b9](https://github.com/kouroshez/coding-os/commit/85611b901136834e710f150b658418b68538407c))
* **graph_os:** keep Go declarations inside functions out of the package symbols ([6dd0dff](https://github.com/kouroshez/coding-os/commit/6dd0dff761cc36f897b4ad0c54974035c6b92a16))
* **graph_os:** keep Go import ids whole and Go library stubs off Python files ([39fe861](https://github.com/kouroshez/coding-os/commit/39fe8614428413cb227334b1396977ba8086e53d))
* **graph_os:** keep Go type parameters out of type and call edges ([2b2ff63](https://github.com/kouroshez/coding-os/commit/2b2ff632157631279f8529d60d2c3542103b63e4))
* **graph_os:** keep go.mod gap reports off testdata and modules with unindexed Go code ([d15287b](https://github.com/kouroshez/coding-os/commit/d15287b4b1fcaa3b8b837ca96a451855871b3f02))
* **graph_os:** keep inbound cross-file edges when a file is reindexed ([977f2b9](https://github.com/kouroshez/coding-os/commit/977f2b9e4cbec4290b01b371f5d8823dff1f16d2))
* **graph_os:** keep literals in a data table's clone fingerprint so same-shaped tables are no copy ([e7e5623](https://github.com/kouroshez/coding-os/commit/e7e5623baffb0884943670253e787b7440de4045))
* **graph_os:** keep lockfiles and excluded paths out of the graph on both index paths ([dca4bee](https://github.com/kouroshez/coding-os/commit/dca4bee4933ae0db616fb72156dbe3abb05f3ecc))
* **graph_os:** keep semicolon-free exports, list every back-to-back copy and bound fragment memory ([e0ec05e](https://github.com/kouroshez/coding-os/commit/e0ec05e1fc1a3065eb96de0773280d69ef750000))
* **graph_os:** keep the file node in a file's impact walk so sourcing scripts show at depth 1 ([5da5d88](https://github.com/kouroshez/coding-os/commit/5da5d88429864401479111778ebd12777d77aed7))
* **graph_os:** keep the Python facade fallback off path-keyed TS stubs ([84e7730](https://github.com/kouroshez/coding-os/commit/84e77301caed54c1c90de986bb7f3e397f3b7c42))
* **graph_os:** keep TS member chains whole and key X.m() by export only for namespace imports ([192feac](https://github.com/kouroshez/coding-os/commit/192feac06dbb155cd1fdc164711bf470d7409f25))
* **graph_os:** keep TYPE_CHECKING imports type-only and the first of a fallback import ([220afc8](https://github.com/kouroshez/coding-os/commit/220afc83c550c95a3f160eb4040a93058b25b44b))
* **graph_os:** keep URL strings intact when stripping JSONC comments ([e659222](https://github.com/kouroshez/coding-os/commit/e6592226836d85fdd3e242f745b08ffda988bc56))
* **graph_os:** key the per-file cache on the tsconfig and go.mod a file resolves through ([bd473a8](https://github.com/kouroshez/coding-os/commit/bd473a85343fae0cfbb73aab97c3a8e96c8dd35e))
* **graph_os:** let a value re-export outweigh a type-only one and an include climb out by ../ ([66388c7](https://github.com/kouroshez/coding-os/commit/66388c75975a638e1ef9c2eba2ee577abc57f554))
* **graph_os:** let only a sealed Go interface's own package implement it ([e1d2331](https://github.com/kouroshez/coding-os/commit/e1d233129a9663e8c17abc661a006964d3cda9cb))
* **graph_os:** link FastAPI dependencies named in annotations, aliases and module attributes ([ed31944](https://github.com/kouroshez/coding-os/commit/ed3194482b537378f63b6fdd91bc5cbd640ad391))
* **graph_os:** link Go calls, types and imports across files and packages ([fecdf07](https://github.com/kouroshez/coding-os/commit/fecdf073641b678b063f3e48cf30a96911ef78ed))
* **graph_os:** normalise tsconfig extends paths and read package presets and the array form ([47ad6eb](https://github.com/kouroshez/coding-os/commit/47ad6eb53656e5a7101cd219bc8f9dc1912ec4b7))
* **graph_os:** point FastAPI handlers in factories, classes and imports at their real nodes ([dfbdc25](https://github.com/kouroshez/coding-os/commit/dfbdc25e8f2adfbc5e174f3cd5ef1266ec316afd))
* **graph_os:** point Go handles_test at the test function, not a shared name stub ([8cdcd0d](https://github.com/kouroshez/coding-os/commit/8cdcd0d8effc97dcca7f5ce77dc12d37975f2a4b))
* **graph_os:** prune every ID an extractor stamps so renamed TS symbols do not linger ([61d4c63](https://github.com/kouroshez/coding-os/commit/61d4c63d36a98dc30be4d2595d4f5511899d79f3))
* **graph_os:** put TS imports on their own line and keep type-position imports type-only ([56549ab](https://github.com/kouroshez/coding-os/commit/56549ab54eb613bfb36441c56610d1cf92e8fe50))
* **graph_os:** re-read a pruned node's dependents and relink the callers of names a file gains ([792313b](https://github.com/kouroshez/coding-os/commit/792313b974b1195c16cd9b255e3eb417dbafd939))
* **graph_os:** re-read Go files once for the Fiber mount composition ([980c176](https://github.com/kouroshez/coding-os/commit/980c1763b0d27d65c414b96edf20bdc0ff95757e))
* **graph_os:** re-read Python files once so stored dependency misbindings are dropped ([86ba9d7](https://github.com/kouroshez/coding-os/commit/86ba9d729f2a8669eedfa7ebca43c6473917bcbe))
* **graph_os:** re-read unchanged files once after an extractor upgrade ([5649c6a](https://github.com/kouroshez/coding-os/commit/5649c6a2148271328c39275abfbae01d0cff5d72))
* **graph_os:** read a Python file newer than the interpreter with tree-sitter instead of dropping it ([a409084](https://github.com/kouroshez/coding-os/commit/a4090844be7ac5a86832e8c450c238a80f1d09ca))
* **graph_os:** read a TS arrow function wrapped in satisfies or as as a function ([266b044](https://github.com/kouroshez/coding-os/commit/266b04459e19ed2778a3b6608db9ecf1426e84d9))
* **graph_os:** read CommonJS require as an import that binds names ([2c26381](https://github.com/kouroshez/coding-os/commit/2c263811e0da73b3ccd0eecebe078ae5215d3a24))
* **graph_os:** read every contract registration and page it by scope, offset and limit ([7a06d82](https://github.com/kouroshez/coding-os/commit/7a06d8273b3b3701d648a2916e3030da30bd6b7c))
* **graph_os:** read Fiber routes from typed routers with the last argument as handler ([dc50c43](https://github.com/kouroshez/coding-os/commit/dc50c4320a13a9213444c6ddc898ca4860d589fc))
* **graph_os:** read file-route forms: underscore folders, compound params, md pages, re-exports ([14375bd](https://github.com/kouroshez/coding-os/commit/14375bdd2b2ccb0c838b2e18e2833a21c72c76e1))
* **graph_os:** read shell functions in dead_code and keep trap and export -f handlers alive ([57f8c1e](https://github.com/kouroshez/coding-os/commit/57f8c1ea3599579af81ab64293b63f07b3dd422a))
* **graph_os:** read shell script-dir idioms and run forms, report lost shell functions ([00ced37](https://github.com/kouroshez/coding-os/commit/00ced376d683c1ef9c5202a9c009022778924ed0))
* **graph_os:** read tsconfig paths before # imports and keep type-only re-exports ([7b183c4](https://github.com/kouroshez/coding-os/commit/7b183c46e4efba71a322fa886fad2bbe569ed84e))
* **graph_os:** rebuild composed Fiber routes each run and key provisional ones by owner ([c9753b2](https://github.com/kouroshez/coding-os/commit/c9753b26423d90a4e3b3248d75b8704ddaa0a205))
* **graph_os:** record an indexed doc as in sync, not as a failed reindex ([ec0df7a](https://github.com/kouroshez/coding-os/commit/ec0df7ac611f2a00c67c3855a5a98df99ced559a))
* **graph_os:** report an unimported module named in a dotted string annotation ([3e76132](https://github.com/kouroshez/coding-os/commit/3e76132e49139eb0bbd3d8fbab36ac7a8970ae26))
* **graph_os:** resolve a bare Python call by scope, never to a method or a sibling's nested function ([348e3c8](https://github.com/kouroshez/coding-os/commit/348e3c8c9ee460036e9cbadecd8b1fc71b19e2b7))
* **graph_os:** resolve Go local replaces and count in-repo sibling module imports as used ([d09cdcb](https://github.com/kouroshez/coding-os/commit/d09cdcb63f10963e3c1804fcdbdd1d9ad4cfa7ea))
* **graph_os:** resolve Go shadowing, generics, package clauses, several init and build-tag twins ([ae21298](https://github.com/kouroshez/coding-os/commit/ae21298b239d04b693848d015fe4570c48eef4f2))
* **graph_os:** resolve Python attribute calls, module attributes and relative imports ([d36c15e](https://github.com/kouroshez/coding-os/commit/d36c15ea0174a8b14279dd90c6586ff4b09997ce))
* **graph_os:** resolve TS project references, fallthrough exports, workspace presets and # imports ([be7596a](https://github.com/kouroshez/coding-os/commit/be7596ae3d33dde8e9110bea57d111b57b5464bf))
* **graph_os:** resolve TS/JS imports like TypeScript and link them across files ([7be6958](https://github.com/kouroshez/coding-os/commit/7be6958d684944d5b067c6a5d7a508dfa4cdeb67))
* **graph_os:** scan only the code of an Astro expression, not its strings, comments or JSX text ([59dc7a3](https://github.com/kouroshez/coding-os/commit/59dc7a39d610ccfb0e2bd7a19e860a3622765d16))
* **graph_os:** scope Astro client scripts, read only processed ones and import script src ([059999f](https://github.com/kouroshez/coding-os/commit/059999f4daace9f023b4da114c4061893d926595))
* **graph_os:** scope Go locals by position, skip generator package clauses, match builtin aliases ([e574e91](https://github.com/kouroshez/coding-os/commit/e574e918c0a328cb892fa27fa1764c792650df83))
* **graph_os:** scope Go select receives, type switch aliases and interface method parameters ([b0a1290](https://github.com/kouroshez/coding-os/commit/b0a12903ee082670c244805093da3c9692c3b919))
* **graph_os:** scope nested TS functions, source JSX at its component, report syntax errors ([0c0cfd1](https://github.com/kouroshez/coding-os/commit/0c0cfd10c6f0fa346410aefccd7f9d134bb7770e))
* **graph_os:** spare ambiguous shell functions, Astro JSX apostrophes, prose annotations ([4b473ee](https://github.com/kouroshez/coding-os/commit/4b473eea1c6867c0b680941f94d566d32f537b36))
* **graph_os:** stamp each stub with the extractor that minted it ([c1fae11](https://github.com/kouroshez/coding-os/commit/c1fae11b774a85ff6500e1ee25c72b30faf85dd4))
* **graph_os:** stop folding Python call chains into module symbols ([5a7144d](https://github.com/kouroshez/coding-os/commit/5a7144d9de573c5d96eca391261439eb28536576))
* **graph_os:** stop parallel reindex workers failing files on a write race ([9f60c95](https://github.com/kouroshez/coding-os/commit/9f60c959db4280dd4fcb6ec74006cdb46dd94bc6))
* **graph_os:** stop Python module-level double counting and scope annotation names ([dd8e602](https://github.com/kouroshez/coding-os/commit/dd8e6023527d18062a629e948a7c22f3074cc445))
* **graph_os:** surface a file's importers from references and impact ([2f34ae2](https://github.com/kouroshez/coding-os/commit/2f34ae273298995a0da4a045068f51a1466d5b4e))
* **graph_os:** take the database write lock before a node upsert's first read ([c0e5c9f](https://github.com/kouroshez/coding-os/commit/c0e5c9faac67bc78de9bdd4d912885ad628fa7b1))
* **graph_os:** treat Go, TS and Jest test files as tests in every tool ([fd32086](https://github.com/kouroshez/coding-os/commit/fd32086791ce27a34ae60fe033545c8e1b1054d8))
* **graph_os:** type the new shell walk helpers for mypy ([726694f](https://github.com/kouroshez/coding-os/commit/726694f6838f58af0421ce389158a964ad86994f))
* **graph_os:** walk a project's .agents tooling and skip only agent memory ([0ea7c79](https://github.com/kouroshez/coding-os/commit/0ea7c796e8c6695d9bb51e88d203b769ad48e730))
* **graph_os:** walk only included files and keep build-named folders git tracks ([f736327](https://github.com/kouroshez/coding-os/commit/f7363275c2e5daf2c08da93bc29cd0e4d0a9563d))
* **graph_os:** walk Python defaults, decorator arguments and class bodies for calls ([a33e361](https://github.com/kouroshez/coding-os/commit/a33e3616d856c226ee2cf2ee4ede70ff9a030221))
* **graph:** checkpoint the WAL every 100 files of a parallel reindex so readers cannot starve it ([4049394](https://github.com/kouroshez/coding-os/commit/40493947e6ee9be82720823554f2196cf8a6c151))
* **hooks:** find the reindex body and core through the real hook path in consumer projects ([faf79f5](https://github.com/kouroshez/coding-os/commit/faf79f5889a20b9d1c7f18bdc8805b8d9f38747e))
* **hooks:** reconcile shell rm/mv through dispatch for every routed suffix ([44770ab](https://github.com/kouroshez/coding-os/commit/44770ab4827424bc9ecc0cf7936f8fee6047cbec))
* **hooks:** reindex each layer from its own module and index the last edit of a burst ([3a928d4](https://github.com/kouroshez/coding-os/commit/3a928d4d51803d44826c45d7948a86d0d3d7dd31))
* **hooks:** reindex every routed suffix on edit, on the interpreter cos uses ([c45bef6](https://github.com/kouroshez/coding-os/commit/c45bef6c00d5f502315e2d25d451f3987afaeb92))
* **hooks:** resolve the reindex root like cos-env and refuse a worker without the parsers ([6078a1b](https://github.com/kouroshez/coding-os/commit/6078a1b6058625b7680a22674741bd2d754eb8a4))
* **web:** serve the hub SPA per request so a missing or rebuilt dist never 404s deep links ([a0c4407](https://github.com/kouroshez/coding-os/commit/a0c4407734bef7e4f19fdf261603cfaf65c6dd3a))


### Performance

* **graph_os:** write each bulk upsert in one transaction instead of one per row ([c269254](https://github.com/kouroshez/coding-os/commit/c269254c442fc2796b2531ee79ad8c3df5e07f97))


### Changed

* **graph_os:** move Python name resolution out of the AST visitor ([2d6627e](https://github.com/kouroshez/coding-os/commit/2d6627e5eb78952f8c40b6e260d64c023ac0a899))


### Documentation

* **graph_os:** answer the audit's seven questions with the benchmark after every fix ([3e7a5c2](https://github.com/kouroshez/coding-os/commit/3e7a5c2e104e2e09921c3f064a28d4cfcafcb28b))
* **graph_os:** correct the fragment-clone cost with a measured 1.0 s scan ([8c7d82a](https://github.com/kouroshez/coding-os/commit/8c7d82aa39cb67ac0e22698a9cbd3412aa7e0348))
* **graph_os:** describe the benchmark corpus without naming it ([22472d1](https://github.com/kouroshez/coding-os/commit/22472d1a5ff702d284c55afa8f2809c25b99d32a))
* **graph_os:** name the inline router argument and the reindex worker race as open limits ([c62d3d3](https://github.com/kouroshez/coding-os/commit/c62d3d37fd695179b3d365958754d0be869fb007))
* **graph_os:** open the polyglot audit register for Go, TS, JS, Python and Shell ([f9c306e](https://github.com/kouroshez/coding-os/commit/f9c306e0eb9f04a09348d65a25fd76947e5b3b57))
* **graph_os:** record fragment-level clone detection as an owner decision ([75f679c](https://github.com/kouroshez/coding-os/commit/75f679c229f82117b0b90a83a41ee54c07f6ec21))
* **graph_os:** record the full polyglot audit checklist and baseline answers ([6a55310](https://github.com/kouroshez/coding-os/commit/6a55310867bc3b5b7a137b72268274f9f1da2f16))
* **graph_os:** record the review's twelve findings and the WAL write-path fix ([9f4d17e](https://github.com/kouroshez/coding-os/commit/9f4d17ebaedc9c74df5f24b2fcef760004bdd353))
* **graph_os:** register the 52 defects the seven-auditor final round confirmed ([c9db09e](https://github.com/kouroshez/coding-os/commit/c9db09ecaeeb6e8e761fdd40af576d2728e05ab8))
* **graph_os:** replace dashes in the audit answers and the new link-pass docstrings ([f59481c](https://github.com/kouroshez/coding-os/commit/f59481c034ac8d88249df38e75842a53ea9fdb63))
* **skills:** route clones, undefined names and library fan-in through graph-explorer ([a50a55d](https://github.com/kouroshez/coding-os/commit/a50a55d0f61c305fedab716e32eb211987411fd2))
* **tasks:** close TASK-1051 ([4971468](https://github.com/kouroshez/coding-os/commit/4971468d5d895115534077a7b185cac7a1f0bd5c))
* **tasks:** close TASK-1052 ([76d0f3e](https://github.com/kouroshez/coding-os/commit/76d0f3e6e43af95324cc35bfb997dc13038a9b0c))
* **tasks:** close TASK-1054 ([0ae4f8e](https://github.com/kouroshez/coding-os/commit/0ae4f8e7bac9dc734b1ca99ad078734e1bf5e370))

## [0.3.24](https://github.com/kouroshez/coding-os/compare/v0.3.23...v0.3.24) (2026-09-21)


### Added

* **bench:** grade reference accuracy with a jedi oracle beside the savings figure ([a3f5460](https://github.com/kouroshez/coding-os/commit/a3f54608bf20cb149904fd1f1315fa431975c557))
* **cognition:** reject a dispatched review that cited nothing in its scope ([483d382](https://github.com/kouroshez/coding-os/commit/483d3829da77a7f2a0b5fbd3211be585e0e5b0a3))
* **graph:** cos_graph_overview — the architecture map its 296-line spec described ([9ae422c](https://github.com/kouroshez/coding-os/commit/9ae422c3eeac76ab7ebef2ad54011282d8dde9a1))
* **graph:** cos_graph_stale_files — indexed files with a newer commit ([045641e](https://github.com/kouroshez/coding-os/commit/045641e92fd7cea6efe5602c9ebd774b46644217))
* **scheduled:** reclaim dead database pages on the nightly run ([e66f35e](https://github.com/kouroshez/coding-os/commit/e66f35e76e92a28326e6b9f94981d5d9788f0b81))


### Fixed

* **bench:** stop indexing 938 gitignored copies of this repos own source ([dc2d329](https://github.com/kouroshez/coding-os/commit/dc2d329900fb496dfc9a20cd8d085e318e457c7e))
* **cli:** mirror cos_graph_stale_files as a cos graph-* command ([93bd690](https://github.com/kouroshez/coding-os/commit/93bd690dc3590682f7fe9fee53412b1e2bf0b52f))
* **hub:** point the git-state route at the module that owns the pr helpers ([61a913b](https://github.com/kouroshez/coding-os/commit/61a913bd00a5ee79db39b1c4ba8bee8d5f5f147b))
* **types:** bring the mypy ratchet back under baseline after the splits ([e2db688](https://github.com/kouroshez/coding-os/commit/e2db688a95e5fd85faf630ddd464d7ef77474b08))


### Changed

* **cli:** give the pr helpers one patch point, not one per module ([b5187ad](https://github.com/kouroshez/coding-os/commit/b5187ad87757276fc6d0362263af700b3f719331))
* **cli:** split pr_commands.py along the pr lifecycle ([c0bb0d9](https://github.com/kouroshez/coding-os/commit/c0bb0d9230a15adb8a4326d72666c52c75b54968))
* **thinking_os:** split embeddings.py into registry, encoder and store ([cdba49e](https://github.com/kouroshez/coding-os/commit/cdba49e8c94ca8d89d6c890a918094bc73f69901))


### Documentation

* **skills:** add the September sample to the humanizer community-post section ([b66c742](https://github.com/kouroshez/coding-os/commit/b66c742582e6f91613629dbc15cbe9b1fe39f1fb))

## [0.3.23](https://github.com/kouroshez/coding-os/compare/v0.3.22...v0.3.23) (2026-09-19)


### Added

* **doctor:** report how much of an over-budget DB a VACUUM would return ([8b49b61](https://github.com/kouroshez/coding-os/commit/8b49b61bafd011c7d3c2017e80a928eb5f4948d8))
* **skills:** motion-review — settled-state frame selection for screen recordings ([fc0c623](https://github.com/kouroshez/coding-os/commit/fc0c62347ad7a177fc875de86fcdd8949ee57b0b))


### Fixed

* **ci:** pin the SPA lint budget to its measured count and record it ([9d942f5](https://github.com/kouroshez/coding-os/commit/9d942f5ce2bec7cebedadf9d3ed37524d5518806))
* **ci:** run the Codex chat-provider suite and stop claiming a nightly that never runs ([dde6e06](https://github.com/kouroshez/coding-os/commit/dde6e06afe016ec140916761d0fbc40193d57b5c))
* **diagnostics:** stop tests polluting the live log, and grade the right signal ([a6ef364](https://github.com/kouroshez/coding-os/commit/a6ef364865bb9ef6b06cf733447f8f79349d6e00))
* drop the task id from a code comment (Rule 12) ([445f16c](https://github.com/kouroshez/coding-os/commit/445f16c22dcdde793aa45b27f6fb82349df683ac))
* **gates:** widen the file-size ratchet past Python and correct ci-gates.md ([7c0a5d8](https://github.com/kouroshez/coding-os/commit/7c0a5d838950d82008117cf02b29c08529fe5248))
* **scripts:** docs-staleness-check reads live sources and enforces sanity floors ([a94301e](https://github.com/kouroshez/coding-os/commit/a94301e60b0716b141476bb3ddedb01aaddb4791))
* **tests:** let the four derivation tests drop the state dir conftest now sets ([9c4aa3f](https://github.com/kouroshez/coding-os/commit/9c4aa3fbab72c3d5eb184de3a2bedd7abcee873d))


### Changed

* **skills:** split motion-review engine at the ffmpeg seam ([356aece](https://github.com/kouroshez/coding-os/commit/356aece9e46293309df23ca5345e8ea604c1ebd9))


### Documentation

* **meta:** questions.md is appended by hand, not by cos task-block ([33d1e97](https://github.com/kouroshez/coding-os/commit/33d1e970f65a5ace12594b0f817365135d19dfd2))
* **tasks:** TASK-1040 work log + testing status ([15f1bd0](https://github.com/kouroshez/coding-os/commit/15f1bd04f43b11945c98e37d0f555e593ae71726))


### Build

* **deps:** bump node from `d649c27` to `83f487e` ([#79](https://github.com/kouroshez/coding-os/issues/79)) ([cc93ca3](https://github.com/kouroshez/coding-os/commit/cc93ca3ea7a5cfa3fd6fa2fce5911fcb1a13983c))

## [0.3.22](https://github.com/kouroshez/coding-os/compare/v0.3.21...v0.3.22) (2026-09-14)


### Added

* **db:** migration v54 normalizes mixed TEXT timestamp columns to ISO-Z ([42c865f](https://github.com/kouroshez/coding-os/commit/42c865f928779f079e482519d2edcd4f015415bc))
* **hooks:** block turn-end on prose drafted without a humanizer audit pass ([b1a6c5a](https://github.com/kouroshez/coding-os/commit/b1a6c5ae8ce324bd06673a9f0f224ad3e1621dba))
* **skills:** add Persian/Arabic text normalization to the i18n skill ([d98ddec](https://github.com/kouroshez/coding-os/commit/d98ddec7548380502458f7f62398dd5b4b4d1cc5))
* **skills:** vendor the humanizer skill and gate published prose on it ([35aa49c](https://github.com/kouroshez/coding-os/commit/35aa49c47566502371b11a90d82f0bd22bae34eb))


### Fixed

* **cli:** keep .coding-os.yaml comments when toggling a skill ([ba8a59b](https://github.com/kouroshez/coding-os/commit/ba8a59b2eaa72a5bbdcc0b9bae4df1e5dd2a85e5))
* **cli:** ship skill references/ and assets/ to consumer projects ([fa659f5](https://github.com/kouroshez/coding-os/commit/fa659f53e5d7444ebe929de1767a1afdaa0c4cea))
* **cognition:** carry the review verdict back to the parent, not just its price ([6886213](https://github.com/kouroshez/coding-os/commit/6886213ce2c205d5706dd9d6cb6c9b22ce2a8a16))
* **cognition:** hand the dispatched child this session's task, or none ([732eb27](https://github.com/kouroshez/coding-os/commit/732eb27b413048219569a5a3179120f6739d0c70))
* **cognition:** keep the evidence row when role output misses its schema ([34f5581](https://github.com/kouroshez/coding-os/commit/34f5581adf2510ebe54910420efaf3cab2a4564b))
* **core:** stop five writers emitting naive timestamps into migrated columns ([d06da10](https://github.com/kouroshez/coding-os/commit/d06da10a3b3eb24cec93be6c59f14ca8315d9f3e))
* **doctor:** let both file-size gates read one recorded-exception ledger ([b20e37f](https://github.com/kouroshez/coding-os/commit/b20e37f6322ac1db64963796847286a5aa1a4d4a))
* **doctor:** measure free space before recommending a WAL truncate ([0943bcd](https://github.com/kouroshez/coding-os/commit/0943bcd27941a79064612a1cb75addf4db36b668))
* **hooks:** mint a panel session id instead of mirroring the agent-level one ([caf1368](https://github.com/kouroshez/coding-os/commit/caf136854bd32096c52e4bbe3f19332707cb9270))
* **hooks:** route .humanizer-audit to the panel dir so the Stop gate can be cleared ([0ea6946](https://github.com/kouroshez/coding-os/commit/0ea6946149c438847cda6465e55ea51e15e63dd0))
* **hooks:** stop recording a verify PASS the runtime never reported ([236a951](https://github.com/kouroshez/coding-os/commit/236a95189dafa1bd5a0c410f12175675538426a4))
* **hub:** make Doctor Overview report the graph, not a probe sample ([1c65dca](https://github.com/kouroshez/coding-os/commit/1c65dca221376ddfcb1e96abaaf8d507f043bcae))
* **skills:** restore humanizer watch-list vocabulary dropped when compressing patterns ([bd3d069](https://github.com/kouroshez/coding-os/commit/bd3d0697f41a70824c7acaf4b201a2ddb2a6c069))
* **ui:** escape six JSX entities to give the eslint ratchet headroom ([59946e2](https://github.com/kouroshez/coding-os/commit/59946e2c46cc05c4a3a0a6a0f2a02fc1b6aa6881))


### Documentation

* **bench:** state that the token benchmark measures no retrieval accuracy ([8cc3c1c](https://github.com/kouroshez/coding-os/commit/8cc3c1c5e81bd80e7268d5a33927c91052e3e4b1))
* **engineering:** record why only half the naive-TEXT columns were migrated ([7ea7e73](https://github.com/kouroshez/coding-os/commit/7ea7e7352e6f0c80479228c7d30f279b778f5c1a))

## [0.3.21](https://github.com/kouroshez/coding-os/compare/v0.3.20...v0.3.21) (2026-08-23)


### Added

* **board:** block creating a card with no declared pull-state ([d3422c7](https://github.com/kouroshez/coding-os/commit/d3422c743d63001201e71707620a862ba792f858))
* **cli:** let task-create set Repro Steps ([217b334](https://github.com/kouroshez/coding-os/commit/217b334e0854a249b2011a8e9afd4ea17fee13ce))
* **cli:** report supervision health in cos doctor ([cdf1d62](https://github.com/kouroshez/coding-os/commit/cdf1d62d58b471011ddb62e082171cffb653d168))
* **codex:** price dispatches from the published OpenAI rate table ([a9f2ad5](https://github.com/kouroshez/coding-os/commit/a9f2ad52ada1f1a57d0de8730e4de3a1d5382dcd))
* **eval:** preflight the ablation cost probe instead of guessing its price ([a3b3bbe](https://github.com/kouroshez/coding-os/commit/a3b3bbeedbc45951051c9715fa5d5a6d5af7fd39))
* **graph:** report the whole-graph node total in export meta ([3f7f853](https://github.com/kouroshez/coding-os/commit/3f7f8532e15d0dcb25bd6b4f087505528d06261d))
* **hooks:** gate the 3.11-only datetime.UTC import at write time and in CI ([3933fb6](https://github.com/kouroshez/coding-os/commit/3933fb638e39e10fe0e08d9e14cb4ba77e658501))
* **hooks:** resolve the supervision route per prompt and always show a banner ([68c188a](https://github.com/kouroshez/coding-os/commit/68c188a29b694b4dd245ec492d5ec10544808848))
* **hooks:** warn at write time on timestamp forms that store the wrong instant ([a5e643b](https://github.com/kouroshez/coding-os/commit/a5e643bcb451ac61e4519fbfc02b8ff41d68e732))
* **supervision:** auto-dispatch roles pinned to another provider ([ed46245](https://github.com/kouroshez/coding-os/commit/ed462458d22370caecddfab59f6ef1a7842a729e))
* **supervision:** report each provider's plan quota from its own on-disk state ([876494c](https://github.com/kouroshez/coding-os/commit/876494cee1b625214f5deb6cf81fba44a2af3e15))


### Fixed

* **cli:** carry stack-rule corrections into installed projects on update ([3bd702f](https://github.com/kouroshez/coding-os/commit/3bd702fb84d3709d481ca049f21fd5b5a8218da1))
* **cli:** decide every adapter against one stack-rule baseline ([16fb232](https://github.com/kouroshez/coding-os/commit/16fb232e37ccd77bb0da610a829eb8092b1483b1))
* **cli:** stop reporting an up-to-date stack rule as a user edit ([3d9ec54](https://github.com/kouroshez/coding-os/commit/3d9ec54ef114f505b59a98e6758e6e0a8ec8d9e8))
* **cognition:** make formula dispatch survive the MCP event loop ([de6fe88](https://github.com/kouroshez/coding-os/commit/de6fe88a12c5645c7ab6b16512587917ae76c040))
* **core:** collapse six now_iso variants onto one UTC form and drop naive stamps ([07eee22](https://github.com/kouroshez/coding-os/commit/07eee22488cd0f6d0293b1e5452c49cf57dcdd25))
* **core:** replace the 3.11-only datetime.UTC import with timezone.utc ([42f3740](https://github.com/kouroshez/coding-os/commit/42f374069ebf76148c25e3e164a1484f61bde486))
* **db:** cap WAL growth with journal_size_limit and a SessionStart WAL guard ([1e52086](https://github.com/kouroshez/coding-os/commit/1e520862115ae800ab1852ebe9dbc88018233993))
* **dispatch:** derive the turn budget from the role instead of capping it at one ([843b6e8](https://github.com/kouroshez/coding-os/commit/843b6e8a59b2aa21ecdab275d69eb7a931ae16a3))
* **eval:** stop the preflight greening on config vars and VM total ([094d34a](https://github.com/kouroshez/coding-os/commit/094d34ace46137e2ae19f1049312c0e99a23829a))
* **graph_os:** resolve telemetry state dir by walk, never mint one at cwd ([fbd499e](https://github.com/kouroshez/coding-os/commit/fbd499e70c1fc2bd28d97943a3baf192be89730d))
* **hooks:** mark the sourced pulse module executable ([3f6fb85](https://github.com/kouroshez/coding-os/commit/3f6fb85f638e324a806dbd9d6bf9c2eef32628ce))
* **hub:** clamp a long log message so one stats line cannot fill the table ([26a81c0](https://github.com/kouroshez/coding-os/commit/26a81c07e349686e0e287b064164ebf9531fe2a7))
* **hub:** collapse empty board columns to a rail ([4c924c7](https://github.com/kouroshez/coding-os/commit/4c924c725991e39170fc0434c0a87e306fb8e7b6))
* **hub:** count unpriced dispatches so codex runs appear in the rollup ([36a5783](https://github.com/kouroshez/coding-os/commit/36a57832d4b6761495bd7192353362dffc442a12))
* **hub:** label dispatch cost notional under a subscription login ([3163468](https://github.com/kouroshez/coding-os/commit/31634688f94c5ce581452db120df0765b8fb73bc))
* **hub:** move the raw transcript byte size out of the chat row ([a7c7cae](https://github.com/kouroshez/coding-os/commit/a7c7cae5197a7af02931f686ad32e14757d672d5))
* **hub:** open the graph with its filter card closed ([fbf537d](https://github.com/kouroshez/coding-os/commit/fbf537d1701108d18eb2b6dd41ec3f9129ac6d81))
* **hub:** pin the node-count locale and stop config table headers wrapping ([9802f76](https://github.com/kouroshez/coding-os/commit/9802f76311f7d3d9f41ff8e20ea2a0dcd56fa475))
* **hub:** show an unpriced adapter as unknown rather than as zero spend ([7767d24](https://github.com/kouroshez/coding-os/commit/7767d245146d88890cf1f644f27109e282a39662))
* **hub:** stop hub.log growing without bound ([1bc01fc](https://github.com/kouroshez/coding-os/commit/1bc01fcb96926a0bb0209b26f03058681c93a2ec))
* **hub:** stop the search summary counting an unanswered layer as zero ([00dc849](https://github.com/kouroshez/coding-os/commit/00dc849942f1ca26e45288249b810764e0832b3a))
* **hub:** widen the Config tables to the Hub page width ([1cbe8e8](https://github.com/kouroshez/coding-os/commit/1cbe8e87eb109918c4ccd282c02cfbf7479205ed))
* **supervision:** record failed dispatches and their error text ([ac73de2](https://github.com/kouroshez/coding-os/commit/ac73de2c9ce290194060dd9084cdd9143600b275))
* **supervision:** record failed dispatches inside a parallel fan-out ([6d85151](https://github.com/kouroshez/coding-os/commit/6d85151eda343b22d960234fb9e7607bd5d11677))
* **supervision:** resolve tier aliases before validation so dispatch can run ([3e6b029](https://github.com/kouroshez/coding-os/commit/3e6b029383086eee5a80414f6162e2d85d82f998))
* **tests:** add the clock exports to the logging_os public-surface lock ([a459ea4](https://github.com/kouroshez/coding-os/commit/a459ea4e40c553d66866f56586d594c35c2c85b5))
* **tests:** exempt the canonical format definition from the now_iso gate ([21586de](https://github.com/kouroshez/coding-os/commit/21586deab06448247b5d1931a975982194d2aff6))
* **tests:** unstick two assertions left stale by an unverified supervision commit ([78e5d5a](https://github.com/kouroshez/coding-os/commit/78e5d5ab5d375185bb40a86ee531bfc4cc9466f2))
* **ui:** drop two dead eslint-disable directives blocking the release ([9b99faf](https://github.com/kouroshez/coding-os/commit/9b99faf4283765cdb96d3b65d46dc390ebe60c64))


### Changed

* **cli:** move the hub.log cap into _hub_paths ([d7f7f5c](https://github.com/kouroshez/coding-os/commit/d7f7f5ccfa8ebd19eb7f022a5cab6b51a6fb396a))
* **core:** trim clock.py to the three producers the contract names ([71bcd78](https://github.com/kouroshez/coding-os/commit/71bcd78129b51f770af0999abb32d4f587c2fb8c))


### Documentation

* **governance:** add logging_os and scheduled rows to the verification matrix ([6e5c9d6](https://github.com/kouroshez/coding-os/commit/6e5c9d66beaeb9b90e9dbf54021a5fdb0f01be1f))
* **governance:** add Rule 28 — one timestamp contract, UTC at rest ([aea0664](https://github.com/kouroshez/coding-os/commit/aea0664cb162fabf13816b042795a1cae9108933))
* **readme:** add a hero banner and the four remaining Hub tabs ([6a14b80](https://github.com/kouroshez/coding-os/commit/6a14b8016335bffa0ec5c3b6ee836542fd5b5784))
* **readme:** drop the three-layer hero diagram ([0bbf0f7](https://github.com/kouroshez/coding-os/commit/0bbf0f74b4c3062cfb5b71a2ea1c8849ca6ddf3e))
* **readme:** lead with a brand card showing the knowledge graph ([627c251](https://github.com/kouroshez/coding-os/commit/627c25136a425c4dc67617f69aec3e0ad5e1389a))
* **readme:** lead with the Hub and reshoot every screenshot as webp ([b856317](https://github.com/kouroshez/coding-os/commit/b8563174f960777381b672e68ff7b42d577e9f62))
* **readme:** name the three capped columns instead of claiming all seven ([1e2bf98](https://github.com/kouroshez/coding-os/commit/1e2bf98289c12997bb52a63114414b64563f67db))
* **readme:** rebuild the brand card inside GitHub's 40pt safe zone ([0fb121f](https://github.com/kouroshez/coding-os/commit/0fb121f4a40e1db69ed76662938d5ddab1c47505))
* **tasks:** record TASK-1006 read-first, acceptance, and the four landed fixes ([1d12f21](https://github.com/kouroshez/coding-os/commit/1d12f216731ea4440a1b45824d65f8712b22e77a))

## [0.3.20](https://github.com/kouroshez/coding-os/compare/v0.3.19...v0.3.20) (2026-08-15)


### Added

* **adapters:** give Hub chat a real port instead of a duck-typed SDK module ([6dc3fc1](https://github.com/kouroshez/coding-os/commit/6dc3fc18434b4f763c1952ab72c645e981598d4a))
* **bench:** measure the always-on context cost per project profile ([c6c6015](https://github.com/kouroshez/coding-os/commit/c6c6015735f11cc051b0a97ee96b0b55c8c4f8f1))
* **bench:** rank always-on rules by measured blocks per token ([f7394e1](https://github.com/kouroshez/coding-os/commit/f7394e19729c72cae28944e8fbc442577d06e237))
* **doctor:** report whether the hook layer has a JSON/stdin parser at all ([91e13cf](https://github.com/kouroshez/coding-os/commit/91e13cf62185c71a2975e63ae3dd524dcd272363))
* **eval:** pre-register the ablation and mine its candidate task set ([fb3370c](https://github.com/kouroshez/coding-os/commit/fb3370c30c35248c28924519ae8d5f7c5bce540c))
* **stacks:** mark which stacks CI actually builds, derived from the matrix ([fb96358](https://github.com/kouroshez/coding-os/commit/fb9635817517ae0c465f524d57f6dad5e28b8ec3))


### Fixed

* **adapters:** tool_guard raises instead of silently dropping the write policy ([da5041b](https://github.com/kouroshez/coding-os/commit/da5041b68ac873d8ee03637219fac7617c29708d))
* **bench:** never score an envelope the harness could not read ([91d5b2d](https://github.com/kouroshez/coding-os/commit/91d5b2dc5b859a6c5128f99d9e498079d4a3dc94))
* **bench:** score against a realistic baseline and never score a truncated envelope ([5dbaf84](https://github.com/kouroshez/coding-os/commit/5dbaf8487f9fdb008b9a64c1f703f7e474caf6ce))
* **core:** resolve the agent runtime through the adapter registry, not by SDK name ([ccf55f8](https://github.com/kouroshez/coding-os/commit/ccf55f8ff101858d229c1311a880b83a200f8037))
* **db:** hold the migration write lock for the whole apply loop ([43dfb2a](https://github.com/kouroshez/coding-os/commit/43dfb2ade4356f20ba436c846ba68ebc277ebfce))
* **db:** type the migration proxy at its call site ([07e6940](https://github.com/kouroshez/coding-os/commit/07e6940d4da5ae5017dae2a496f1f7b08fb54dc1))
* **docs:** replace the hand-computed meta-repo budget with a profiler run ([c255ebc](https://github.com/kouroshez/coding-os/commit/c255ebc96779db12901890d0cc8eba711b04e1ae))
* **doctor:** report stack rules that have drifted from their template ([4c22078](https://github.com/kouroshez/coding-os/commit/4c220788a7de8d45691dad7e32876663b5b11fe7))
* **graph:** revive two enforcement globs that matched no file ([d47e838](https://github.com/kouroshez/coding-os/commit/d47e838ccaca5dc64749034117469b00641cd108))
* **graph:** stop reporting zero references for structural node kinds ([0f64cf9](https://github.com/kouroshez/coding-os/commit/0f64cf9f9afc7ad40d82097d4b431d6916685532))
* **hooks:** degrade stdin read perl -&gt; python3 -&gt; cat so gates never fail open ([0731594](https://github.com/kouroshez/coding-os/commit/07315947236d5e959b3a5103e1cdee5ccb96b3cc))
* **hooks:** read the governance keyword from the task, not the marker string ([42c4fc0](https://github.com/kouroshez/coding-os/commit/42c4fc0b082e39418deffd0e821b2a1bce20f808))
* **hooks:** scope the layered-backend rules to stacks that opted into them ([c5c8c49](https://github.com/kouroshez/coding-os/commit/c5c8c490c957365729ac79d26d4586a3e88ea2f3))
* **hooks:** stop every blocking gate from flipping its verdict when jq is absent ([7c55a56](https://github.com/kouroshez/coding-os/commit/7c55a561f5c574176478250cf7be5eda8414e129))
* **hub:** refuse an off-loopback bind with no token, stop mounting all of $HOME ([001be95](https://github.com/kouroshez/coding-os/commit/001be9559499eef8d85dfa8e46766f0fbef2dafe))
* **memory:** reading a pattern no longer raises its confidence ([4a6f057](https://github.com/kouroshez/coding-os/commit/4a6f057a4e4759e6820079230535e92d7044844c))
* **packaging:** make a wheel install actually serve the Hub ([c6d3a16](https://github.com/kouroshez/coding-os/commit/c6d3a169c77e26e476aef36421bee66832d9de93))
* **ssot:** reconcile five facts the repo stated in two places ([f56c0db](https://github.com/kouroshez/coding-os/commit/f56c0dbf9177135905e0805f6e0530846345caef))
* **test:** size the hook subprocess timeout as a hang detector, not a budget ([1f9d4bb](https://github.com/kouroshez/coding-os/commit/1f9d4bb40c47250ca46e08e521b0f2f4467e9748))


### Changed

* **comments:** strip TASK-NNN provenance and gate it shut ([67dd8dd](https://github.com/kouroshez/coding-os/commit/67dd8ddb572453d0cdf32fb8a2c4053d87fc2a6e))


### Documentation

* **agents:** add the file-size gate to the matrix row for edited Python ([f6fd39b](https://github.com/kouroshez/coding-os/commit/f6fd39bd9823804ac5b19746b0b73425c7a0fa1a))
* **bench:** replace the strawman savings claims with measured, baselined numbers ([0d319d0](https://github.com/kouroshez/coding-os/commit/0d319d0cc259c5e5a7fd1b241cffc6d1f4c21ca5))
* **eval:** move the ablation onto SWE-bench Verified and name the run environment ([f8393e5](https://github.com/kouroshez/coding-os/commit/f8393e58169eec50c38cb3dfa6a768ba25c5e5fc))
* **graph:** a zero from references is a coverage signal, not just truncation ([9877aa4](https://github.com/kouroshez/coding-os/commit/9877aa447c118df17ea08eddcb0dc3912c8963c3))
* **readme:** publish what one project actually receives, per stack and per profile ([56c6d7a](https://github.com/kouroshez/coding-os/commit/56c6d7ad3fdc4db3ec160023144d108abcfbca22))
* **readme:** quote the exact preset figure rather than a rounded group ([45f15bc](https://github.com/kouroshez/coding-os/commit/45f15bca53241a1a64e986610711e772d65f91de))


### Build

* add `make lint` so a local check cannot be narrower than CI ([c23c277](https://github.com/kouroshez/coding-os/commit/c23c2777169d3134d733812dd20bb8827ebd45df))

## [0.3.19](https://github.com/kouroshez/coding-os/compare/v0.3.18...v0.3.19) (2026-08-14)


### Fixed

* **hub-ui:** picking a project no longer bounces chat and memory to Hub home ([a3eaa3c](https://github.com/kouroshez/coding-os/commit/a3eaa3c66720c44e7f549218497a8ae5546babd0))
* **hub:** say codex live chat is unbuilt instead of explaining in-process streaming ([f86e047](https://github.com/kouroshez/coding-os/commit/f86e0471b868c157968a344cf47c865bca28aacc))


### Documentation

* **readme:** show the Web Hub with five annotated screenshots ([bd3aa8e](https://github.com/kouroshez/coding-os/commit/bd3aa8e365faa8ba3dc4986bef4e4d9dca0e1475))

## [0.3.18](https://github.com/kouroshez/coding-os/compare/v0.3.17...v0.3.18) (2026-08-14)


### Fixed

* **templates:** pin log4j2 2.25.5 in the spring-boot scaffold for CVE-2026-49844 ([c6be65d](https://github.com/kouroshez/coding-os/commit/c6be65d7750e6005972cb96ec5d5672aa958001b))


### Documentation

* **governance:** turn the PyPI approval gate off and record why the reversal is the lesson ([fa3a087](https://github.com/kouroshez/coding-os/commit/fa3a087d23516f3919509239b70a0cad7c4edea1))


### Build

* **security:** hash-pin the build frontend and verify the uv installer before running it ([e676d5b](https://github.com/kouroshez/coding-os/commit/e676d5b678ebdbea5a3ba9862ec66d9c1e314bec))

## [0.3.17](https://github.com/kouroshez/coding-os/compare/v0.3.16...v0.3.17) (2026-08-13)


### Documentation

* **agents:** add the Verification-Matrix row for src/core/rules and src/core/skills ([1bd26e7](https://github.com/kouroshez/coding-os/commit/1bd26e78666bb07d66352cf337e47a98d3fcb767))
* **governance:** gate irreversible publishes behind a human, and say why review cannot be bought here ([7a0d27d](https://github.com/kouroshez/coding-os/commit/7a0d27d36c780cd00da60b4b5b91e72ec78f7170))

## [0.3.16](https://github.com/kouroshez/coding-os/compare/v0.3.15...v0.3.16) (2026-08-13)


### Fixed

* **deps:** bump nanoid to 3.3.18 for GHSA-2v37-7h3g-55p8 ([6a4ad9d](https://github.com/kouroshez/coding-os/commit/6a4ad9d0a7bb9a841cb0dcb5d53eb08eca98c2fc))


### Documentation

* **ci:** correct the Signed-Releases prediction with the measured result ([f76a359](https://github.com/kouroshez/coding-os/commit/f76a3591085ef103a6873ca9b60127bb0e852cb3))

## [0.3.15](https://github.com/kouroshez/coding-os/compare/v0.3.14...v0.3.15) (2026-08-13)


### Fixed

* **board_os:** freeze the clock in the reconcile determinism test ([4615982](https://github.com/kouroshez/coding-os/commit/461598285ccdafaff26c069d4950e2013702bd8b))
* **ci:** drop the unused noqa that failed the ruff gate ([c8dec8e](https://github.com/kouroshez/coding-os/commit/c8dec8eff3449cb63e90b733469e18e720015f81))
* **ci:** make Dependabot able to satisfy the gates this repo already has ([05c93d3](https://github.com/kouroshez/coding-os/commit/05c93d3b67c6c5c012af17b24bbb6755587c350d))
* **ci:** set the mypy baseline from the CI count, not the local one ([bbb39fd](https://github.com/kouroshez/coding-os/commit/bbb39fd0031da1c327a910b8d443b215475ed021))
* **deps:** clear all 79 OSV advisories across scaffolds and locks ([c7cab87](https://github.com/kouroshez/coding-os/commit/c7cab878fe732565f6280a60a0e35750f49872c9))
* **graph_os:** use SHA-256 for the three derived content digests ([41946cf](https://github.com/kouroshez/coding-os/commit/41946cf92f378b537f5ed46e8d1b8b9d40e5b35b))
* **release:** bump uv.lock with pyproject.toml and gate the drift in CI ([912f902](https://github.com/kouroshez/coding-os/commit/912f9025d032e9c19606dd9b76f1401fa7cee3d7))
* **security:** close the weak-hash, ReDoS and URL-substring CodeQL alerts ([ba37021](https://github.com/kouroshez/coding-os/commit/ba37021f9e1063c6acba315d533c65f05a3f03bb))
* **security:** log exceptions under a correlation id instead of returning str(exc) ([7fbffcb](https://github.com/kouroshez/coding-os/commit/7fbffcb530eafe185b55db2821eb8e1e76d00d55))
* **security:** one path-segment validator, applied where request data joins a path ([cf343c3](https://github.com/kouroshez/coding-os/commit/cf343c3ec5743fd6b2b63805a8c0594d85507a01))
* **web:** drop the control-char regex class that broke the ESLint gate ([b670471](https://github.com/kouroshez/coding-os/commit/b67047117b66133302aaad7a4faf553df33ac79e))
* **web:** escape quotes and gate URL schemes in the task markdown renderer ([c596947](https://github.com/kouroshez/coding-os/commit/c596947b79903ae646e58b7ed1403ac854eba4bd))


### Changed

* clear the SIM105, SIM102 and E741 burndown ignores ([#30](https://github.com/kouroshez/coding-os/issues/30), [#31](https://github.com/kouroshez/coding-os/issues/31), [#32](https://github.com/kouroshez/coding-os/issues/32)) ([c2dc381](https://github.com/kouroshez/coding-os/commit/c2dc381ef0798c8776b3eb7180b7514fab8acfc2))


### Documentation

* **bench:** publish the Django 5.2 third-party token-cost row ([#37](https://github.com/kouroshez/coding-os/issues/37)) ([c51ecea](https://github.com/kouroshez/coding-os/commit/c51ecea59a9fc9e626e3f0fc51afd682e8e81fc3))
* **ci-gates:** record the CodeQL fix-vs-dismiss policy and the reachability test ([ad6b4d9](https://github.com/kouroshez/coding-os/commit/ad6b4d9ce42c2c6d6305168b2e543c7dc09b56cd))
* **ci-gates:** record the measured 5.9 to 7.4 outcome, not the prediction ([7dc5ce4](https://github.com/kouroshez/coding-os/commit/7dc5ce4592ad61287c88b0473e1c6ca91b9c048e))
* **ci-gates:** record the Scorecard weight model and its honest ceiling ([41288b0](https://github.com/kouroshez/coding-os/commit/41288b0cfa854045d53e5c7cda86803cb55bd16c))
* **insights:** record that fixing a CodeQL finding and clearing its alert are separate jobs ([9f23636](https://github.com/kouroshez/coding-os/commit/9f236363dcb330c855a3f03ebac45f457998a1c9))
* **insights:** record why a gate below a self-healing command is a no-op ([6fa4869](https://github.com/kouroshez/coding-os/commit/6fa4869942379a67a87c684f049618cb9811bf04))
* **release:** define the merge trigger and correct the pre-1.0 bump table ([fb006ca](https://github.com/kouroshez/coding-os/commit/fb006ca477c35ddb0aa7b7366fc5e28711e5462f))


### Build

* pin Docker base images by digest and the release build backend ([a63730e](https://github.com/kouroshez/coding-os/commit/a63730e9853a841353cfaf22a4011e57869cb5fa))

## [0.3.14](https://github.com/kouroshez/coding-os/compare/v0.3.13...v0.3.14) (2026-08-12)


### Fixed

* **scripts:** point the session-resolver probe at the helper's real module ([f6105a6](https://github.com/kouroshez/coding-os/commit/f6105a628cc50c21ab4ab8139ba2e11ef14bb617))
* **tests:** make the script smoke test catch sys.path bootstrap bugs ([4117200](https://github.com/kouroshez/coding-os/commit/4117200bbea1998bd8c06ea17a2127a1268b9312))


### Changed

* **scripts:** point the session-resolver probe's docs at the real module ([d9d7b0b](https://github.com/kouroshez/coding-os/commit/d9d7b0b256fe436e0b3e614818f009fc007f6d33))

## [0.3.13](https://github.com/kouroshez/coding-os/compare/v0.3.12...v0.3.13) (2026-08-12)


### Added

* **ci:** add zero-tolerance mypy error codes above the count ratchet ([dcb5b59](https://github.com/kouroshez/coding-os/commit/dcb5b594555180b5fe43ab547f407350e935724f))
* **cli:** offer quick vs custom setup and close init with an actionable panel ([bd008b7](https://github.com/kouroshez/coding-os/commit/bd008b7625891cf912250915ad9e7935abc50c39))
* **cli:** tell consumers which command actually upgrades coding-os ([16f38a5](https://github.com/kouroshez/coding-os/commit/16f38a5accceae7bb593bf0d33a55ed6c096fede))
* **hooks:** make the documented 300-line budget visible at write time ([03223e2](https://github.com/kouroshez/coding-os/commit/03223e2ed09a1ee42a861b0db03280596d357d8a))
* **hub:** list MCP servers by scope and accept custom http/sse servers ([e80a3c8](https://github.com/kouroshez/coding-os/commit/e80a3c8025fc8754f6d53780165db7ac3bd89026))
* **hub:** manage MCP servers per adapter, per scope, on both transports ([d1bbe50](https://github.com/kouroshez/coding-os/commit/d1bbe5091a003225230c7a371b2d6b77ae2ce74e))
* **hub:** probe adapter chat, dispatch and transcript capability at runtime ([2b5c611](https://github.com/kouroshez/coding-os/commit/2b5c611b2ae8fee873f2a2c4a36d57d14062a84c))
* **hub:** rebuild the Memory tab around the trust ladder ([65cb794](https://github.com/kouroshez/coding-os/commit/65cb7943ed9b8799ca08d680b96b30f80cd78b02))
* **hub:** show role titles and name what each inherited default resolves to ([452172a](https://github.com/kouroshez/coding-os/commit/452172a1b9fe891567cbb93d179c9a0aa8b99477))
* **rules:** add Critical Rule 27 — runtime cost is correctness ([6cb07ef](https://github.com/kouroshez/coding-os/commit/6cb07efa44d1477f3a4436b14e896bd3927ca07f))
* **scripts:** add a split-parity guard that proves a module move edited nothing ([1b1f508](https://github.com/kouroshez/coding-os/commit/1b1f50808b183d03192b85c39a86358de0ecf046))


### Fixed

* **ci:** annotate the split fixtures as generators so the mypy ratchet holds ([a594051](https://github.com/kouroshez/coding-os/commit/a59405124acfaced4ef5229f28f62a86b9d51b2d))
* **ci:** make dispatch readiness assertions environment-independent ([1bf6166](https://github.com/kouroshez/coding-os/commit/1bf61665d0e779d59d289aa4d1f2a722b010fbc3))
* **ci:** repoint the workflow, Makefile and scan-ignore paths at the split test modules ([072b009](https://github.com/kouroshez/coding-os/commit/072b0097a22893619f81c424da5e776eac477924))
* **ci:** resolve the remaining flat sibling imports for mypy ([004fd5b](https://github.com/kouroshez/coding-os/commit/004fd5b17d0ee5fae13c60e0b46aa4168d41c704))
* **ci:** restore the mypy BASELINE to the CI-measured value ([3283e41](https://github.com/kouroshez/coding-os/commit/3283e41813b411dd684d53c51b980b0a68e0cde1))
* **ci:** silence the flat-sibling import class for board_os and thinking_os tool modules ([d153222](https://github.com/kouroshez/coding-os/commit/d153222b82463b67ad1c98b2cdaa5451fe37e921))
* **ci:** spell out the flat-sibling mypy overrides so the dead glob stops hiding errors ([29a1eab](https://github.com/kouroshez/coding-os/commit/29a1eab1fbb4aba4ca33df399688300c6721e481))
* **cli:** register every command before the __main__ guard runs ([311aeb2](https://github.com/kouroshez/coding-os/commit/311aeb227a8db475f3ca80d84953af3947944049))
* **cli:** restore the dropped return in _normalized_hook_map ([d76583f](https://github.com/kouroshez/coding-os/commit/d76583fb3f2b701927cf2533f75af63cd57acd12))
* **docs:** repair three Verification-Matrix rows that resolved to no tests ([80a6293](https://github.com/kouroshez/coding-os/commit/80a6293166452253c83ecfd785dd9192ae0206fa))
* **gates:** measure the mypy count over kernel source, not test preambles ([b2b80aa](https://github.com/kouroshez/coding-os/commit/b2b80aa538bdee1f0139fda7fd0df37e4b4757fc))
* **graph_os:** drop the duplicated _php_short_name left by the contracts split ([1503226](https://github.com/kouroshez/coding-os/commit/1503226e9cc585161c02c12459bbe083c29b0338))
* **graph_os:** roll back the write transaction when a backend statement raises ([028196b](https://github.com/kouroshez/coding-os/commit/028196bf3d4cbbb8ee0aba30d8eb037407d094cb))
* **hub:** name the graph doctor tab and label its informational findings ([e5d41a3](https://github.com/kouroshez/coding-os/commit/e5d41a3e70e96e03d998b3ba54d38d7e9066dd28))
* **hub:** start the daemon without project- or session-scoped COS_* env ([cadaaa2](https://github.com/kouroshez/coding-os/commit/cadaaa2e78de417c2ad8e8b00ac799f8df0a9ff2))
* **memory:** render distilled lessons in the agent-memory mirror, not block counters ([ba79946](https://github.com/kouroshez/coding-os/commit/ba79946c2d7dc507765f9194e16a222b27d9b402))
* **memory:** sweep orphaned outbox rows so the embedding drain stops starving ([5c809ae](https://github.com/kouroshez/coding-os/commit/5c809ae414fab67fa3be0f36a5d70de17c7f0e0e))
* **mypy:** bind the strict overrides to the module names mypy derives ([0489c6d](https://github.com/kouroshez/coding-os/commit/0489c6d716ccee764209c46df31625f4671a0cbb))
* **presence:** restore the chat presence probe globals a module split left behind ([08d0b65](https://github.com/kouroshez/coding-os/commit/08d0b651a254b3a83dc49f2989be8a225390d6d6))
* **release:** unblock CI — regenerate api-types, split db pool, clean shellcheck ([68f2d2b](https://github.com/kouroshez/coding-os/commit/68f2d2b9ae4d781ef4d2a05d0953def51defcba1))
* **skills:** drop the live model id from the no-hardcoding example ([91f1fbe](https://github.com/kouroshez/coding-os/commit/91f1fbeb2c38d3bf97738adaef0159b04bd4d056))
* **tests:** assert sqlite3.Error so the rollback guard passes on 3.11+ ([c179e6b](https://github.com/kouroshez/coding-os/commit/c179e6b1884d0c15075a7f08441b87335c7a624c))
* **tests:** keep the cos-env marker-parity assertion within its size ratchet ([9e27c13](https://github.com/kouroshez/coding-os/commit/9e27c13a3dfa17ea75abf5c6a548f2ad3d6ea919))
* **tests:** repoint the assertions the cos-env and config splits moved ([3ac4da3](https://github.com/kouroshez/coding-os/commit/3ac4da3d6454dc8fffd597f5e6c9c40fcfe6273e))
* **update:** re-register hooks in the agent settings file when it falls behind ([47c7030](https://github.com/kouroshez/coding-os/commit/47c70304cff3bbe8136312fb1766b57e5b77b148))
* **update:** stop cos update relinking skills the project opted out of ([0f8adc4](https://github.com/kouroshez/coding-os/commit/0f8adc4db299092dfc3bdd95e7b64ec0e210a6d7))
* **web:** keep the cognition helpers reachable and patchable after the split ([76f46c1](https://github.com/kouroshez/coding-os/commit/76f46c1e66c23cbc2df93fd7f09ae1a4ac5294f0))
* **web:** re-export the moved cognition helpers from the facade ([d753929](https://github.com/kouroshez/coding-os/commit/d75392926ce0c92790b220c7b8f7ae542346440b))


### Changed

* **board_os:** split id allocation, card shaping and forge refs out of _mcp_shared ([a0dc6c6](https://github.com/kouroshez/coding-os/commit/a0dc6c6ef799687fc11ddffb0c4a11ca00cb28cb))
* **board_os:** split reclaim into stranded, pick, report and work-log modules ([54d08b0](https://github.com/kouroshez/coding-os/commit/54d08b0ada10a6bb755b77f74eae0af9bda9c494))
* **board_os:** split the git commit sources and the edit tool out of task history ([e0d5fef](https://github.com/kouroshez/coding-os/commit/e0d5fefc724fe5ff1abb2a9e3c63359b70d34d05))
* **board_os:** split the override audit and result types out of the gate validator ([f8112e0](https://github.com/kouroshez/coding-os/commit/f8112e0ec4aab60e2f310f783b9631d05f839651))
* **board_os:** split the ready label and reposition tools out of the lifecycle module ([1b5818b](https://github.com/kouroshez/coding-os/commit/1b5818b2859aa1261a6f37e622b2e5d2279343f5))
* **board_os:** split workflow into types, wip, deps, frontmatter, and gates ([926297d](https://github.com/kouroshez/coding-os/commit/926297dc0391a99c294a833f080fb479225b1946))
* **claude:** lift prompt, schema, env and result mapping out of dispatch ([0135441](https://github.com/kouroshez/coding-os/commit/01354419f6be6ada28011d49aa85c089e87733c3))
* **claude:** split the SDK dispatcher into options, telemetry and result modules ([9501dcd](https://github.com/kouroshez/coding-os/commit/9501dcde8268da04df2be6f6439920fac7db3f32))
* **clean-code:** move the error-handling and split-mechanics depth into references ([dc6ac4e](https://github.com/kouroshez/coding-os/commit/dc6ac4e263bf38ac9d7f077c72a4084d53774a2e))
* **cli:** move per-project skill enablement out of the skill commands ([4e9398c](https://github.com/kouroshez/coding-os/commit/4e9398c67991819183a250e008d9ec798c18395b))
* **cli:** move the first doc + graph index runs out of the init phase driver ([336b885](https://github.com/kouroshez/coding-os/commit/336b88532c381be7789205a7612bb89a83898117))
* **cli:** move the installed-asset manifest engine out of cos update ([4b29d21](https://github.com/kouroshez/coding-os/commit/4b29d21d2cea3096cbe0b4cd1d5df861f8455099))
* **cli:** split AGENTS.md, CI and Docker rendering out of renderer.py ([0acefef](https://github.com/kouroshez/coding-os/commit/0acefef5cd7a7bc613f88dcc38d0cece7e08aca7))
* **cli:** split board commands into shared, lifecycle, views, outcome and validate ([9a8dccf](https://github.com/kouroshez/coding-os/commit/9a8dccf6665e770110e365762940e94004ab19e0))
* **cli:** split doctor_extras into runtime, adapter and project checks ([b77220b](https://github.com/kouroshez/coding-os/commit/b77220bf6132548ffa88ec0f6fdc3deca77e6806))
* **cli:** split graph commands into shared, query, reindex, ingest and group modules ([cb86e0a](https://github.com/kouroshez/coding-os/commit/cb86e0a5f81ad7edbe90397dfe9e4e136a60dcb3))
* **cli:** split hub file locations and the service group out of hub_commands ([94a61e2](https://github.com/kouroshez/coding-os/commit/94a61e2e4b27111db392d549425ac89a7c0ab692))
* **cli:** split init target resolution, git bootstrap and materializers into leaves ([39f81d7](https://github.com/kouroshez/coding-os/commit/39f81d7ee171b66ebb637fc5ab0236dd71b892c7))
* **cli:** split main into path leaf, init, adopt, install and runtime command modules ([90f4b25](https://github.com/kouroshez/coding-os/commit/90f4b25060571eb2cb5ac5b776d74567e23ca3dc))
* **cli:** split the core-rule link cascade out of the module commands ([9af0a9c](https://github.com/kouroshez/coding-os/commit/9af0a9ce80e527948c13d2767c061a1364bbe437))
* **cli:** split the doctor check-orchestration sequence into a leaf ([34d7fde](https://github.com/kouroshez/coding-os/commit/34d7fdefd1aebdce264a2782a0ce66046c9a27cf))
* **cli:** split the graph doctor checks into pipeline, storage and embedding leaves ([810b763](https://github.com/kouroshez/coding-os/commit/810b7630eb4a99f742c445b97213043ffa9b1681))
* **cli:** split the runtime doctor checks into cognition, hooks, presence and schedule ([5a8f65f](https://github.com/kouroshez/coding-os/commit/5a8f65fa9f37a3d6f88103949c76ba72ff719408))
* **cli:** split the stack registry into manifest parsers and relocation rules ([d5c9b0a](https://github.com/kouroshez/coding-os/commit/d5c9b0a42850f1aa986da648c07c1ff2b0f8ade7))
* **cli:** split the stack-registry and MCP launch doctor checks into leaves ([15f78dd](https://github.com/kouroshez/coding-os/commit/15f78dda5923fe8246e2f164fca25932df778e67))
* **core:** split learning.py and graph.py along their real cohesion seams ([da130a2](https://github.com/kouroshez/coding-os/commit/da130a23beb8e9783a1923e5f11bbc39a5a7b924))
* **graph_os:** decompose cos_graph_doctor into edge, orphan and path checks ([5712ad4](https://github.com/kouroshez/coding-os/commit/5712ad4aa6b388d5b5f762977b1e4b044eccf963))
* **graph_os:** decompose the ts symbol walk into a declaration pass and a call pass ([b23a6d7](https://github.com/kouroshez/coding-os/commit/b23a6d76778ea3d521ae52ab4171839e6efab37f))
* **graph_os:** move the doctor's orphan classifier to a leaf module ([421e0ae](https://github.com/kouroshez/coding-os/commit/421e0ae5fee5ec79af8e56dfd4fed136cc36012b))
* **graph_os:** split change analysis into impact, rename and contract modules ([7dde54a](https://github.com/kouroshez/coding-os/commit/7dde54a8a68708363be09af4b0ca485eeb25f79f))
* **graph_os:** split code_generic into spec, node walk and edge-hook modules ([8299fa7](https://github.com/kouroshez/coding-os/commit/8299fa7044c2e590072583135a82850f8f73e51c))
* **graph_os:** split code_go into uid, symbol, type, package, call and regex modules ([abcf452](https://github.com/kouroshez/coding-os/commit/abcf45255c7b714a854b4905270c9be796072d72))
* **graph_os:** split code_php into a uid leaf, symbol walker, and call walker ([1bf573a](https://github.com/kouroshez/coding-os/commit/1bf573adc512b1abc9269b62ea7617dcb28d28f6))
* **graph_os:** split code_python into uid, decl, tree-sitter, visitor and emit modules ([92858a4](https://github.com/kouroshez/coding-os/commit/92858a41c860e8bccdbac0ac8b67e1d96e359f6f))
* **graph_os:** split code_ts into a uid leaf, node primitives, symbol walk and regex scanners ([ff6824e](https://github.com/kouroshez/coding-os/commit/ff6824e7582bec536982335c63430a761b0d6f3c))
* **graph_os:** split md_links into a shared base leaf, uids, resolve and section modules ([b4ff3fb](https://github.com/kouroshez/coding-os/commit/b4ff3fbdce211c3b35cb88d4ba9e33b7ffbb77a5))
* **graph_os:** split the community processes view out of the export tool ([0d366dc](https://github.com/kouroshez/coding-os/commit/0d366dce40c570190f2f8a4c7e48ad1747d89c1a))
* **graph_os:** split the contracts extractor into one module per ecosystem ([2b87fff](https://github.com/kouroshez/coding-os/commit/2b87fffc58155a7c07151b2549c7f1562077f8e6))
* **graph_os:** split the graph kernel into envelope, walk and lookup leaves ([4b83aa3](https://github.com/kouroshez/coding-os/commit/4b83aa39cd2b7ea1f507a6944d712b8299669bf4))
* **graph_os:** split the insight tools into structure, centrality, ranking and hygiene ([5a76647](https://github.com/kouroshez/coding-os/commit/5a76647fff7b93e5806ad6605316f8d2e2e4459e))
* **graph_os:** split the PHP contract scanners into their own module ([0d66cc3](https://github.com/kouroshez/coding-os/commit/0d66cc382b647ecad5a27563f6835a8c46fd16f6))
* **graph_os:** split the read tools into read, paths, references and similar ([69a41cc](https://github.com/kouroshez/coding-os/commit/69a41cca4e08ca11a03f99073a5dfebe8c1361e5))
* **graph_os:** split the reindex dispatcher into routing, state and layer modules ([349d21b](https://github.com/kouroshez/coding-os/commit/349d21b42a0411077a1897533e40faa5485cdcb6))
* **graph_os:** split the sqlite backend into a connection base and three mixins ([9346953](https://github.com/kouroshez/coding-os/commit/934695334dc9301702015aec489f50e20aa55716))
* **graph_os:** split the TypeScript regex fallback out of code_ts ([4ad773a](https://github.com/kouroshez/coding-os/commit/4ad773ad9c9c9ca257afaa1a57dbc2254d8c43af))
* **graph_os:** split uid derivation and node emission out of the shell extractor ([7681d00](https://github.com/kouroshez/coding-os/commit/7681d00dac6a5d4686eee39ebb6a9aed74d2b1e9))
* **hooks:** move doc-sync symbol extraction to its own leaf module ([e0f378f](https://github.com/kouroshez/coding-os/commit/e0f378f64dffa29286b060c53d5a6c36010b58dc))
* **hooks:** split cos-env.sh into path, log, io and state function leaves ([017772f](https://github.com/kouroshez/coding-os/commit/017772fde92c0e3204538308fe733e884dac1b28))
* **hooks:** split the branch guard into shared refs, trunk and pr policy ([384d02b](https://github.com/kouroshez/coding-os/commit/384d02bbe976aca909b6119aa230fabca2e47e49))
* **hub-ui:** clear the last three files over the backstop ([18813f1](https://github.com/kouroshez/coding-os/commit/18813f1e913c473fb94571b8be502d084d2a25e6))
* **hub-ui:** split DashboardPage into types, format leaf, data hook and widgets ([c26f5df](https://github.com/kouroshez/coding-os/commit/c26f5df4a4bb9c000f8b0ce15e5357221943f6f6))
* **hub-ui:** split DoctorPage into one module per diagnostic tab ([9dbb0b0](https://github.com/kouroshez/coding-os/commit/9dbb0b0e1d6de3bc916af518cbdbc4a3b14c1a38))
* **hub-ui:** split HubHome into types, shared leaf, icons, card and dialogs ([b0213da](https://github.com/kouroshez/coding-os/commit/b0213dad6f6966c388277c06b787e160cbf69533))
* **hub-ui:** split OnboardingWizard into types, constants, controls and a composer hook ([fc1514e](https://github.com/kouroshez/coding-os/commit/fc1514ec8c9e6059626b3f6b32b86b44c79cad42))
* **hub-ui:** split SettingsPage into types, primitives and one module per section ([1db5d42](https://github.com/kouroshez/coding-os/commit/1db5d428ce0d45284e828033ed281fe7eac85201))
* **scheduled:** split nightly into memory, board and index leg modules ([4972240](https://github.com/kouroshez/coding-os/commit/497224053b763250761b18f3ee5e6bd3a4bda756))
* **scripts:** split the MCP audit into a shared harness and per-group probes ([98bb073](https://github.com/kouroshez/coding-os/commit/98bb073e315a12bdebc57528a0593f84d71b4092))
* **supervision:** split the routing policy out of the capacity breaker ([45fd7fd](https://github.com/kouroshez/coding-os/commit/45fd7fd43967bb05a4ee8b5dfbf994af95f5790e))
* **thinking_os:** move the embedding outbox into its own module ([a6871ea](https://github.com/kouroshez/coding-os/commit/a6871ea7b0adff694b525a9164e9deceafb93816))
* **thinking_os:** split cognition into supervise, audit, routing and classify ([5f11a81](https://github.com/kouroshez/coding-os/commit/5f11a81d39a5d393bc283a688fa45b532bad1516))
* **thinking_os:** split cognition.py into dispatch, a shared leaf, and the gates ([6506f74](https://github.com/kouroshez/coding-os/commit/6506f745ba31d09cfdbb314fdf8bc72ed736e37e))
* **thinking_os:** split doc tools into hints, retrieval and header modules ([6c6fc31](https://github.com/kouroshez/coding-os/commit/6c6fc314fd83d069d3a89c2fe469750dfc415eeb))
* **thinking_os:** split doc_indexer into chunking, sources and store modules ([a1e6488](https://github.com/kouroshez/coding-os/commit/a1e64889b856e4dbe549152d9c497be88bd70bf0))
* **thinking_os:** split formula dispatch into request building and persistence ([cbf7fd4](https://github.com/kouroshez/coding-os/commit/cbf7fd4c47d64f8b8803f6c0e0093621c9906f2f))
* **thinking_os:** split learning into extract, suggest, validate and generalize modules ([789c734](https://github.com/kouroshez/coding-os/commit/789c734b416ab019bb1480f8cb7f15fc06b6252e))
* **thinking_os:** split memory tools into ranking, semantic and search modules ([5452fba](https://github.com/kouroshez/coding-os/commit/5452fba25c2ebb037fa1a9eb6175aaa760f7245d))
* **thinking_os:** split skill routing, weights and failure anatomy out of routing.py ([021b7de](https://github.com/kouroshez/coding-os/commit/021b7de8ea133dab523467837816f1a1629e6426))
* **thinking_os:** split the agent and situation registry loaders out of cognition ([9ed4c36](https://github.com/kouroshez/coding-os/commit/9ed4c369e0652394dad6d6b17039824f11825c11))
* **thinking_os:** split the cognitive artifact value types out of the schemas module ([0ef8ce4](https://github.com/kouroshez/coding-os/commit/0ef8ce41b94fec6491430b068f0750ccd180643f))
* **thinking_os:** split the cos_task_* tools into records and lifecycle modules ([3169a07](https://github.com/kouroshez/coding-os/commit/3169a07b1078a1be8fc82431281a377553dc3e65))
* **thinking_os:** split the human-readable report renderer out of health_check ([27bd214](https://github.com/kouroshez/coding-os/commit/27bd21424186e6aff0eaa6e0bd7ac81cc7a60581))
* **thinking_os:** split the MCP envelope into size, trim, subgraph, errors, and gating ([d11b6ce](https://github.com/kouroshez/coding-os/commit/d11b6ceae5eb529436ef5c37468ac16ae0d72b71))
* **thinking_os:** split the metric, recall and learning tools out of _tools_memory ([08b2780](https://github.com/kouroshez/coding-os/commit/08b2780fc3b4175f5ea35aba8b56414886af0f21))
* **thinking_os:** split the prompt keyword heuristics out of the formula composer ([c4234fb](https://github.com/kouroshez/coding-os/commit/c4234fb1911149168f41a41c60b242a9ab20abc2))
* **web:** move the cognition router to a leaf and split out the dispatch views ([e8c9169](https://github.com/kouroshez/coding-os/commit/e8c9169df4467b43fb253f812087710142fc4a88))
* **web:** split board routes into shared, presence, autospawn, git and view modules ([11721b0](https://github.com/kouroshez/coding-os/commit/11721b0e89c285c05be715541ccc594aecd1eb77))
* **web:** split cognition chat serialization into a leaf module ([080cca3](https://github.com/kouroshez/coding-os/commit/080cca39eb381644cd9fe59d825b705045cf97f2))
* **web:** split hub routes into shared, init, init-routes and scan ([7dad131](https://github.com/kouroshez/coding-os/commit/7dad131e998113568440eebf5098d393e9d28c05))
* **web:** split presence runtime readers and context accounting into leaves ([8141db5](https://github.com/kouroshez/coding-os/commit/8141db55256d606d882cc6b3d462a7dc04621dc9))
* **web:** split the cached graph export endpoint off the thin route wrappers ([2da5a2d](https://github.com/kouroshez/coding-os/commit/2da5a2d8e0a545d1d708d4f26ba0b0bbf37c3e5b))
* **web:** split the cognition chat routes from their SDK, prompt and lookup seams ([825389c](https://github.com/kouroshez/coding-os/commit/825389c777d2ead7b0e0990cfd3fe4640715c180))
* **web:** split the cognition routes into chat and onboarding modules ([a2c2957](https://github.com/kouroshez/coding-os/commit/a2c29577b998cd7eba93a2b4e4eacf2eb3d2dbdf))
* **web:** split the config routes into shared, read and mutation modules ([a283be8](https://github.com/kouroshez/coding-os/commit/a283be807de4460bd42468e06aa8a76093bfd581))
* **web:** split the presence and activity snapshots out of the SSE stream route ([d413170](https://github.com/kouroshez/coding-os/commit/d4131700ec1d5f495dc98de36b0dbfcb4e52abae))


### Documentation

* **adr-0016:** record the held-out eval-gate spike verdict as a measured no-go ([b9326b0](https://github.com/kouroshez/coding-os/commit/b9326b0ee84f1ddaca3fae45992a52c6c9d4c709))
* **ci-gates:** record the four burndown splits and the two traps they surfaced ([fbb77e5](https://github.com/kouroshez/coding-os/commit/fbb77e5a4eb663da2af5a74e85ed7b8871da7bb0))
* **ci-gates:** record why embeddings.py stays whole and how the envelope split cleared mypy ([bf34bad](https://github.com/kouroshez/coding-os/commit/bf34bad901d9d0a05f98fbb542b652ae13d26e2f))
* **ci:** record why the pr_commands split was reverted ([b2c8f70](https://github.com/kouroshez/coding-os/commit/b2c8f70b4ae5bcc144489abac38e9298f6a30eba))
* **clean-code:** adopt one output contract for scripts and checks ([99d6000](https://github.com/kouroshez/coding-os/commit/99d600055155cf9e23573507f97d2a2621ea9f68))
* **clean-code:** name resource lifetime on the failing path as a rule ([d26fd8f](https://github.com/kouroshez/coding-os/commit/d26fd8f3b7d4cccd40524cd9a09b9936d6143d91))
* **clean-code:** record the five resolution mechanisms a module split breaks ([e768e4b](https://github.com/kouroshez/coding-os/commit/e768e4bbcc701680d3a1197f892c1e46c08da88c))
* **insights:** record the reproduce-before-fixing lesson from TASK-929 ([319f681](https://github.com/kouroshez/coding-os/commit/319f681098deea599c669f2a9e10447bc3dc17c7))
* **insights:** record the type-checker re-export trap in a facade split ([5e27b56](https://github.com/kouroshez/coding-os/commit/5e27b56e480404ff44cf8ac291912192f11216d2))
* **readme:** merge the two quickstarts and correct the supervision copy ([b11a987](https://github.com/kouroshez/coding-os/commit/b11a987ad94c46e22a416ff5bc1fc210403c4cd7))
* record the real oversized-file state after the burndown session ([cb0f23b](https://github.com/kouroshez/coding-os/commit/cb0f23b05740607ac3a0369627ef9a720e258df4))
* record the session-context exception and the real burndown numbers ([b8b30e2](https://github.com/kouroshez/coding-os/commit/b8b30e29302908d94acb5fde77d58965a39fb503))
* **skills:** add upload, rate-limit, concurrency, CQS and file-splitting standards ([51d48c1](https://github.com/kouroshez/coding-os/commit/51d48c177eff65fd75a64e87e4fbdd3c4018763c))


### Build

* **deps:** bump pydantic-settings from 2.14.1 to 2.14.2 ([#25](https://github.com/kouroshez/coding-os/issues/25)) ([b972718](https://github.com/kouroshez/coding-os/commit/b9727185d238411ccfee102045f5e68f3ca8e0fe))

## [0.3.12](https://github.com/kouroshez/coding-os/compare/v0.3.11...v0.3.12) (2026-08-10)


### Added

* **quality:** enforce an 800-line file ceiling at write time and in consumers ([859425a](https://github.com/kouroshez/coding-os/commit/859425a4d8ed0bdd47ff27ae059adeb8944bf59e))
* **quality:** make the file-size budget cohesion-first and surface it everywhere ([541b643](https://github.com/kouroshez/coding-os/commit/541b6439a7ae895bc1f18522188067ecf87b53a8))


### Fixed

* **ci:** give diff-cover a real merge base so the gate can pass ([20248dd](https://github.com/kouroshez/coding-os/commit/20248ddef45aa61c2c8cf6438b2bd7ee71f29b9d))
* **ci:** reformat after the main.py split and tighten the size ratchet ([3602dce](https://github.com/kouroshez/coding-os/commit/3602dcef542877cebef7912be261befb5dcab91e))
* **ci:** stop counting unresolvable flat sibling imports in the mypy ratchet ([93a09ab](https://github.com/kouroshez/coding-os/commit/93a09ab8feeb6280b21c16c5bea3c2a25065c4c0))
* **thinking_os:** make the database sibling imports work under both import identities ([e257310](https://github.com/kouroshez/coding-os/commit/e257310ed1607b412f6e954f9f6314001194f146))


### Changed

* **cli:** split main.py into cohesive init modules, 3111 lines to 1605 ([3f1cabc](https://github.com/kouroshez/coding-os/commit/3f1cabc17512a61058060c333a9465b32aac466d))
* **thinking_os:** split database.py into paths, the migration ledger, and a facade ([70f3533](https://github.com/kouroshez/coding-os/commit/70f3533f59223e7a521023770afed5475d67719e))
* **thinking_os:** split the 3159-line server.py into a facade plus domain modules ([4d12c4d](https://github.com/kouroshez/coding-os/commit/4d12c4deeb7b05f24ba491a1ec13d0617907e1f2))


### Documentation

* **insights:** record the four break modes of a dual-identity module split ([7414348](https://github.com/kouroshez/coding-os/commit/7414348a462775380e2ac946153281b133b02c3d))


### Build

* **deps:** bump aiohttp from 3.13.5 to 3.14.3 ([#29](https://github.com/kouroshez/coding-os/issues/29)) ([e96e7cf](https://github.com/kouroshez/coding-os/commit/e96e7cf596e3a329b2a91c7089c297f2063e76c1))
* **deps:** bump cryptography from 48.0.0 to 50.0.0 ([#26](https://github.com/kouroshez/coding-os/issues/26)) ([0f70fed](https://github.com/kouroshez/coding-os/commit/0f70fed7169283b10f5202aa087950058baefe4d))
* **deps:** bump mcp from 1.27.2 to 1.28.1 ([#27](https://github.com/kouroshez/coding-os/issues/27)) ([ea27f11](https://github.com/kouroshez/coding-os/commit/ea27f11ea7cfa5d4db2276883ba63fe61fd2a447))
* **deps:** bump python-multipart from 0.0.29 to 0.0.31 ([#51](https://github.com/kouroshez/coding-os/issues/51)) ([64296e1](https://github.com/kouroshez/coding-os/commit/64296e100b1a78e5efb1145bc4a58842aebc0977))
* **deps:** bump starlette from 1.2.1 to 1.3.1 ([#50](https://github.com/kouroshez/coding-os/issues/50)) ([86e2a15](https://github.com/kouroshez/coding-os/commit/86e2a15d289dc24d898ddc4906bcf56ba4e145a1))
* **deps:** bump torch from 2.12.0 to 2.13.0 ([#28](https://github.com/kouroshez/coding-os/issues/28)) ([de6cc90](https://github.com/kouroshez/coding-os/commit/de6cc900490f99c4f9411288d86c2ecd9ae7cdcf))

## [0.3.11](https://github.com/kouroshez/coding-os/compare/v0.3.10...v0.3.11) (2026-08-10)


### Fixed

* **ci:** keep sigstore bundles out of the PyPI upload directory ([5080d3c](https://github.com/kouroshez/coding-os/commit/5080d3c90b9a3ee13328773a84a4e365e3f52c0e))
* **ci:** write the release SBOM to an existing directory ([3461b46](https://github.com/kouroshez/coding-os/commit/3461b46a0512b2e869a082b2670c5116ceef8001))

## [0.3.10](https://github.com/kouroshez/coding-os/compare/v0.3.9...v0.3.10) (2026-08-09)


### Added

* **board:** add cos task-validate --repair for stale duplicate frontmatter ([d609a32](https://github.com/kouroshez/coding-os/commit/d609a32b174aefeaa816930154a94b0fecba04c4))
* **graph_os:** reproducible third-party token-cost benchmark harness ([ba8d79c](https://github.com/kouroshez/coding-os/commit/ba8d79c65f368bedd2d302ba69bf49f34074d6cb))


### Fixed

* **cli:** stop cos init rejecting piped stdin for the agent prompt ([e1b4a86](https://github.com/kouroshez/coding-os/commit/e1b4a86f7878f2da76dddd4850bd6ec63f922e8c))
* **cli:** stop cos update reporting drift on a freshly initialised project ([6e0a95f](https://github.com/kouroshez/coding-os/commit/6e0a95fa2bd9cefcd2b5656303c745a0f5a02a06))
* **lint:** clear the ruff baseline and fix bug-prone patterns ([7caea1e](https://github.com/kouroshez/coding-os/commit/7caea1ed35f974ba091a17cf2c012d0a1a51eb9a))
* **tests:** type the frontmatter-repair tests and use the core.board_os import path ([d20bcbc](https://github.com/kouroshez/coding-os/commit/d20bcbc7666a07bd37e954e8cff0f0e02a942411))
* **types:** declare __all__ on the split facades so re-exports are explicit for mypy ([2c6fdac](https://github.com/kouroshez/coding-os/commit/2c6fdac48106d74dfd6b9303ecd5ad7c4523df53))


### Changed

* **board_os:** split mcp_tools.py into a facade over private _mcp_* siblings ([6f0e9fc](https://github.com/kouroshez/coding-os/commit/6f0e9fc4f78ec84ed0a211641aadade4287639c3))
* **cli:** split doctor.py into a facade over doctor_checks_* siblings ([2ec606b](https://github.com/kouroshez/coding-os/commit/2ec606b4004486da3c27b1efb7db15287d3c8b30))
* **graph_os:** split graph.py into four private tool-family modules ([8478d64](https://github.com/kouroshez/coding-os/commit/8478d6408108d8838e78d284fde7a4181377c241))
* **tests:** split test_cli.py into _cli_suite part modules ([141e102](https://github.com/kouroshez/coding-os/commit/141e1029ec6977c022347e0ad56d9b436a814542))


### Documentation

* add front-matter headers to ci-gates and stability-contract ([b19fcf1](https://github.com/kouroshez/coding-os/commit/b19fcf1a87dd1c82151b08aaf93d108edca58079))
* correct the mypy baseline and state each gate's real scope ([863c5b4](https://github.com/kouroshez/coding-os/commit/863c5b44ecb0753bbbbe60a1b374eb184d914034))
* **governance:** add GOVERNANCE + MAINTAINERS and the agent-workflow contributor guide ([4915a67](https://github.com/kouroshez/coding-os/commit/4915a67172dd5cffabad1585c01e727cc4b442e7))
* **readme:** correct the supervision cooldown scope and list the command ([299c4f0](https://github.com/kouroshez/coding-os/commit/299c4f033f0263212ad9c137f7305ed970490fff))
* refresh generated indexes for ci-gates and stability-contract ([6bd0391](https://github.com/kouroshez/coding-os/commit/6bd0391662e7dde5dbba693a9e4eb2b1c17ced10))


### Build

* **coverage:** scope the coverage gate to src/core on the src suites ([f7a7dec](https://github.com/kouroshez/coding-os/commit/f7a7dec6dd4eff5e6230935de064802298d8ac62))

## [0.3.9](https://github.com/kouroshez/coding-os/compare/v0.3.8...v0.3.9) (2026-08-07)


### Fixed

* **board:** anchor the DoD verify ledger to the project root ([1a04d6e](https://github.com/kouroshez/coding-os/commit/1a04d6ee629c038ce34788962a2d119a09dcb534))
* **cli:** stop cos update deleting adapter-owned hooks ([54dac1d](https://github.com/kouroshez/coding-os/commit/54dac1d7cafcc4e3da36f44ec43b74efa439ffd5))
* **hub:** keep a saved supervision target visible when its adapter is unavailable ([9d54c91](https://github.com/kouroshez/coding-os/commit/9d54c91db3cc0bb8b7f595bd0036053cb8fd9163))
* **hub:** stop the settings toggle reading inverted ([5966767](https://github.com/kouroshez/coding-os/commit/5966767657b86192d0248b7e687841e19aaf661a))
* **supervision:** enforce trigger modes and make the orchestrator target the role default ([f221330](https://github.com/kouroshez/coding-os/commit/f2213309825fcc2ccb02aad11e034ef9b542b26a))
* **supervision:** hold the recovery probe for its whole run and report the soonest recovery ([44cfb37](https://github.com/kouroshez/coding-os/commit/44cfb37d2a69193740b875c89dd0fc6346fdd015))
* **supervision:** meter capacity per model pool instead of per adapter ([bfe13e6](https://github.com/kouroshez/coding-os/commit/bfe13e6e0b084ba0df917c619f4bbcd5ff2624b0))
* **supervision:** restore adapter validation and protect the capacity recovery probe ([8451079](https://github.com/kouroshez/coding-os/commit/84510794d60b6a4d77b2b651dfdfac5051aa2b0a))


### Documentation

* refresh the engineering index after the supervision doc update ([501687f](https://github.com/kouroshez/coding-os/commit/501687f91c092339fd9dd5729f808b546a44723c))
* **rules:** sync the model-routing rule to the enforced supervision trigger modes ([96cefa4](https://github.com/kouroshez/coding-os/commit/96cefa429057e033d7257038e5092b7eb7455c29))
* **supervision:** document probe-lease duration, fleet exhaustion, and the adapter contract ([05ee39c](https://github.com/kouroshez/coding-os/commit/05ee39c3c92e79e286808049ddd35c24eb659800))
* **supervision:** document the enforced contract, add the operator playbook and README section ([b1d0633](https://github.com/kouroshez/coding-os/commit/b1d06334da87b4c51f3eb98155587d3557dfe96f))
* **supervision:** record what a provider limit actually applies to ([72c8c2b](https://github.com/kouroshez/coding-os/commit/72c8c2bfbf609d0cf26c8db80d144ebe1405907a))

## [0.3.8](https://github.com/kouroshez/coding-os/compare/v0.3.7...v0.3.8) (2026-08-07)


### Fixed

* make supervision configurable without Hub ([33001c0](https://github.com/kouroshez/coding-os/commit/33001c04397843281c0422dc124a99d477e7341e))
* sync shared supervision OpenAPI schema ([29e2509](https://github.com/kouroshez/coding-os/commit/29e2509adef06a165705bcf463e13af52b12166a))

## [0.3.7](https://github.com/kouroshez/coding-os/compare/v0.3.6...v0.3.7) (2026-08-07)


### Added

* add configurable agent supervision ([b924120](https://github.com/kouroshez/coding-os/commit/b92412003248b2acc4421b7828d950af4ffe91f1))


### Fixed

* sync Hub OpenAPI snapshot ([bdbe6be](https://github.com/kouroshez/coding-os/commit/bdbe6be8ae3aca22f86bfbba427a4fd150aaf874))


### Documentation

* define configurable agent supervision ([bc5846f](https://github.com/kouroshez/coding-os/commit/bc5846ffcf2c91991488ba972242b086de791c0e))

## [0.3.6](https://github.com/kouroshez/coding-os/compare/v0.3.5...v0.3.6) (2026-08-06)


### Fixed

* **ci:** refresh golden fixtures and scaffold manifest for the CLAUDE.md entrypoint ([4251243](https://github.com/kouroshez/coding-os/commit/4251243bb2a10ef3378645da5856261a9997c27e))
* **cli:** emit Node 22 in generated CI and the TypeScript Dockerfile ([cceba34](https://github.com/kouroshez/coding-os/commit/cceba345005e627e181550de7b64ef873e0ed357))
* **release:** keep the PyPI recovery hatch reachable and pin checkout to the release sha ([ce2d180](https://github.com/kouroshez/coding-os/commit/ce2d180a0d6c2b93887321bc4be9ac67f2b28fbc))

## [0.3.5](https://github.com/kouroshez/coding-os/compare/v0.3.4...v0.3.5) (2026-08-06)


### Fixed

* **templates:** raise the go-fiber dependency floors past 21 advisories ([1a30a05](https://github.com/kouroshez/coding-os/commit/1a30a0583a001b60f5c440e86500c5ca92b4cf6e))
* **cli:** create each adapter's root entrypoint symlink during init and update ([beceeaa](https://github.com/kouroshez/coding-os/commit/beceeaa691786b6726a15bd1fe125583eb92e8ce))

### Documentation

* **readme:** point the version badge at PyPI instead of GitHub releases ([f7376f3](https://github.com/kouroshez/coding-os/commit/f7376f3c1c91681207a87bf4faeb523a96c32458))
* **readme:** drop the per-project token figures from the scoping section ([2ab0420](https://github.com/kouroshez/coding-os/commit/2ab0420521bda92521d7371ae285af1e2a067e17))
* **readme:** state skill scoping accurately with measured numbers ([57f2cd0](https://github.com/kouroshez/coding-os/commit/57f2cd01f62b444fe7eb3bebbfe9b4d87ab886f0))
* drop residual references to removed third-party material ([70788bb](https://github.com/kouroshez/coding-os/commit/70788bb9ab2244167a8cd6d3d249dc1924665d70))
* translate all remaining non-English prose to English ([f26ff1d](https://github.com/kouroshez/coding-os/commit/f26ff1d0861e830b634518cd9e640e40a541bdc4))
* **readme:** lead with measured context economics + a visible support surface ([e265f88](https://github.com/kouroshez/coding-os/commit/e265f88ea365d213b1927a34e480c44a0640abaa))

### Build

* **release:** pin last-release-sha so the changelog starts at 0.3.4 ([e09bc04](https://github.com/kouroshez/coding-os/commit/e09bc041ba9ad95945611aa3b20273cd92d63c2d))

## [0.3.4](https://github.com/kouroshez/coding-os/compare/v0.3.3...v0.3.4) (2026-08-05)


### Fixed

* **docs-lint:** audit the last unwatched doc subtree + GitHub-accurate anchor slugs ([02c8a5b](https://github.com/kouroshez/coding-os/commit/02c8a5bed5db35d118df8f2bf1d89f67f4e8ff22))
* **hub-ui:** update vulnerable transitives + react-router-dom to the patched 7.18 ([f4a942d](https://github.com/kouroshez/coding-os/commit/f4a942d1e21f3e357b8cdd24312c7ea44a52dee5))
* **security:** declare and enforce why credential-shaped test fixtures are safe ([bad64a7](https://github.com/kouroshez/coding-os/commit/bad64a76717d3a099391342dc8d52211303e0b60))
* **templates:** nestjs 11, laravel 12 and puma 7.2.1 floors clear their advisories ([1a602ec](https://github.com/kouroshez/coding-os/commit/1a602ec7a05cec143d90e3350de388afb93058d9))
* **templates:** npm floors above known-vulnerable ranges + repair the SvelteKit toolchain ([5143d3a](https://github.com/kouroshez/coding-os/commit/5143d3aee14eec181603f2d6996c1e8cf0237a92))
* **templates:** quote the go.mod module placeholder so Go can parse it ([3254a44](https://github.com/kouroshez/coding-os/commit/3254a44dab4d03766e3a1d1409be3aa874cb199d))

## [0.3.3](https://github.com/kouroshez/coding-os/compare/v0.3.2...v0.3.3) (2026-08-04)


### Fixed

* **cli:** honest post-init next steps + document the Hub-optional CLI loop ([cf434fa](https://github.com/kouroshez/coding-os/commit/cf434fab4b4df3126336fbe112c1e6b71019b5f8))
* **cli:** post-init quick start prints commands that actually run ([729ce10](https://github.com/kouroshez/coding-os/commit/729ce10d16f3e70c11c0804ac35adfeac6fd94b1))
* **readme:** color-safe release badge URL so release-please version bumps keep the color ([4ff70b4](https://github.com/kouroshez/coding-os/commit/4ff70b4a2b98c625615b064093a2fac5a260287b))
* **readme:** dynamic GitHub release badge — works now the repo is public ([70a4699](https://github.com/kouroshez/coding-os/commit/70a469911860ba4a2d6c9257c857433c5724402d))


### Documentation

* lead with the modular story — take only what you need ([50e4bb6](https://github.com/kouroshez/coding-os/commit/50e4bb693b1241fb0d81b66e14e7300da3c92ea4))
* Maven Wrapper attribution per Apache-2.0 4(d) + final name sweep ([6068c3e](https://github.com/kouroshez/coding-os/commit/6068c3e7fe327aed8249209b0dc5a33cea70ccda))
* **readme:** accurate profile ladder + paste-safe shell fences ([ce1ba81](https://github.com/kouroshez/coding-os/commit/ce1ba8152ce6331a02ca7f4644dcfbe468b7d683))
* **readme:** live CI workflow badge now that Actions run green in public ([488531c](https://github.com/kouroshez/coding-os/commit/488531cd681c2fdaefeb6d19a104eda4b27b6279))
* **workflow:** ship the modularity note to consumer projects, not just the meta-repo ([467776a](https://github.com/kouroshez/coding-os/commit/467776ab62d39ea64b8a4518048e3424acbc089d))

## [0.3.2](https://github.com/kouroshez/coding-os/compare/v0.3.1...v0.3.2) (2026-08-04)


### Added

* **docs-lint:** audit all root *.md and resolve link targets case-exactly ([a441719](https://github.com/kouroshez/coding-os/commit/a4417196baf172e46d1e5a79385ae55775100b99))


### Fixed

* regenerate derived artifacts left stale by the codex-parity change ([3068588](https://github.com/kouroshez/coding-os/commit/306858831cf170a40550fb2baef7e2ba0ad212ab))
* **release:** self-updating README release badge via release-please extra-files ([a11c909](https://github.com/kouroshez/coding-os/commit/a11c909603856c7807b91260affeeed9e50f42ba))


### Documentation

* **readme:** dynamic release badge so the version never goes stale ([3a35cf5](https://github.com/kouroshez/coding-os/commit/3a35cf5f837990e661012e242eca38d774b4e940))
* **readme:** restore Sponsor links now that GitHub Sponsors is live ([1eba56d](https://github.com/kouroshez/coding-os/commit/1eba56dd80b191b049142338f82a030e05c936f8))
* **readme:** slim the front page — move graph/docker deep-dives to engineering docs ([5a792da](https://github.com/kouroshez/coding-os/commit/5a792dad7b3199d2927c400177ae146f3fbd5837))
* replace absolute developer paths with neutral placeholders ([e0ff839](https://github.com/kouroshez/coding-os/commit/e0ff839b8c1a36603c766764976309136ddc9ec1))

## [0.3.1](https://github.com/kouroshez/coding-os/compare/v0.3.0...v0.3.1) (2026-08-04)


### Added

* **adapters:** complete Codex SDK and hook parity ([c0e1870](https://github.com/kouroshez/coding-os/commit/c0e187054b2a905c985d378805f7d2ba7058fc5d))
* **adapters:** dual Claude auth mode — subscription OAuth or API key, selectable in Hub panel ([7743797](https://github.com/kouroshez/coding-os/commit/77437972339703d7bff9ce0fe569460aab5c8ee1))
* **adapters:** refresh Codex SDK and hook parity ([2abec02](https://github.com/kouroshez/coding-os/commit/2abec02ad3a5c5218aa05b26a44fe20abdb76ff6))
* **adapters:** versioned agent memory — in-repo .agents/memory with self-repairing harness symlink ([099fef0](https://github.com/kouroshez/coding-os/commit/099fef0f62e44cb4e5b2f390070747c65dbb8f70))
* **board:** autonomy-gated auto-commit of board↔git drift + fix silent drift-task filing ([93de359](https://github.com/kouroshez/coding-os/commit/93de359f586341695d511c642e6358ec91188fb8))
* **board:** blocked-lane SLA aging via blocked_sla_hours knob (observability only) ([fc8c5d1](https://github.com/kouroshez/coding-os/commit/fc8c5d1ad25b73bf882bbe92aacfc3c7504e934d))
* **board:** graduated DoD acceptance gate at complete + fix for_kind merge clobber ([ae11594](https://github.com/kouroshez/coding-os/commit/ae11594de35349509e8d5ea0311e61ef79c8cb4e))
* **board:** hook-block trend KPI in cos retro (blocks/session vs prior period) ([46ce11b](https://github.com/kouroshez/coding-os/commit/46ce11bf668702dbe262a3f4e6c3749910dfafc5))
* **board:** warn on session-created un-ready icebox cards (create-then-park nudge) ([74c684e](https://github.com/kouroshez/coding-os/commit/74c684ef44d5b6bd0fd8cb9190748da34c99b577))
* **cli:** --enable-module escape from profile+disable union on init/adopt ([92e22e3](https://github.com/kouroshez/coding-os/commit/92e22e3fca34bbd570b26c2b8ff71014e96f035c))
* **cli:** add owner-gated brain-sweep-changelog to retire legacy changelog rows ([2746981](https://github.com/kouroshez/coding-os/commit/274698117e5abdf6c2f3c8f654f58d9f9da22ff3))
* **cli:** generate backend Dockerfiles at init — render_dockerfile, cicd-gated ([3417a51](https://github.com/kouroshez/coding-os/commit/3417a51c72c4c40181b150be919a00f00e7918ca))
* **cli:** generate consumer CI workflow at init — render_ci_workflow, cicd-gated ([d5519e2](https://github.com/kouroshez/coding-os/commit/d5519e24228d9d047144900fe6d81965df52a5a5))
* **cli:** mention --preset in the interactive stack prompt ([54c69df](https://github.com/kouroshez/coding-os/commit/54c69dff764bb6e24776bb16539c7bd1dc040d6d))
* **cli:** stack-lint v2 soft checks + factory rows 13-18 + 4 backfilled rules ([a67c9b1](https://github.com/kouroshez/coding-os/commit/a67c9b185eb3f3c184cce310899178fea411ac9b))
* **cognition:** persist sub-agent transcript + cos cognition log --transcript ([1cb24c6](https://github.com/kouroshez/coding-os/commit/1cb24c62a3b1d01a9bb0feef747a0005e6c2b097))
* **core:** doctor rule_drift + doc_drift audit + Hub drift banner (F-D) ([f4bee05](https://github.com/kouroshez/coding-os/commit/f4bee055f4204112bc7c970f0d76c3959ad279cd))
* **core:** JIT convention-rule reminders via jit-recall glob map (jit-rules.tsv) ([a15378b](https://github.com/kouroshez/coding-os/commit/a15378bb6ba47d65b623f2526a7931a5b0702c70))
* **core:** live agent pip on task cards — pulse while the bound session works, click opens its chat ([dd05259](https://github.com/kouroshez/coding-os/commit/dd052592dad08b43bb3df51546eb0fd943783f4f))
* **core:** live-toggle doc prune/restore + correct doc_drift source mapping (F-B) ([eb89852](https://github.com/kouroshez/coding-os/commit/eb898528a29c0d26e8ad1e3cc2aedb3792d27caf))
* **core:** LLM friction-lesson distiller behind the dispatcher port (idempotent, budget-capped) ([0b70e65](https://github.com/kouroshez/coding-os/commit/0b70e65393d7b314562c63cb9d3b8c7263f0d40b))
* **core:** module-owned rules — cascade-unlink a disabled module's rules (F-A) ([af56209](https://github.com/kouroshez/coding-os/commit/af56209fc19eacdae46eec64b9f639a20ead1ab7))
* **core:** out-of-core module overlay so a plugin registers a module without forking (F-F) ([91d4ea0](https://github.com/kouroshez/coding-os/commit/91d4ea0fa3daa38148af680ed3721bc108be372c))
* **core:** promotion ladder — promoted lessons leave belief surfaces; retro drafts rule promotions ([cd79983](https://github.com/kouroshez/coding-os/commit/cd79983bfc509ca63086023861e4bbbbb3f8ad40))
* **core:** settings-gated board auto-spawn — drag icebox-&gt;in_progress dispatches an implementer ([17b282b](https://github.com/kouroshez/coding-os/commit/17b282b05d5afa9751ce33cec8c1de6d2854b9e9))
* **cost:** dispatch cost analytics + budget ladder; fix budget spent-today query ([2b539e7](https://github.com/kouroshez/coding-os/commit/2b539e7481f9d00a49588945008c98d5840cbe3f))
* **dispatch:** cost-routed multi-model dispatch — bandit, cheaper reviewer, adapter hint ([83ead02](https://github.com/kouroshez/coding-os/commit/83ead02d9d031968e8491f8b264db587709a1808))
* **dispatch:** per-chain budget ceiling, EvidenceBundle flock, max_turns hop-cap ([c4fa7ff](https://github.com/kouroshez/coding-os/commit/c4fa7ffd701bee1602f0709c3515adc2e11a319c))
* **docs:** lint scaffold docs for untagged module-owned slash commands (F-H) ([1554365](https://github.com/kouroshez/coding-os/commit/15543657cf409f1027e7aabdfd46f4eecba36779))
* **governor:** dedup make-target verify suites, not only bare pytest ([0d56c79](https://github.com/kouroshez/coding-os/commit/0d56c79ff68fd13abe1b94be46e97b130083333c))
* **hooks:** nudge-git-mode + banner git=pr field so pr-mode is surfaced proactively ([dab639b](https://github.com/kouroshez/coding-os/commit/dab639bd14a48db4b99f18afdcb93c87e2bf2aaa))
* **hooks:** nudge-reentry UserPromptSubmit reminder for an unbound in_progress task ([94eb7b2](https://github.com/kouroshez/coding-os/commit/94eb7b2d610a03d9cbc8905ceb73449915e75646))
* **hooks:** session-end advises on uncommitted non-docs code at end-of-turn ([b53ba48](https://github.com/kouroshez/coding-os/commit/b53ba48321b9a5fdfcdff10fa1823319fdaf527d))
* **hooks:** visible hook-parity deficits (N1) + rename-completeness teeth (N11) ([951817f](https://github.com/kouroshez/coding-os/commit/951817f3a174769d8a758b29a6ded691d4d9a93f))
* **hooks:** warn-diff-size nudges diff-minimal commits (fail-open) ([7ec570c](https://github.com/kouroshez/coding-os/commit/7ec570c5b6613c27790a7083077d97cb05063692))
* **hub:** add Config Adapters tab with runtime, models, and MCP wiring ([14997c4](https://github.com/kouroshez/coding-os/commit/14997c4179854eb095d3db17b43991f591877a87))
* **hub:** add Marketplace top-nav tab (Extension Manager coming-soon) ([b77abef](https://github.com/kouroshez/coding-os/commit/b77abef0c738de258e83b5e75931fce413815dd3))
* **hub:** config stack/adapter/MCP install-remove endpoints (meta-guarded) ([636e416](https://github.com/kouroshez/coding-os/commit/636e4167acfb115ef114ad264ab7c3c5236931db))
* **hub:** consolidate IA — Settings into Config, Memory into Workspace, slim Diagnostics ([0c6e665](https://github.com/kouroshez/coding-os/commit/0c6e66563685f2ea1d3da8f2b3ff8871a4b8292b))
* **hub:** declutter task HISTORY — commits-first default, details behind a toggle ([d2bf41b](https://github.com/kouroshez/coding-os/commit/d2bf41b2bc1b05b5a0856b2f99d53d676286925e))
* **hub:** live dispatch observability via trace tee, SSE tail route, and chat fallback ([82f308f](https://github.com/kouroshez/coding-os/commit/82f308fd5e73b2180492d3d176d46d3f1743fc8c))
* **hub:** mark installed adapters in /api/config/adapters ([c098bf8](https://github.com/kouroshez/coding-os/commit/c098bf80efed5ca257dcca176a8a8c48f1a561ee))
* **hub:** Memory tab — validation-rate headline, tier groups, lesson evidence ([341e3ee](https://github.com/kouroshez/coding-os/commit/341e3eee3ca136385d427a053c2334be11eea78e))
* **hub:** ModulesTab discloses commands/rules + inline refusal reason + dependency why (F-E) ([8bd5757](https://github.com/kouroshez/coding-os/commit/8bd5757b931f53d60dd5525e9a0df1150ea4248c))
* **hub:** move Overview into Workspace and restore the Design tab ([d7f0414](https://github.com/kouroshez/coding-os/commit/d7f041431be5c9f0c380b1fb9c7cfc788de3d4d5))
* **hub:** redesign Config tabs — installed-first stacks, grouped skills, adapter/MCP add-remove ([0c4c0fc](https://github.com/kouroshez/coding-os/commit/0c4c0fc92f829b0f8a821ef9e1211cc3f2ebda6b))
* **hub:** SettingsPage single-save flow — bottom Save flushes scheduled edits (TASK-836) ([4b1c46d](https://github.com/kouroshez/coding-os/commit/4b1c46d2c75e10bc6ac6df46daaf6b1159fb62ed))
* **hub:** show module reverse-deps + skills; pre-empt a blocked disable in Config ([ab35f7e](https://github.com/kouroshez/coding-os/commit/ab35f7e54798c340ecaa6f5b0f3ffc4133cfe6a6))
* **hub:** tag presets with provenance and clarify the composer preset choice ([4fb5ad5](https://github.com/kouroshez/coding-os/commit/4fb5ad5dd230a76907bb5c4b3f12c247e53183f6))
* **hub:** typecheck every SPA API path against the generated OpenAPI types ([84f82ea](https://github.com/kouroshez/coding-os/commit/84f82ea70177b78dd9e6b9f5618cc3a5fd3d3026))
* **learning:** derive per-task reward label from the verify ledger (v52) ([833fba5](https://github.com/kouroshez/coding-os/commit/833fba501922692d4583dd906839c3416d915809))
* **learning:** fire the validation loop for formal tasks + honest trust deflation ([300a8fd](https://github.com/kouroshez/coding-os/commit/300a8fdc3e882f31a1df032058ddd9b8c50239f4))
* **memory:** async per-session LLM enrichment of changelog observations (default-OFF) ([c63c52c](https://github.com/kouroshez/coding-os/commit/c63c52c0501db3dd44db3f14594ac38de0999ae9))
* **memory:** fidelity-gated session_summaries.learned via apply_session_facts ([a759a73](https://github.com/kouroshez/coding-os/commit/a759a73d0e35335f3fd989440967e79b045e9e50))
* **memory:** MMR diversity + column-weighted FTS5 + RRF fusion in cos_search ([7f2b484](https://github.com/kouroshez/coding-os/commit/7f2b484847f75c7cf1af9a8ad59e213cf393980b))
* **memory:** wire expires_at forward — TTL stamp at capture + decay GC of expired rows ([6198221](https://github.com/kouroshez/coding-os/commit/61982216a02f64a5f5341c41021f036e0bee52fc))
* **modules:** lite install profile + per-module hint discovery in Hub ([4f9815d](https://github.com/kouroshez/coding-os/commit/4f9815d37939382b3d723eafbdc4dab8ad396cff))
* **pr-mode:** cos pr conflicts — early-warning file overlap across agent branches ([3564a23](https://github.com/kouroshez/coding-os/commit/3564a23b0c66d4d24e4bf3c133802072d7f959ac))
* **pr:** bootstrap worktree gitignored deps + secrets so first validate works ([a2635f4](https://github.com/kouroshez/coding-os/commit/a2635f46ecfd4c74f99501f499d4f659178e4f2d))
* **pr:** cos pr triage — ranked digest of open agent PRs for the review bottleneck ([9ae239c](https://github.com/kouroshez/coding-os/commit/9ae239c3dbce28c6867c8ccc1028b797f0052b68))
* **pr:** local_autonomous rung — cos pr land merges to local integration, guard-carved ([d6cb2dc](https://github.com/kouroshez/coding-os/commit/d6cb2dc27ee2740cf4e23ecac2dfeb3d88fb19f4))
* **pr:** warn on unprotected integration branch + mark local-rung merge human-only ([fdcc42c](https://github.com/kouroshez/coding-os/commit/fdcc42c40e1664a347f84a1b4fddbfc38a25b6c8))
* **pulse:** surface last verify-suite result in the agent pulse ([63c17a8](https://github.com/kouroshez/coding-os/commit/63c17a8b950252f4eb0db2d94c7502c4af71b476))
* **repair:** budget-capped autonomous repair loop + dispatchable repairer ([84a4ef8](https://github.com/kouroshez/coding-os/commit/84a4ef88f6eecb8c6836781fec506897d5c009b3))
* **routing:** flag-gated Thompson-sampling Beta-Bernoulli model router ([05ce062](https://github.com/kouroshez/coding-os/commit/05ce0623b3d5ff2e3e330946c29c6ce253fb2fa0))
* **stack-lint:** flag a shipped sample test that verify never runs ([dbc8be0](https://github.com/kouroshez/coding-os/commit/dbc8be0448f99318d39880e6d06e5fb06ff82990))
* **templates:** add famous-stack presets mern, nuxt-fullstack, laravel-vue, go-react ([37355b0](https://github.com/kouroshez/coding-os/commit/37355b00fd9dc33cccafc13fe645532f4e2fd9a1))
* **templates:** bootable fastapi + django scaffolds (manifest, entrypoint, test, verify) ([c829604](https://github.com/kouroshez/coding-os/commit/c82960494b077a3c01a49c0bef79817e552d4f69))
* **templates:** bootable go + go-fiber scaffolds (go.mod, cmd/api entrypoint, test, verify) ([29d33d4](https://github.com/kouroshez/coding-os/commit/29d33d40a628a15e0eaa1330aabb077801772c2b))
* **templates:** bootable nextjs + react-native seeds + flat ESLint migration ([1ac6921](https://github.com/kouroshez/coding-os/commit/1ac692172ce701acb4c42d39efa520993043da61))
* **templates:** bootable wordpress php seed (composer.json + phpcs PSR-12) ([48fcbd2](https://github.com/kouroshez/coding-os/commit/48fcbd291954099631a93c699c570f4aa403ab60))
* **templates:** bump astro scaffold to v7 with the Content Layer API ([bc243bf](https://github.com/kouroshez/coding-os/commit/bc243bf5143c717c734ce39cac5f2fa9da106638))
* **templates:** language config bundle for go/rust/ruby/php/dart linters ([ac0d35a](https://github.com/kouroshez/coding-os/commit/ac0d35ad3784287d0a0a008a6b5fef1546de9681))
* **templates:** migrate angular scaffold to v22 with Vitest unit-test runner ([0d52c15](https://github.com/kouroshez/coding-os/commit/0d52c15203140d33a751c0cc2df996e680265271))
* **templates:** per-language toolchain config bundle selected by stack language ([52bc7a7](https://github.com/kouroshez/coding-os/commit/52bc7a70a190388d00cc5b95d03a2fee57d38395))
* **templates:** seed .editorconfig + base .gitignore in _base/scaffold ([bab7893](https://github.com/kouroshez/coding-os/commit/bab7893a465bb134933e2f5e20b9819151fd0bfd))
* **verify:** add test-web-ui (vitest) suite + make ui-test target ([49e8221](https://github.com/kouroshez/coding-os/commit/49e82216fb20b4ad4724e97e29e88693357d1032))


### Fixed

* **adapters:** add Sonnet 5 / Fable 5 to Claude model catalogue, bump SDK to 0.2.110 ([12608aa](https://github.com/kouroshez/coding-os/commit/12608aa0a6e011d4b97d5ee0fa2e09eed061781d))
* **adapters:** drop codex delegates pointing at removed core hooks ([5c544ae](https://github.com/kouroshez/coding-os/commit/5c544ae9d3e23bf06236ad7b99ee0fe9905d2156))
* **adapters:** pass a real UUID as the SDK session id — new CLI rejects non-UUID --session-id ([4aad3dd](https://github.com/kouroshez/coding-os/commit/4aad3dd6f511187203048c0f21a72ec9039a9564))
* **board_os:** panel-first session attribution to stop cross-panel drift ([6b48e05](https://github.com/kouroshez/coding-os/commit/6b48e05de36f24f419ea36b48101d090d93b070f))
* **board:** board-churn auto-commit fires on 'local' autonomy + Hub lists local_autonomous ([4496d3e](https://github.com/kouroshez/coding-os/commit/4496d3e6fa1887f28278be56d96ac7b8bfaae2f1))
* **board:** flag icebox zombie cards + bilingual task-mode classifier ([10634d2](https://github.com/kouroshez/coding-os/commit/10634d2dff69037c46c383549475b2e3c893aad7))
* **board:** merge duplicate frontmatter blocks in 12 task files that sync rejected ([235af22](https://github.com/kouroshez/coding-os/commit/235af229017957c48de82f9da9128af91afff8db))
* **board:** prune deleted-file task rows on full sync, cascade to child tables ([f9a709d](https://github.com/kouroshez/coding-os/commit/f9a709dd81f78ee717d7c2c321642b383168e65c))
* **board:** stop phantom NULL-reason reverts from idle sibling panels ([36932e0](https://github.com/kouroshez/coding-os/commit/36932e0328fdb9f5b9150ea74df97bd8e1245b97))
* **board:** YAML-quote frontmatter list items, map legacy fallback status to icebox+ready ([f59840c](https://github.com/kouroshez/coding-os/commit/f59840cf9a73008175bfd12ba5c3ef39a1d4c904))
* **ci:** exclude .ruff_cache from manifest + golden capture — dev-cache pollution ([85979f7](https://github.com/kouroshez/coding-os/commit/85979f7914fb640d2081774f7fad4a540c9f549e))
* **ci:** resolve 7 Linux-only full-sweep failures + unblock fresh uv resolution ([d51c753](https://github.com/kouroshez/coding-os/commit/d51c753d35b0e54be39dbc31746479b02abd1364))
* **ci:** resolve adapter-scoped hooks in registry test + drop herestring read-loop ([416148f](https://github.com/kouroshez/coding-os/commit/416148fec19167f334818046d57997c0d1937aac))
* clarify git config safety limits ([ed2d582](https://github.com/kouroshez/coding-os/commit/ed2d582f921b4cc37783440dd72b69c2bdfb1f26))
* **cli:** apply ultra-review findings to generated CI/Dockerfiles + stack-lint ([d206735](https://github.com/kouroshez/coding-os/commit/d206735eb74469daa1bcb2472430575ecc2d94ef))
* **cli:** cos init substitutes placeholders in all text files, not a 7-extension allowlist ([f1fe393](https://github.com/kouroshez/coding-os/commit/f1fe3930db05495b61e5777934eab3a43a8044b4))
* **cli:** detect nested same-language root collisions + longest-pattern boundary owner ([2716ce6](https://github.com/kouroshez/coding-os/commit/2716ce68230a9f55d3aecf8b7a22fdd78f9f7434))
* **cli:** drop shadowed graph-reindex dup, wire cos-mcp-start entry, portable trace-replay path ([8b7326b](https://github.com/kouroshez/coding-os/commit/8b7326bb1f3c11f854981977c9562be1daf22a9d))
* **cli:** ensure_gitignore tops up runtime carve-outs on an existing .gitignore ([59a5fe9](https://github.com/kouroshez/coding-os/commit/59a5fe9c9e87ae87ccaffa38e17a452e549393c9))
* **cli:** honor adapter_scope in doctor hook.coverage check ([5b7b2cc](https://github.com/kouroshez/coding-os/commit/5b7b2cc14ee3917afdefd011c2f8caf72f904538))
* **cli:** materialize wires Makefile -include only when a stack contributes targets ([2235b83](https://github.com/kouroshez/coding-os/commit/2235b835ce2f1c3ad2edbeb39462c502589bed5e))
* **cli:** renderer preserves file mode; node-express Node&gt;=21; astro doc drift ([81d5434](https://github.com/kouroshez/coding-os/commit/81d5434bf63ad67cf6d895234ad5feb1ac2b9446))
* **cli:** stream init progress to stderr in json mode so create phases advance ([04ff999](https://github.com/kouroshez/coding-os/commit/04ff99927ed50d8d825fc594a833b5738023b4d7))
* **codex:** preserve runtime identity across Hub and hooks ([12a8bb6](https://github.com/kouroshez/coding-os/commit/12a8bb6590bdfdf013f0c77757cacf6e0bcc3fe5))
* **codex:** wire warn-diff-size into codex pretool dispatch + kernel module ([0d1319c](https://github.com/kouroshez/coding-os/commit/0d1319c3f541ca3ced890fd648ae422a63b8b30c))
* **cognition:** drop repairer's spurious canonical_order; align onboarder registry pin ([f6c1b1b](https://github.com/kouroshez/coding-os/commit/f6c1b1bbf36ef3cbbddfdb376cccaff891c4900c))
* **core:** anatomy lessons require a recorded remedy; harvest skips headers and frontmatter ([023b91f](https://github.com/kouroshez/coding-os/commit/023b91fa23b5a53bad9156b712656273e0e0829e))
* **core:** attribute unattended board maintenance to a system actor, not the human operator ([aa88cb4](https://github.com/kouroshez/coding-os/commit/aa88cb41e143700f9c3033bc7ca27a17088074ce))
* **core:** cos_search recall correctness — read-only, semantic filters, FTS5 escaping ([435bc5a](https://github.com/kouroshez/coding-os/commit/435bc5a7d0476ad2fe4d81f4eb8d2db3aab0efd2))
* **core:** drop hardcoded claude-opus-4-8 literals that broke the anthropic guard suite ([0ba07f2](https://github.com/kouroshez/coding-os/commit/0ba07f272ed652311bd7a5ddb32b5a0bec8e47ea))
* **core:** full graph stub list, project-root doc-header guard, drop dead experiment script ([a5a2111](https://github.com/kouroshez/coding-os/commit/a5a2111eeed7bfe38fb4260e511d8d7d7dae5aa5))
* **core:** gate parallel dispatch on projected cost so an N-way fan-out cannot overrun the cap ([15b0d12](https://github.com/kouroshez/coding-os/commit/15b0d122ffb18f1430d2893487585718e7e3f99f))
* **core:** honor bound project scope over $COS_DB_PATH in resolve_db_path ([16b863f](https://github.com/kouroshez/coding-os/commit/16b863f3fecd9d340815fae263cb6b3cd7643cf6))
* **core:** let the distiller use the adapter turn default; filter tool-fumble noise from lessons ([7caf198](https://github.com/kouroshez/coding-os/commit/7caf19878b641cc6a40b353de193b51970ceb168))
* **core:** memory lifecycle safety — fresh breakthrough survival + trust_tier decay guard ([7fca22b](https://github.com/kouroshez/coding-os/commit/7fca22b738cc6bd35cb6956377e5737e1c1114c6))
* **core:** missing DB rows no longer block the nightly board-drift auto-commit ([de8fb34](https://github.com/kouroshez/coding-os/commit/de8fb34bde9d2b911870d60c013b8a1d50f8831a))
* **core:** outcomes/metrics loop — dedup outcome_history + add time_to_solution metric ([3f657b3](https://github.com/kouroshez/coding-os/commit/3f657b3794756c9ac602eac2e851da8ea90090c9))
* **core:** own 3 delta hooks + fix profile assertion; add tool-owner guard + module verify-suite ([ef5d46f](https://github.com/kouroshez/coding-os/commit/ef5d46f2d5a7ea4f2958dcadfa4b0eff76c2a196))
* **core:** panel-scoped gate resolution in session_enrich ([a3170da](https://github.com/kouroshez/coding-os/commit/a3170daecd8c370b30a0e60213498e236cb743c4))
* **core:** raise board-drift commit timeout to 600s for large staged sets ([f0f65a3](https://github.com/kouroshez/coding-os/commit/f0f65a3e320506dd160da658aee4cbac0803ddcc))
* **core:** refuse $HOME as a project root so no phantom DB is minted in the hub state dir ([b6ca44a](https://github.com/kouroshez/coding-os/commit/b6ca44af8719f7561f178c331b43ffc39967ceca))
* detect unmanaged hub listeners ([e8e157e](https://github.com/kouroshez/coding-os/commit/e8e157e3f551615c6ee32c2ff5c6c3ee08ff5535))
* enforce protected branch patterns ([ee3a85f](https://github.com/kouroshez/coding-os/commit/ee3a85f6238e4c5238ed899a4be1a3c80ff6543f))
* **error-sweep:** classify hook BLOCKs as policy via log_events.event_class ([d944209](https://github.com/kouroshez/coding-os/commit/d944209578e389b4c39142dd876fca9e86633fdc))
* **fastapi:** async-first sample endpoint + test, declare pytest-asyncio ([4a1ddb1](https://github.com/kouroshez/coding-os/commit/4a1ddb1576c62ef836569a6c132bf1451bf5ec11))
* **governance:** put comment-provenance ban in always-on Rule 12 + de-contradict TODO hook ([7971e51](https://github.com/kouroshez/coding-os/commit/7971e51a502e73f508dba8f558967e698c693b23))
* **graph:** declare networkx as base dep so the Communities view populates ([34b5e9a](https://github.com/kouroshez/coding-os/commit/34b5e9a2688095b3bff1676e96d796337673c340))
* **graph:** honest references count, impact visit_limit + freshness, dead_code FP (cluster 3) ([742d9ef](https://github.com/kouroshez/coding-os/commit/742d9efbc3d8542759ccac663737a3665eed84a0))
* **graph:** map live extractor ids to provenance, cover edges in export cache signature ([ae5b34b](https://github.com/kouroshez/coding-os/commit/ae5b34b07e7c1539d0c131278244dcde185ce691))
* **graph:** MCP-written freshness-bound graph-gate markers (cluster 1) ([8f32678](https://github.com/kouroshez/coding-os/commit/8f32678691602826764f456eae686c17ceb615ce))
* **graph:** sweep folder-spine + phantom residue on full graph-reindex reconcile ([badce59](https://github.com/kouroshez/coding-os/commit/badce59a0d6d0a6f4c5ec609359dfe20ca113dcc))
* **graph:** type-only TS imports emit imports_type, not a runtime cycle edge ([fa38916](https://github.com/kouroshez/coding-os/commit/fa3891645ddce9f2fedfbb14257a8bff990de907))
* **hooks:** block-protected-files guards src/core skills+rules source, not just renders ([142c321](https://github.com/kouroshez/coding-os/commit/142c32179236ab71fa63c8e17c77dfc405197a93))
* **hooks:** block-secrets blocks all git-hook-skip bypasses (-n, path/cd/env, core.hooksPath) ([894709d](https://github.com/kouroshez/coding-os/commit/894709d1c5d4145108440e5fd3b754f32812802d))
* **hooks:** branch-guard trunk blocks force-rewrite of main + update-ref (pr-mode parity) ([c329c5e](https://github.com/kouroshez/coding-os/commit/c329c5e6e58da60595160bde77feb2d11b41db5f))
* **hooks:** close 6 code-review bypasses/FPs in branch-guard + block-secrets + pr-cleanup (TASK-565) ([ed21433](https://github.com/kouroshez/coding-os/commit/ed2143397fa8787d7ccba769af48141520bcb375))
* **hooks:** close git long-option-abbreviation bypasses in 3 client-side guards ([f0934a7](https://github.com/kouroshez/coding-os/commit/f0934a7a0d177d1d79c8866405d3c97107d018b5))
* **hooks:** close git-safety bypasses F1-F5 via shared shlex tokenizer ([b0792a5](https://github.com/kouroshez/coding-os/commit/b0792a5bc0cb6f9a78ffee1ab53e890fae9a7276))
* **hooks:** close indirection, settings-write & pr-mode update-ref HEAD git-guard bypasses ([236f8ce](https://github.com/kouroshez/coding-os/commit/236f8ce912187947ac4c3b2fb81ccfbe9c1578fb))
* **hooks:** close separator/grouping bypass of git-verify gate + order-independent force-push ([2679f5b](https://github.com/kouroshez/coding-os/commit/2679f5b045e6314e78d62fbab5c2037489277924))
* **hooks:** context-budget marker no longer reports stale pre-compact ctx after /compact ([cf20bcc](https://github.com/kouroshez/coding-os/commit/cf20bccecf291dd155fa1d7c0a911f8240623484))
* **hooks:** context-budget marker no longer reports stale pre-compact ctx after /compact ([1022a4a](https://github.com/kouroshez/coding-os/commit/1022a4abe2d8edd6a7eaf4f244671502db1fce60))
* **hooks:** data-driven graph-explorer gate in enforce-skill (cluster 2) ([50bca95](https://github.com/kouroshez/coding-os/commit/50bca959de44beb8625b1a2f60fac845d4b0e12f))
* **hooks:** defer heredoc/command-substitution commit -m values instead of mis-validating them ([7c573f1](https://github.com/kouroshez/coding-os/commit/7c573f13456ef613bb4984169d46d96097cc8a96))
* **hooks:** drop dead TodoWrite matcher from track-discovery, clarify Work-Log-vs-todo policy ([e9b70b7](https://github.com/kouroshez/coding-os/commit/e9b70b7f64fb9fdb6a36efb10891879a41878ccb))
* **hooks:** re-arm abandoned-task warning on task-state-change ([50f41d5](https://github.com/kouroshez/coding-os/commit/50f41d50ad892f5a97f088ca054dd4adc49be762))
* **hooks:** surface git_settings fail-open downgrades + jq↔python parity test ([49be78a](https://github.com/kouroshez/coding-os/commit/49be78abf6ce13bd70daae18e5cae801247c38dc))
* **hooks:** surface state-misroute in the per-turn banner ([8704d8f](https://github.com/kouroshez/coding-os/commit/8704d8f8a6a620e414bb791042c3ef02096dd8fe))
* **hooks:** test-governor lock uses owner-agent pid + release leg, not host-global pgrep ([a41227f](https://github.com/kouroshez/coding-os/commit/a41227fe2954d15c23166e609127ee541831938f))
* **hub-ui:** confirm pr-mode enable + meta hard-block, always-probe, agent-only note ([08c658a](https://github.com/kouroshez/coding-os/commit/08c658a2668333551a22804986acd42a1f6dd2ad))
* **hub-ui:** read producer response shapes, send CSRF on mutations, re-scope live logs ([25cc454](https://github.com/kouroshez/coding-os/commit/25cc4548006c575920568a6b34e9d25899e9af33))
* **hub:** a11y sweep — WAI-ARIA tablists/listbox + keyboard-operable rows/cards (TASK-835) ([6212163](https://github.com/kouroshez/coding-os/commit/6212163329407b48e5fbb7943846645ac70de6ae))
* **hub:** align Observability/CommandPalette/trace consumers to producer field names ([3bae64f](https://github.com/kouroshez/coding-os/commit/3bae64f7ecef2988841e7d8593ed37def8f7fe05))
* **hub:** allow config mutations on coding-os; mark only active skills on; kernel badge nowrap ([b973437](https://github.com/kouroshez/coding-os/commit/b9734377b529d017ad0cb2bf6332185174c5ffb9))
* **hub:** bound trace replay, presence allow-list, patterns envelope (TASK-833) ([0ce795d](https://github.com/kouroshez/coding-os/commit/0ce795da41a9aabc31c763043e1d37b442f2c031))
* **hub:** close module sets over dependents and let the onboarding marker expire ([b7df636](https://github.com/kouroshez/coding-os/commit/b7df636905f097678909dfbbc5ffacc4b3b297a1))
* **hub:** Config→Git highlights the active preset, not the Recommended badge ([1709204](https://github.com/kouroshez/coding-os/commit/170920414b4a30ba3a158e6451282859f4d59a28))
* **hub:** correct SupportFooter repo handle (kouroshez) + drop 404 payment placeholders (TASK-836) ([c9e52ef](https://github.com/kouroshez/coding-os/commit/c9e52ef15433091ff590d9f1c8aa4fceacf44019))
* **hub:** data-drive RolesPage agent picker + render single-integer model ids ([46424ab](https://github.com/kouroshez/coding-os/commit/46424ab1dcf9eecb06ba310bdfa8a682fa6d6e88))
* **hub:** harden /api/sessions payload + bound search sys.path & graph export (TASK-833) ([43c456a](https://github.com/kouroshez/coding-os/commit/43c456a58dbdce42076ab32895050b5ecaea6411))
* **hub:** honest telemetry + working Activity bell + Search redesign ([1523792](https://github.com/kouroshez/coding-os/commit/15237925fa6a292ec2ef836f9c3cee904f7323e9))
* **hub:** honor per-request project scope over ambient env in Hub routes ([83a9729](https://github.com/kouroshez/coding-os/commit/83a97294e1c8208ec520a6185b21969d7fb40b53))
* **hub:** InfoTip a11y (aria-describedby + Esc-dismiss); drop orphaned read-only comment ([144fcf0](https://github.com/kouroshez/coding-os/commit/144fcf0a89328bdea7dd098a5a03cf0cbe417ac4))
* **hub:** isolate scheduled run-now, honor cron hour, scope client logs (TASK-834) ([c30d648](https://github.com/kouroshez/coding-os/commit/c30d6488f64a3b74337639874ce364e61aa47491))
* **hub:** keep board toolbar and zoom controls clear of the stream/legend/tweaks panels ([ca567ef](https://github.com/kouroshez/coding-os/commit/ca567ef117224dd400e89af8799859f84b4e1b97))
* **hub:** keyboard-operable switch toggles + WAI-ARIA tablist nav (TASK-835) ([8dfe962](https://github.com/kouroshez/coding-os/commit/8dfe962da3617d59e181cd80a31936276565074d))
* **hub:** make Composer module chips authoritative and land users in the new project ([48b0121](https://github.com/kouroshez/coding-os/commit/48b012155fea6d19223c40c952f15a54e95b60db))
* **hub:** make HealthAlarmBar link scope-aware and reconnect LiveStatus SSE on project switch ([ece7d9a](https://github.com/kouroshez/coding-os/commit/ece7d9ac63b90c64d7509553d738e63d3d46ee33))
* **hub:** plain-language module refusal string + surface toggle cascade notes ([de28c5b](https://github.com/kouroshez/coding-os/commit/de28c5bc4701ae7eb681a04c06efcfa7a1758ade))
* **hub:** preserve task Work Log on board edit; focus deep-linked task; trim dead bell events ([f86404c](https://github.com/kouroshez/coding-os/commit/f86404cb6d448f80ff42f48784c1ffb07df6d619))
* **hub:** re-open the Composer when a create job is still running after a reload ([b9e2415](https://github.com/kouroshez/coding-os/commit/b9e24159110eaf631294f058f385aa67e961232c))
* **hub:** real per-session ctx badges for every adapter ([1d3e0bf](https://github.com/kouroshez/coding-os/commit/1d3e0bf6216ff10065a830d17eed3d1c3ebe3d64))
* **hub:** review fixes for config mutations — cos JSON parse, argv guard, cwd shadow ([1012152](https://github.com/kouroshez/coding-os/commit/1012152d61bd00e80a74fd1e2e7e5d32e3ef3157))
* **hub:** scope Config→Git settings per-project + preserve unknown sections + atomic write ([0a1c48c](https://github.com/kouroshez/coding-os/commit/0a1c48ce7ea4bc352fe4f6bdede38ccb39fb74f9))
* **hub:** stop Config→Git leaking meta-repo framing to consumers; fix NUL-byte separator ([ee02785](https://github.com/kouroshez/coding-os/commit/ee027857a77dcd4b7c2b9ae824388444e01c36ae))
* **hub:** stop the board "+ more" button re-fetching an exhausted column page ([641b0ba](https://github.com/kouroshez/coding-os/commit/641b0ba3fdd46ce9f26a8c6537ae5f9da2f96a70))
* **hub:** surface fetch failures on Diagnostics Overview and the Roles panel ([f65b5fd](https://github.com/kouroshez/coding-os/commit/f65b5fdbe22a5bdd68c60a1d19d26c743efc2d14))
* **learning:** emit enum-valid domain header on filed narratives ([c58ff38](https://github.com/kouroshez/coding-os/commit/c58ff385c6d6e96c6eaf735e741db16a1fd59a34))
* **learning:** link filed narratives to the real slugged task file ([cca0db4](https://github.com/kouroshez/coding-os/commit/cca0db43e2877861d996e00c49bb5da3cba87dee))
* **learning:** mine anatomy lessons from remedy-less backtracks via canonical remedies ([b3603bf](https://github.com/kouroshez/coding-os/commit/b3603bf3fa7829481eac64b4f540b2b6887ca09e))
* load Codex transcripts in Hub chat ([ba5b320](https://github.com/kouroshez/coding-os/commit/ba5b320d562d36e6dd42f73f99d20c677f512762))
* **memory:** drain embedding-outbox under rag interpreter + BGE-M3 similarity floor ([641a28a](https://github.com/kouroshez/coding-os/commit/641a28a8dc24d151745c08b98a877320d816ad6b))
* **memory:** hide mechanical capture rows as changelog + session-wide write-dedup ([be361e0](https://github.com/kouroshez/coding-os/commit/be361e0afb99849a6e7ad7b33bd44e482cce5aba))
* **memory:** recalibrate BGE-M3 memory floor 0.55-&gt;0.45 to restore synonym recall ([8f4b1a6](https://github.com/kouroshez/coding-os/commit/8f4b1a6ad3fb1e3e5ec328c4ea00d88aba433327))
* **memory:** relabel MEMORY.md trusted-lessons badge validated→seen ([8a85d69](https://github.com/kouroshez/coding-os/commit/8a85d69cc412de838f330863522d5817baccd738))
* **memory:** split conflated times_validated into times_seen vs times_validated (v49) ([eae440c](https://github.com/kouroshez/coding-os/commit/eae440c4b83439540ef52a52bd2be2041e20e6ea))
* migrate Codex hooks feature flag ([214128d](https://github.com/kouroshez/coding-os/commit/214128d9b5eafb9716127c3fcc09882f87dce116))
* **nightly:** reconcile orphan doc chunks + run memory_gc; column-guard gc ([625a14a](https://github.com/kouroshez/coding-os/commit/625a14a9baf960c31c79923a568a126acf7db94e))
* **node-express:** exclude test files from pre-install tsc typecheck ([d7ebfa4](https://github.com/kouroshez/coding-os/commit/d7ebfa462fed266f671452b4416addf113c2e41b))
* **onboarding:** keep readiness on one signal and stop json mode emitting prose ([b729f92](https://github.com/kouroshez/coding-os/commit/b729f9241cd1ee9ad39c2987ef8472f352da6880))
* **pr-mode,hooks:** preserve unpushed work on cleanup; anchor session-end advisory (H/J/N) ([f811816](https://github.com/kouroshez/coding-os/commit/f811816faedd476181eb90aab3210cf99a9559eb))
* **pr-mode:** cos pr cleanup preserves drifted/peer uncommitted work before destroy ([7cfb7de](https://github.com/kouroshez/coding-os/commit/7cfb7de879bc1bb0417fc3ae80d256d5eb330a45))
* **pr-mode:** driver STOP-on-green is signal-derivable via passing-unarmed (D5) ([e578778](https://github.com/kouroshez/coding-os/commit/e578778ca17fa2bf3eb24259784d6639057c5a9b))
* **pr-mode:** harden branch-guard double-prefix, gh-api cwd, reaper preserve (D1/D4/D2) ([5f65cf1](https://github.com/kouroshez/coding-os/commit/5f65cf19e5e412781889293ded74877b962f31a0))
* **pr-mode:** route misrouted worktree state to a per-worktree quarantine off the hub ([fe31593](https://github.com/kouroshez/coding-os/commit/fe315933d239abf3facccd9e3a525c1f88f21ed5))
* **pr:** distinguish merge-queue queued/ejected from pending in ci rollup ([9b4f407](https://github.com/kouroshez/coding-os/commit/9b4f407112cbeeea945abe61070c198875657a7d))
* **pr:** harden owner-stamp liveness — refresh on re-open, parse pid past a quoted host ([8c43b75](https://github.com/kouroshez/coding-os/commit/8c43b750576719d4f63e117dfb37d24f39fa0e37))
* **pr:** reaper skips a live-but-presence-less worktree via the lock-owner pid ([371ed93](https://github.com/kouroshez/coding-os/commit/371ed93306c301c3c0e1590a35b73a56e03b09ca))
* **pr:** surface review-required so auto_merge does not silently deadlock on reviews ([c32a5f7](https://github.com/kouroshez/coding-os/commit/c32a5f746d82b7e7be604007e3a178bd477de333))
* **pr:** validate autonomy_level at consumption + escalate auto-merge deadlock ([d9c47e2](https://github.com/kouroshez/coding-os/commit/d9c47e24e871065fc94c87c10bcda34147196160))
* **review:** apply code-review findings from the 9-task backlog (bugs + doc-drift) ([74d4394](https://github.com/kouroshez/coding-os/commit/74d43944107e4973e802d3b38ca3e611d170637e))
* **review:** apply ultra-code-review findings to the TASK-633..642 backlog ([76ea6f6](https://github.com/kouroshez/coding-os/commit/76ea6f63d8c74fcd48c5509334d27ac0347621d8))
* **review:** correct 6 bugs introduced by the code-review fix batch ([1ba0d7f](https://github.com/kouroshez/coding-os/commit/1ba0d7f356ea352bf88f1f4bcdeaa70b34f18031))
* **review:** RED test + test-modules coverage + regex/UI guards from max-effort review ([daace0b](https://github.com/kouroshez/coding-os/commit/daace0b3e8d7e7d52b8626959f8c0b2a72c572fa))
* **review:** relocate $HOME DB guard to init_db; board sends full body to keep Work Log ([955678c](https://github.com/kouroshez/coding-os/commit/955678c4ed50f3e3e4a424a7fe0a51296f13a83a))
* **review:** restore resolve_db_path raise as the complete $HOME guard; swap fresh Work Log on edit ([cee1116](https://github.com/kouroshez/coding-os/commit/cee1116c82e1ff4284322e26b7b501730b96352d))
* **scheduled:** nightly.py runs as a direct script — bootstrap src + src/core on sys.path ([5d3ec2a](https://github.com/kouroshez/coding-os/commit/5d3ec2a4ba6151165d982d8d8b55b72ddcc733c7))
* **templates:** astro problem.ts emits the canonical error envelope, not RFC 9457 ([8ae1f46](https://github.com/kouroshez/coding-os/commit/8ae1f46f6c8c0778c837121fc2ccf1e7b92ed6d2))
* **templates:** astro sample test passes astro check; pin Node&gt;=20 for global crypto ([2f25745](https://github.com/kouroshez/coding-os/commit/2f25745211cd3ab2eff2bf4bf22e7ac92dc9b564))
* **templates:** complete go-fiber v3 migration across docs, skill, rules, boundary ([635662b](https://github.com/kouroshez/coding-os/commit/635662b3e67d1abe155225841fc546b3dbe27165))
* **templates:** conform nestjs error filter and docs to the error-format.md envelope ([ea8efd8](https://github.com/kouroshez/coding-os/commit/ea8efd8b31bd9b2bc4430c26df0013528b162fab))
* **templates:** gate every task-system instruction in AGENTS.md fragments on modules.tasks ([04ff621](https://github.com/kouroshez/coding-os/commit/04ff621a380c4f5bd2fa65d5cebd60f508b38e9f))
* **templates:** honest verify + day-one sample tests for 5 stacks ([7d5cc3c](https://github.com/kouroshez/coding-os/commit/7d5cc3cd3ef63bd8ffaff65d4246f239e14c7e9b))
* **templates:** node-express verify command drops the dead npx-eslint prefix ([e2eaae3](https://github.com/kouroshez/coding-os/commit/e2eaae361edfad2d2451d3c316164cb6e594ff17))
* **templates:** relocate wordpress skill to its stack overlay (stop over-shipping) ([4c6b6e0](https://github.com/kouroshez/coding-os/commit/4c6b6e0d4fc5cbfcd3cb293f149c6fd6a6d651b4))
* **templates:** remove go/go-fiber/svelte shipped-artifact drift ([18667a1](https://github.com/kouroshez/coding-os/commit/18667a13a524b847ebcd923877f0b5470de11dd4))
* **templates:** repair 4 shipped hard-breaks (dangling rules, go-fiber v3, mvnw, astro content-seo) ([3854a0a](https://github.com/kouroshez/coding-os/commit/3854a0a71290da6244b5b30bff73438ae06cfb2c))
* **templates:** ship angular accessibility doc for the playbook's a11y link ([76a8931](https://github.com/kouroshez/coding-os/commit/76a8931ed33837d184910944b9e16c5eade69aee))
* **templates:** ship aspnet-core xUnit test project for green dotnet test on init ([b5481aa](https://github.com/kouroshez/coding-os/commit/b5481aa3e7643294aceaa6a1d2f88f868acff29e))
* **templates:** ship go-fiber go.sum so go vet/test pass on a fresh init ([91e5d25](https://github.com/kouroshez/coding-os/commit/91e5d256a6b8838791cb0d0debeb1ba63d2ee3c0))
* **templates:** spring-boot scaffold google-java-format + bind spotless to verify ([9cfdfb8](https://github.com/kouroshez/coding-os/commit/9cfdfb880bae277d8b3b4276cbe72c42a4c33d14))
* **templates:** svelte vite.config import + vue-nuxt vitest/vite major skew ([ee42c5f](https://github.com/kouroshez/coding-os/commit/ee42c5fe3dc8a0b0a853197aa48d3783cc38713a))
* **templates:** sync nextjs/wordpress verify substitutions + revert day-one-red changes ([37a7783](https://github.com/kouroshez/coding-os/commit/37a7783b6dbcb1b02e1991b2bfae23218340995d))
* **templates:** wire cross-adapter Channel-2 memory-read pointer into AGENTS.md ([90284bd](https://github.com/kouroshez/coding-os/commit/90284bd5e3d4eb44dfbd3cc6a2fc083190fd526e))
* **test:** -S in nightly smoke test so the editable finder can't mask a broken bootstrap ([5fcf70e](https://github.com/kouroshez/coding-os/commit/5fcf70e75e3728e5c17dbb82ab655bc74b0ffbea))
* **thinking_os:** atomic observation dedup via partial UNIQUE index (migration v51) ([dcf15b3](https://github.com/kouroshez/coding-os/commit/dcf15b3141676ff6a6229b6152007fe26ba20721))
* **thinking_os:** close the learn-validate loop on the MCP completion path ([5378bc9](https://github.com/kouroshez/coding-os/commit/5378bc95d16dc01e8bde52a608bc75a49cf6b840))
* **thinking_os:** session_summary bootstraps src/ so it runs as a file ([90780f1](https://github.com/kouroshez/coding-os/commit/90780f19e6aed3fdaa9be87663ca0a24990f0584))
* **web:** attribute unowned panel move/reposition to the human actor ([8c70fb1](https://github.com/kouroshez/coding-os/commit/8c70fb1dde37a5073af79e408e821aa59216c748))


### Performance

* **core:** guard jit-nudge mkdir behind a dir-exists check ([e4ab25d](https://github.com/kouroshez/coding-os/commit/e4ab25d264d8b78f3866d60afd7ef108e6906298))
* **pr:** reaper sweep lists worktrees once (O(N)) and rejects foreign-host owners ([cc31900](https://github.com/kouroshez/coding-os/commit/cc31900e2f10761bef0e07afc39b030875279425))
* **tests:** class-scoped scaffold for TestInit + TestClaudeAdapter (cos-init once per class) ([3f22dab](https://github.com/kouroshez/coding-os/commit/3f22dab9364600c0c08de1e197e8da307b647173))


### Changed

* **board:** self-documenting names over comments in board_coherence ([55974f8](https://github.com/kouroshez/coding-os/commit/55974f893c511e69b441ec914f3e21bcf4373462))
* **core:** compress git-workflow, test-discipline, transparency-banner rules 42 percent ([dce452b](https://github.com/kouroshez/coding-os/commit/dce452b6e27cf34fca22072456e79cedbf74fc14))
* **core:** disjoin graph_query/graph_search + honest kernel always-on tool floor ([0d12e76](https://github.com/kouroshez/coding-os/commit/0d12e762a053cf17e30a774ae7f5788531c7b471))
* **core:** drop dead completion_gap read-paths + cos_learn_feedback; measured [Memory] pulse ([5192ef9](https://github.com/kouroshez/coding-os/commit/5192ef970c4f023407e7153da4a0972abe6397be))
* **golden:** single SECTIONS SSOT module for capture + parity test ([bf4ff33](https://github.com/kouroshez/coding-os/commit/bf4ff33605efab628d71a9b3fe821ce80b8f5215))
* **hooks:** behavior-parity harness + delete transitional warn-template-drift hook ([d82ffdc](https://github.com/kouroshez/coding-os/commit/d82ffdccac7e05c500632ece77d3dc2c46d7ba5e))
* **hooks:** consolidate branch_guard onto shared tokenizer + fail-closed test ([0fb3de0](https://github.com/kouroshez/coding-os/commit/0fb3de0e1c491e67145c55f4749d7b91489aacaa))
* **hooks:** merge shell reindex+prune into one ordered reconciler (cluster 4) ([1eb8041](https://github.com/kouroshez/coding-os/commit/1eb80414f3efb4937a75cdd19a1199bf18fd4b5a))
* **hub:** decompose ChatView (806L) into chat-turns + chat-turn-views (TASK-836) ([f631c23](https://github.com/kouroshez/coding-os/commit/f631c232ec431adf48fb2783693b23a89e930ae9))
* **hub:** decompose ConfigPage (1855L) into features/config modules (TASK-836) ([37b8f79](https://github.com/kouroshez/coding-os/commit/37b8f79c8f374ed827ca6e18ece4d92c177a40a9))
* **hub:** derive the scheduled-endpoint payload types from the OpenAPI schema ([d055f4f](https://github.com/kouroshez/coding-os/commit/d055f4fdde811add3a8e24257cd9639c4e570505))
* **hub:** extract board modals/badges/panels from CosBoardPage (TASK-836) ([379bb3f](https://github.com/kouroshez/coding-os/commit/379bb3f7fbe327f8ea7b5bb2ac65d9d65dbecb59))
* **hub:** extract board-shared (types/constants/helpers/context) from CosBoardPage (TASK-836) ([e704ee2](https://github.com/kouroshez/coding-os/commit/e704ee232c73fc7ce51fb19c7c686987da0a7e3d))
* **hub:** extract git-tab-data (types/presets/tips) from GitTab (TASK-836) ([77da2d3](https://github.com/kouroshez/coding-os/commit/77da2d381d0a9be940e52df041a3b256935b18b2))
* **hub:** extract TaskDetailDrawer + history into task-detail from CosBoardPage (TASK-836) ([e04b50d](https://github.com/kouroshez/coding-os/commit/e04b50d91f0e739cb44e7a5d5fb0f474a426ded0))
* **hub:** extract TaskStickyCard/SwimlaneLabel + TopBar from CosBoardPage (TASK-836) ([f00ded8](https://github.com/kouroshez/coding-os/commit/f00ded827e229120236bf37983f8bce0dee594dd))
* **hub:** extract the stream-event and trace-timeline models from their views ([094448c](https://github.com/kouroshez/coding-os/commit/094448cde6de91ffc5fac704e1e72176edcee00d))
* **hub:** route MemoryPage/DoctorPage through api-client (TASK-836) ([489baf2](https://github.com/kouroshez/coding-os/commit/489baf25e9e46d492cea25d0620ce5af1509e6d6))
* **hub:** split board-modals into 4 modules all &lt;400 (TASK-836) ([6f6956c](https://github.com/kouroshez/coding-os/commit/6f6956c5a37b1f5e5156b99df67c9d98452c5f2a))
* **hub:** split board-panels into 4 panel modules all &lt;400 (TASK-836) ([8be4f2e](https://github.com/kouroshez/coding-os/commit/8be4f2ecfe6e214b793ca0c88ac9b214c0d0fa84))
* **hub:** split CosBoardPage into data/view/dnd hooks + grid — main 928-&gt;233 ([4b1f82c](https://github.com/kouroshez/coding-os/commit/4b1f82cdb5f9b7c8b03fa6b460a61c7ec5fadbef))
* **hub:** split task-detail drawer + GitTab so every module is under 400 lines ([5a74c51](https://github.com/kouroshez/coding-os/commit/5a74c51038bd9543684b3dcbe553c3d35ad051ba))
* **hub:** split task-detail into drawer + history + edit-form (TASK-836) ([4be988d](https://github.com/kouroshez/coding-os/commit/4be988d280864b4727809841342ab3d575a3f627))
* **thinking_os:** drop dead record_review + auto-record memory-check on cos_search ([78b6176](https://github.com/kouroshez/coding-os/commit/78b6176d776035eeaf986b28cf21978d958729e8))


### Documentation

* **adapters:** define current Codex capability and SDK contract ([3aca2b2](https://github.com/kouroshez/coding-os/commit/3aca2b2798ef7df61a52f02a221f6079ec1729f1))
* **adapters:** state the enforced P8 boundary and sanctioned lazy-import carve-out ([fc54993](https://github.com/kouroshez/coding-os/commit/fc54993328e354b92315b52bb6b9b8b282790be3))
* **adr:** ADR-0014 unified graph-gate + graph-first-enforcement epic tasks ([eb47932](https://github.com/kouroshez/coding-os/commit/eb47932c6b5083db15ffff9b2ddcf4f469b9fea6))
* **adr:** kernel scope boundaries (ADR-0015) + dispatch-deferral partially revived ([525c258](https://github.com/kouroshez/coding-os/commit/525c25841af551455b75879c50d277784120918a))
* **adr:** record graph-first-enforcement landed C1-C5; scope C6 deferral ([ec6e02a](https://github.com/kouroshez/coding-os/commit/ec6e02ae2e906c7c32531116fc35b7a8ddfa2c24))
* align public-facing docs with current reality before first release ([0e64f46](https://github.com/kouroshez/coding-os/commit/0e64f463a9a085ddd418f6a37635f03866cef2db))
* **api:** regenerate openapi.json — spec drifted from live routes ([d97eee5](https://github.com/kouroshez/coding-os/commit/d97eee55ed8a611df5f5d50c12341bf37d80251c))
* **architecture:** complete raptor lens — density, operational cost, worked case study ([e0dc8f8](https://github.com/kouroshez/coding-os/commit/e0dc8f8217bd91cf54609356f3a85e2f874fc23d))
* **core:** align dispatcher contract with current Codex runtimes ([e3f6d5b](https://github.com/kouroshez/coding-os/commit/e3f6d5bc0b0de62e32c9a76fa3c257e876f6553a))
* **engineering:** July 2026 modularity re-audit + variability-completion backlog ([1e1d849](https://github.com/kouroshez/coding-os/commit/1e1d84917de0b1fade145cfac9663a849c882972))
* **engineering:** register derived-store coherence audit in the index ([4db6472](https://github.com/kouroshez/coding-os/commit/4db64723dc7954d9bc30739ed3ab51d64b0f62d5))
* fix onboarding clone URLs and stale governance references ([7487fa7](https://github.com/kouroshez/coding-os/commit/7487fa724f22633918ec40bf54e68fcc9a36c9f6))
* **governance:** add Critical Rule 26 — verify by executing, not by reading ([153b5ec](https://github.com/kouroshez/coding-os/commit/153b5ec725190f8dc4c11bf4de8e33ebd58b5f88))
* **governance:** add product vision + raptor consolidation lens as SSOT docs ([4b5b8b4](https://github.com/kouroshez/coding-os/commit/4b5b8b41b5561b3c60559b7197148b06009be25c))
* **hub:** tick-by-tick pre-release audit report for the Hub UI ([4b5b00b](https://github.com/kouroshez/coding-os/commit/4b5b00bfa6161f9223b7732cb63ddb9233a5c9fc))
* **index:** commit stale auto-index regen for adapters + engineering ([6f81c8f](https://github.com/kouroshez/coding-os/commit/6f81c8f6f53d1a6381cc9999789f55b4034721f6))
* **index:** list pr-mode-ci-economics playbook in the auto-index (TASK-619) ([47615ab](https://github.com/kouroshez/coding-os/commit/47615ab20488c361159fd14bcec4862f509d93d9))
* **index:** re-sort engineering index for the modularity-audit updated date ([48ed52a](https://github.com/kouroshez/coding-os/commit/48ed52a96053408e4b0d557fd0742bb921e1df03))
* **memory:** mark QW-3 shipped as detector, not column (SSOT) ([be697a6](https://github.com/kouroshez/coding-os/commit/be697a6522125dcb2ae1a4398c1cc045e90bae04))
* **memory:** persist icebox-parking structural-failure finding ([288de5f](https://github.com/kouroshez/coding-os/commit/288de5fb85e2195f11858a8ce185afbe0100df7c))
* **memory:** reconcile memory.md + retro.md with the shipped memory/metrics tools ([79f4e27](https://github.com/kouroshez/coding-os/commit/79f4e270000deff6224439a091fc893fe1192331))
* **modularity:** record pass-7 audit + inline the tasks-&gt;docs rationale ([620a0db](https://github.com/kouroshez/coding-os/commit/620a0db06157c20fd87ae4fb9dedec549858f8b5))
* **onboarding:** document the panel-first install path and the module/profile axis ([79a5026](https://github.com/kouroshez/coding-os/commit/79a502612ea215d13b9026ad2db0c37ccc514512))
* **playbook:** add multi-agent git layered-defense model + 11 real-world use-case matrix ([0893477](https://github.com/kouroshez/coding-os/commit/089347713471b198e0a0373c143fbfaa3bed2654))
* **pr-mode:** document agent-only enforcement boundary + settings durability ([7b8d9d8](https://github.com/kouroshez/coding-os/commit/7b8d9d8606a753572bd99ba8c8ad40a5783d4045))
* **pr:** pr-mode CI economics — fast-gate/full-suite split + reference workflow ([c41e84d](https://github.com/kouroshez/coding-os/commit/c41e84d45c9b2f892b830afa6f9587cf20973577))
* research multi-adapter supervisor architecture ([1254119](https://github.com/kouroshez/coding-os/commit/1254119d46e03af39f629fd4db259b977e364673))
* **rules:** add Test cadence policy to test-discipline.md ([d07f6e8](https://github.com/kouroshez/coding-os/commit/d07f6e806d2a28e9bedc23973775244ee421e59f))
* Smoke row in testing-strategy + the as-file bootstrap invariant in scheduled-jobs and hook-authoring. Regenerated golden (hook + skill drift). ([e1090cb](https://github.com/kouroshez/coding-os/commit/e1090cb603e7855b40d144a3c1ce5a7bb2b7a8db))
* **templates:** add references/anatomy.md to 13 bare stack skills ([d4c91b9](https://github.com/kouroshez/coding-os/commit/d4c91b9f555cf3c3b1e866d48532fa1fac3e6a5b))
* **test:** refresh stale suite-size figures to ~4,850/327 files ([e03f87c](https://github.com/kouroshez/coding-os/commit/e03f87cfa804ffec030cf5f4ab8c3e1289f1a77f))
* **tests:** testmon spike verdict — DEFER (redundant with verify-ledger dedup) ([e7c6dba](https://github.com/kouroshez/coding-os/commit/e7c6dba918158799dbb09f8a30050408364643c9))


### Build

* pin ruff==0.15.15 — floating pin broke the CI format gate on each release ([ec1f607](https://github.com/kouroshez/coding-os/commit/ec1f6078ab4f376110896cb3b84981a28dfaf226))

## [Unreleased]

### Added

### Changed

### Fixed

### Removed

---

## [0.3.0] — 2026-05-20

Initial public release of **coding-os**, the agent-agnostic cognitive
operating system for AI coding agents.

### What is coding-os?

Three-layer composition that teaches AI agents *how to think* and
*how to code*:

- **`src/core/`** — agent-agnostic kernel: MCP server (`thinking_os`,
  `graph_os`, `board_os`), hooks (62 scripts), rules, skills.
- **`src/adapters/<agent>/`** — per-agent translation: how the kernel
  surfaces as `.claude/`, `.codex/`, `.cursor/`.
- **`src/templates/<stack>/`** — per-stack scaffolds: Django, Next.js,
  FastAPI, Go, Go+Fiber, React Native, Python library, Meta.

The `cos` CLI composes the three layers into a consumer project that
inherits the same skeleton (own hooks, own MCP, own `AGENTS.md`).

### Highlights of the 0.3 line

#### Cognitive layer (`thinking_os` + `graph_os` + `board_os`)

- 11 semantic agent roles (researcher, analyst, architect, documenter,
  implementer, reviewer, debugger, security_auditor, deployer,
  observer, refactorer) composable via `cos_compose_chain`.
- Append-only schema migrations with idempotent extractors.
- Polyglot graph extractor: Python, TS/TSX, Go, Bash, YAML, Markdown,
  JSON, TOML. Parallel reindex (`cos graph-reindex --workers N`).
- Knowledge graph backed by SQLite (Kuzu backend retired in B2 series
  — see ADR 02).
- 79 MCP tools, all under the `cos_*` prefix with the
  `ok(data) / fail(category, message)` envelope (Rule 13).

#### Workflow governance

- Intent enforcement layer: exhaustive-intent vocabulary (FA + EN)
  triggers evidence-required audit mode (G0–G14).
- Completion guardian (Stop hook) refuses premature "done" claims
  without satisfying predicates.
- Scrumban task system (`docs/tasks/TASK-*.md`) with axes:
  swimlane · kind · epic · labels. WIP-limit enforcement.

#### Web Hub

- Singleton FastAPI + uvicorn on port 9188, multi-project router via
  `/api/p/<slug>/*`. SSE event stream at `/api/stream/events`.
- React 18 + Vite + TypeScript + Sigma.js graph canvas + Zustand state.
- 4 tabs: Graph (3 views — overview/tree/code), Board (Scrumban),
  Cognition (trace replay), Search.
- All `/api` responses ≥ 500 B gzipped (compresses 270 KB → 21 KB).

#### Adapter parity

- Adapter capabilities declared in
  `src/adapters/<agent>/adapter.yaml::hook_capabilities` — renderer
  skips registry entries the agent's CLI can't fire.
- Claude Code: 58/62 hooks fire. Cursor: 59/62. Codex CLI: 21/62
  (Bash-only). Codex GUI: 0/62 (`.codex/hooks.json` ignored upstream).
  *(Historical — the Cursor adapter was removed 2026-06-15 and Codex
  reached full hook parity 2026-08-03; current matrix:
  [adapter-parity.md](docs/engineering/adapter-parity.md).)*

#### Performance

- Database mmap + `ANALYZE` on init → 4× faster JOINs.
- Nightly auto-reindex when graph probe > 24 h stale.
- Barnes–Hut FA2 layout cuts graph-tab freeze from 10–30 s to < 2 s.
- Hook timeouts capped at ≤ 30 s (previously up to 5000 s).

#### Repo hygiene (this release)

- Apache License 2.0 + NOTICE.
- SECURITY.md private-disclosure policy.
- CONTRIBUTING.md + CODE_OF_CONDUCT 2.1.
- `.github/workflows/ci.yml` matrix CI on every PR.
- `pyproject.toml` `[tool.ruff]` + `[tool.mypy]` baseline.
- `.github/dependabot.yml` (Python uv, npm, actions).
- `.pre-commit-config.yaml` (ruff + shellcheck + prettier).
- 5 ADRs documenting the major architectural decisions of the 0.x line.

### Removed in 0.3.0

- Internal client references (`NakoDigital`) replaced with neutral
  `ExampleApp` placeholders across scaffold templates, golden
  fixtures, and the E2E verification script.
- Developer-local path defaults in `verify_phase_c_e2e.py`; the script
  now requires `COS_CORPUS_PATH` explicitly.
- Internal experiment artifacts predating the 0.3.0 baseline (see note
  at top of file).

### Acknowledgements

- The thinking_os methodology draws on John Boyd's OODA loop, the
  Cynefin framework (Snowden), Wardley Mapping, and DDD bounded
  contexts.
- The graph_os layer draws on Roy Fielding's REST dissertation,
  tree-sitter, and the GraphRAG literature.

[Unreleased]: https://github.com/kouroshez/coding-os/commits/main
[0.3.0]: https://github.com/kouroshez/coding-os/tree/c4166d9d39b9f4c781883aa8bf7f51ddbc33b403
