# Esolang Zoo

This folder is the catalog layer for Esoteric Suite. The root [`README.md`](../README.md) is the viral landing page and complete source of truth; this file focuses on zoo artifacts, duplicate policy, and direct module links. Languages already implemented as full top-level tools stay in their original folders; new or narrower variants live here as compact source artifacts with local READMEs.

## Existing top-level modules, not duplicated

| Module | Language | Purpose | Status |
|--------|----------|---------|--------|
| [brainfuck-api](../brainfuck-api/) | Brainfuck | REST API responses powered by Brainfuck programs | Existing |
| [whitespace-vault](../whitespace-vault/) | Whitespace | Reversible whitespace password hiding | Existing |
| [befunge-maze](../befunge-maze/) | Befunge | Deterministic text maze demonstrator | Existing |
| [lolcode-todo](../lolcode-todo/) | LOLCODE | CLI todo manager | Existing |
| [chef-recipe-calc](../chef-recipe-calc/) | Chef | Recipe scaling and conversion | Existing |
| [arnold-motivator](../arnold-motivator/) | ArnoldC | Motivational quote generator | Existing |
| [rockstar-tax](../rockstar-tax/) | Rockstar | Salary tax calculator | Existing |

## Reused coverage entries

These requested entries are covered by an existing module, so the zoo does not create a second folder for the same language or alias.

| # | Language | Covered by | Reason |
|---:|----------|------------|--------|
| 096 | Befunge with Funge-Space | [befunge98-spacewalk](befunge98-spacewalk/) | Already covered by the Befunge-98 spacewalk artifact, which uses Funge-Space semantics. |
| 102 | Whenever | [whenever-chaos-scheduler](whenever-chaos-scheduler/) | Already covered by the existing Whenever scheduler artifact. |
| 112 | PATH | [path-route-runner](path-route-runner/) | Already covered by the existing PATH route runner artifact. |
| 117 | Befunjit | [befunjit-jit-notes](befunjit-jit-notes/) | Already covered by the existing Befunjit notes artifact. |
| 123 | ><> | [fish-swim-stack](fish-swim-stack/) | Alias of Fish; covered by the new Fish / ><> module. |
| 136 | Brachylog v2 | [brachylog-logic-golf](brachylog-logic-golf/) | Covered by the existing Brachylog logic-golf module to avoid a version-only duplicate. |

## Added source-artifact modules

137 source-artifact modules are present in this folder: the original 43 plus 94 new non-duplicate additions from the 51-150 expansion.

| # | Module | Language | Atrocity | Status |
|---:|--------|----------|----------|--------|
| 001 | [malbolge-impossible-check](malbolge-impossible-check/) | Malbolge | Almost impossible by design. | Added |
| 002 | [intercal-politeness-check](intercal-politeness-check/) | INTERCAL | Parody language with mandatory politeness. | Added |
| 005 | [piet-pixel-art](piet-pixel-art/) | Piet | Program as colored image. | Added |
| 008 | [shakespeare-drama-validator](shakespeare-drama-validator/) | Shakespeare Programming Language | Code as a stage play. | Added |
| 011 | [ook-banana-counter](ook-banana-counter/) | Ook! | Ook. Ook? Ook!. | Added |
| 012 | [cow-moo-ledger](cow-moo-ledger/) | Cow | MOO-based computation. | Added |
| 013 | [chicken-counter](chicken-counter/) | Chicken | Basically the word `chicken`. | Added |
| 014 | [velato-score-alert](velato-score-alert/) | Velato | Code as music notation. | Added |
| 015 | [beatnik-scrabble-check](beatnik-scrabble-check/) | Beatnik | Scrabble scoring drives execution. | Added |
| 016 | [bqn-array-stats](bqn-array-stats/) | BQN | Obscure array-language power. | Added |
| 017 | [golfscript-receipt](golfscript-receipt/) | GolfScript | Illegible by code-golf incentive. | Added |
| 018 | [jelly-byte-gem](jelly-byte-gem/) | Jelly | Extreme code-golf glyphs. | Added |
| 019 | [05ab1e-stack-spark](05ab1e-stack-spark/) | 05AB1E | Compact until it hurts. | Added |
| 020 | [pyth-tiny-ledger](pyth-tiny-ledger/) | Pyth | Mutant Python for golf. | Added |
| 021 | [brachylog-logic-golf](brachylog-logic-golf/) | Brachylog | Logic programming for code golf. | Added |
| 022 | [vyxal-mini-mapper](vyxal-mini-mapper/) | Vyxal | Modern code-golf stack magic. | Added |
| 023 | [hq9plus-demo](hq9plus-demo/) | HQ9+ | Built-in Hello World and friends. | Added |
| 024 | [glass-object-demo](glass-object-demo/) | Glass | Esoteric object orientation. | Added |
| 025 | [false-stack-calc](false-stack-calc/) | FALSE | Ancestor stack-language sharp edges. | Added |
| 026 | [unlambda-hello](unlambda-hello/) | Unlambda | Functional, minimal, cruel. | Added |
| 027 | [lazy-k-combinator](lazy-k-combinator/) | Lazy K | Combinatory logic as a lifestyle. | Added |
| 028 | [ski-combinator-lab](ski-combinator-lab/) | SKI combinator calculus | Almost pure math. | Added |
| 029 | [thue-rewrite-engine](thue-rewrite-engine/) | Thue | String rewriting as execution. | Added |
| 030 | [underload-stack-poem](underload-stack-poem/) | Underload | Stack-based and strange. | Added |
| 031 | [befunge98-spacewalk](befunge98-spacewalk/) | Befunge-98 | Befunge with extra chaos. | Added |
| 032 | [turing-tarpit-toggle](turing-tarpit-toggle/) | Turing Tarpit | Too simple to be useful. | Added |
| 033 | [taxi-route-planner](taxi-route-planner/) | Taxi | Code as taxi routes. | Added |
| 035 | [trumpscript-fake-policy](trumpscript-fake-policy/) | TrumpScript | Satirical political syntax. | Added |
| 036 | [emojicode-battle](emojicode-battle/) | Emojicode | Programming with emoji syntax. | Added |
| 037 | [dreamberd-absurd-config](dreamberd-absurd-config/) | DreamBerd | Meme syntax as a stress test. | Added |
| 038 | [cowsel-pasture-signal](cowsel-pasture-signal/) | COWSEL | Obscure cow-universe variant. | Added |
| 039 | [whenever-chaos-scheduler](whenever-chaos-scheduler/) | Whenever | Nondeterministic order. | Added |
| 040 | [intercal72-history-card](intercal72-history-card/) | INTERCAL-72 | Historical INTERCAL flavor. | Added |
| 041 | [blc-binary-lambda](blc-binary-lambda/) | BLC / Binary Lambda Calculus | Lambda calculus in binary. | Added |
| 042 | [path-route-runner](path-route-runner/) | PATH | Execution through paths. | Added |
| 043 | [fugue-music-flow](fugue-music-flow/) | Fugue | Musical code with voices. | Added |
| 044 | [hexagony-grid-demo](hexagony-grid-demo/) | Hexagony | Hexagonal control flow. | Added |
| 045 | [labyrinth-number-maze](labyrinth-number-maze/) | Labyrinth | Maze-shaped execution. | Added |
| 046 | [marbelous-marble-sort](marbelous-marble-sort/) | Marbelous | Marble routing as code. | Added |
| 047 | [befunjit-jit-notes](befunjit-jit-notes/) | Befunjit | Befunge implementation weirdness. | Added |
| 048 | [kipple-stack-pantry](kipple-stack-pantry/) | Kipple | Stack rules with odd storage. | Added |
| 049 | [mouse-micro-script](mouse-micro-script/) | Mouse | Old, small, obscure. | Added |
| 050 | [whenever-plusplus-chaos](whenever-plusplus-chaos/) | Whenever++ | Chaos with a sequel. | Added |
| 051 | [jsfuck-symbol-spell](jsfuck-symbol-spell/) | JSFuck | JavaScript using only `[]()+!` for maximum spite. | Added |
| 052 | [js-noalnum-escape-hatch](js-noalnum-escape-hatch/) | JS-NoAlnum | JavaScript notation that avoids letters and numbers. | Added |
| 053 | [jscrewit-encoder-note](jscrewit-encoder-note/) | JScrewIt | A tuned JSFuck-family encoder artifact. | Added |
| 054 | [brain-flak-bracket-balance](brain-flak-bracket-balance/) | Brain-Flak | Bracket-only stack gymnastics with pain included. | Added |
| 055 | [brain-flueue-queue-loop](brain-flueue-queue-loop/) | Brain-Flueue | Brainfuck energy routed through a queue instead of a tape. | Added |
| 056 | [brainfork-parallel-split](brainfork-parallel-split/) | Brainfork | Brainfuck with a process fork, because one pointer was too merciful. | Added |
| 057 | [brainloller-color-path](brainloller-color-path/) | Brainloller | Brainfuck hidden behind colored image directions. | Added |
| 058 | [braincopter-pixel-rotor](braincopter-pixel-rotor/) | Braincopter | Brainfuck encoded by pixel color math. | Added |
| 059 | [ook-question-banana-signal](ook-question-banana-signal/) | Ook? Ook! | An Ook-family punctuation dialect for advanced banana accounting. | Added |
| 060 | [derpplusplus-meme-counter](derpplusplus-meme-counter/) | DerpPlusPlus | Meme syntax with a deliberately derpy control surface. | Added |
| 061 | [lolcode-1337-legacy-meme](lolcode-1337-legacy-meme/) | LOLCODE 1337 | LOLCODE turned toward old-internet leetspeak. | Added |
| 062 | [dogescript-wow-counter](dogescript-wow-counter/) | Dogescript | Code in such syntax, much meme, very executable-ish. | Added |
| 063 | [dogeon-dungeon-meme](dogeon-dungeon-meme/) | Dogeon | A Doge-lineage meme artifact with dungeon flavor. | Added |
| 064 | [keg-stack-tap](keg-stack-tap/) | Keg | A terse stack/code-golf artifact named like a barrel. | Added |
| 065 | [actually-golf-trap](actually-golf-trap/) | Actually | A code-golf language artifact with tiny trapdoor energy. | Added |
| 066 | [seriously-not-serious](seriously-not-serious/) | Seriously | A language whose name overpromises calm. | Added |
| 067 | [stuck-stack-lock](stuck-stack-lock/) | Stuck | Stack-based code that advertises the emotional outcome. | Added |
| 068 | [retina-regex-ledger](retina-regex-ledger/) | Retina | Regex replacement as a programming model. | Added |
| 069 | [slash-substitution-rules](slash-substitution-rules/) | /// | Text substitution stripped down until only slashes remain. | Added |
| 070 | [twol-two-dimensional-pin](twol-two-dimensional-pin/) | 2L | A cruel minimal 2D execution artifact. | Added |
| 071 | [fourd-hypergrid-note](fourd-hypergrid-note/) | 4D | Because two dimensions apparently lacked suffering. | Added |
| 072 | [alice-adventure-grid](alice-adventure-grid/) | Alice | A 2D adventure-flavored source artifact. | Added |
| 073 | [balsam-odd-runner](balsam-odd-runner/) | Balsam | An obscure esolang sketch with strange execution notes. | Added |
| 074 | [bloop-bounded-loop](bloop-bounded-loop/) | BlooP | A bounded-loop theoretical language artifact. | Added |
| 075 | [floop-unbounded-loop](floop-unbounded-loop/) | FlooP | BlooP with more power and fewer guard rails. | Added |
| 076 | [fractran-prime-fractions](fractran-prime-fractions/) | FRACTRAN | John Conway style computation as fractions. | Added |
| 077 | [bitbitjump-leap-table](bitbitjump-leap-table/) | BitBitJump | Everything is bits and jumps. | Added |
| 078 | [oisc-one-instruction-card](oisc-one-instruction-card/) | OISC | A one-instruction computer note for the tarpit shelf. | Added |
| 079 | [subleq-countdown](subleq-countdown/) | Subleq | Subtract and branch if less than or equal to zero. | Added |
| 080 | [movfuscator-mov-only-note](movfuscator-mov-only-note/) | Movfuscator | C compiled down to a universe of `mov`. | Added |
| 081 | [minsky-register-machine](minsky-register-machine/) | Minsky Machine | Minimal register-machine computation. | Added |
| 082 | [rule110-cellular-strip](rule110-cellular-strip/) | Rule 110 | A Turing-complete cellular automaton strip. | Added |
| 083 | [langtons-ant-turn-table](langtons-ant-turn-table/) | Langton's Ant | A tiny ant walk that grows into computation. | Added |
| 084 | [wireworld-circuit-spark](wireworld-circuit-spark/) | Wireworld | Cellular automata circuits in text form. | Added |
| 085 | [orca-music-grid](orca-music-grid/) | Orca | A visual 2D grid language for generative music. | Added |
| 086 | [elektra-circuit-flow](elektra-circuit-flow/) | Elektra | A 2D circuit-flavored esolang artifact. | Added |
| 087 | [aheui-hangul-stack](aheui-hangul-stack/) | Aheui | A Hangul-based esolang represented with romanized stack notes. | Added |
| 088 | [bongard-logo-shape-test](bongard-logo-shape-test/) | Bongard-LOGO | LOGO-style visual reasoning inspired by Bongard problems. | Added |
| 089 | [falsescript-stack-parody](falsescript-stack-parody/) | FALSEScript | A FALSE-like stack parody artifact. | Added |
| 090 | [muriel-self-modifying-card](muriel-self-modifying-card/) | Muriel | Self-modification as the main event. | Added |
| 091 | [snusp-path-runner](snusp-path-runner/) | SNUSP | A 2D Brainfuck-descended path language. | Added |
| 092 | [modular-snusp-subroutine](modular-snusp-subroutine/) | Modular SNUSP | SNUSP with subroutines and extra routing chaos. | Added |
| 093 | [wierd-wire-path](wierd-wire-path/) | Wierd | A wire/path style 2D esolang artifact. | Added |
| 094 | [rail-track-switch](rail-track-switch/) | Rail | Code shaped like a rail track. | Added |
| 095 | [railroad-flow-line](railroad-flow-line/) | Railroad | Another railway-flow source artifact. | Added |
| 097 | [trefunge-cube-walk](trefunge-cube-walk/) | Trefunge | Funge-style execution in three dimensions. | Added |
| 098 | [unefunge-line-walk](unefunge-line-walk/) | Unefunge | The one-dimensional member of the Funge family. | Added |
| 099 | [funge98-spec-card](funge98-spec-card/) | Funge-98 | The expanded Funge specification as a compact note. | Added |
| 100 | [fungot-funge-bot](fungot-funge-bot/) | Fungot | A bot-language artifact inspired by the Funge ecosystem. | Added |
| 101 | [flogscript-logic-stack](flogscript-logic-stack/) | FlogScript | Obscure logic/stack/code-golf flavor in miniature. | Added |
| 103 | [lazy-bird-combinator](lazy-bird-combinator/) | Lazy Bird | Combinatory logic named through birds. | Added |
| 104 | [iota-combinator-seed](iota-combinator-seed/) | Iota | A minimal combinator language seed. | Added |
| 105 | [jot-bit-combinator](jot-bit-combinator/) | Jot | A smaller binary-ish cousin of Iota. | Added |
| 106 | [barkers-lambda-calculus-note](barkers-lambda-calculus-note/) | Barker's Lambda Calculus | Lambda calculus pushed toward the strange shelf. | Added |
| 107 | [omam-minimal-rule](omam-minimal-rule/) | Omam | An obscure minimalist rules artifact. | Added |
| 108 | [nhohnhehr-encoding-bug](nhohnhehr-encoding-bug/) | Nhohnhehr | A name that already feels like an encoding failure. | Added |
| 109 | [noit-o-mnain-worb-reversal](noit-o-mnain-worb-reversal/) | Noit o' mnain worb | A reversed-looking phrase turned into source texture. | Added |
| 110 | [qdeql-queue-dance](qdeql-queue-dance/) | Qdeql | A queue-like stack-adjacent oddity. | Added |
| 111 | [emmental-self-modifying-cheese](emmental-self-modifying-cheese/) | Emmental | Self-modifying code named like cheese. | Added |
| 113 | [befunge-plusplus-grid](befunge-plusplus-grid/) | Befunge++ | Befunge with sequel energy. | Added |
| 114 | [befreak-grid-weirdness](befreak-grid-weirdness/) | Befreak | A weird Befunge-family variation artifact. | Added |
| 115 | [orthogonal-direction-grid](orthogonal-direction-grid/) | Orthogonal | 2D code oriented around hard directional turns. | Added |
| 116 | [cardinal-multipointer-grid](cardinal-multipointer-grid/) | Cardinal | A 2D language sketch with multiple instruction pointers. | Added |
| 118 | [asciidots-dot-flow](asciidots-dot-flow/) | AsciiDots | Visual programming with ASCII-style dots and paths. | Added |
| 119 | [deadfish-accumulator](deadfish-accumulator/) | Deadfish | A tiny accumulator language with four commands. | Added |
| 120 | [deadfish-tilde-variant](deadfish-tilde-variant/) | Deadfish~ | Deadfish with another unnecessary variant marker. | Added |
| 121 | [deadfish-x-dlc](deadfish-x-dlc/) | Deadfish x | Deadfish wearing expansion-pack syntax. | Added |
| 122 | [fish-swim-stack](fish-swim-stack/) | Fish / ><> | A 2D stack language with a swimming instruction pointer. | Added |
| 124 | [minnow-small-fish](minnow-small-fish/) | Minnow | A smaller Fish-family descendant. | Added |
| 125 | [shifty-bit-drift](shifty-bit-drift/) | Shifty | A language built around shifts and movement. | Added |
| 126 | [bitchanger-bit-flip](bitchanger-bit-flip/) | BitChanger | Bit manipulation as a whole lifestyle. | Added |
| 127 | [bitwise-cyclic-tag-rules](bitwise-cyclic-tag-rules/) | Bitwise Cyclic Tag | Binary cyclic tag computation. | Added |
| 128 | [cyclic-tag-rotation](cyclic-tag-rotation/) | Cyclic Tag | A cyclic tag-system note for theoretical computation. | Added |
| 129 | [tag-system-rewrite](tag-system-rewrite/) | Tag system | Rewriting rules as programming. | Added |
| 130 | [thutu-rewrite-rules](thutu-rewrite-rules/) | Thutu | A substitution/rewrite esolang artifact. | Added |
| 131 | [alphabeta-symbol-game](alphabeta-symbol-game/) | AlphaBeta | A simple name wrapped around less-simple rules. | Added |
| 132 | [bitch-edgy-stack](bitch-edgy-stack/) | Bitch | An edgy-named stack artifact kept as catalog coverage. | Added |
| 133 | [bitchx-edgier-stack](bitchx-edgier-stack/) | BitchX | A more cursed variant name for the same harsh corner. | Added |
| 134 | [blargh-noise-program](blargh-noise-program/) | Blargh! | A language name that documents the developer experience. | Added |
| 135 | [bork-meme-script](bork-meme-script/) | Bork | A meme-language artifact in bork syntax. | Added |
| 137 | [cjam-stack-golf](cjam-stack-golf/) | CJam | A stack-based code-golf cousin of GolfScript. | Added |
| 138 | [charcoal-ascii-banner](charcoal-ascii-banner/) | Charcoal | Code golf focused on ASCII/text art. | Added |
| 139 | [canvas-text-golf](canvas-text-golf/) | Canvas | A golfing language for compact text and art output. | Added |
| 140 | [sogl-string-art](sogl-string-art/) | SOGL | String and ASCII-oriented golf. | Added |
| 141 | [stax-compressed-stack](stax-compressed-stack/) | Stax | Code golf with compression and stack semantics. | Added |
| 142 | [japt-compressed-js](japt-compressed-js/) | Japt | JavaScript compressed until it starts looking like noise. | Added |
| 143 | [husk-functional-golf](husk-functional-golf/) | Husk | Functional code golf with dense glyphs. | Added |
| 144 | [gaia-golf-symbols](gaia-golf-symbols/) | Gaia | Symbol-heavy golf syntax in a tiny artifact. | Added |
| 145 | [neim-obscure-golf](neim-obscure-golf/) | Neim | An obscure code-golf language note. | Added |
| 146 | [matl-matrix-golf](matl-matrix-golf/) | MATL | MATLAB-flavored code golf. | Added |
| 147 | [ohm-physics-golf](ohm-physics-golf/) | Ohm | A compact golf artifact named after physics. | Added |
| 148 | [pip-minimal-golf](pip-minimal-golf/) | Pip | A minimal golfing language artifact. | Added |
| 149 | [addplusplus-command-golf](addplusplus-command-golf/) | Add++ | Compact command golf with increment branding. | Added |
| 150 | [funky-functional-golf](funky-functional-golf/) | Funky | A functional/golf artifact for the final expansion slot. | Added |

## Runtime policy

The zoo keeps real files for each represented language, but it does not assume the host has every niche runtime installed. Each module README explains how to run it when an interpreter or compiler exists locally.
