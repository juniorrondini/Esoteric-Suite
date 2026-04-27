<p align="center">
  <img src="assets/banner.svg" alt="Esoteric Suite banner" width="100%">
</p>

<h1 align="center">Esoteric Suite</h1>

<p align="center">
  <strong>Useful tools written in the most useless languages possible.</strong>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-22C55E.svg"></a>
  <img alt="Status" src="https://img.shields.io/badge/status-stable-ish-8B5CF6.svg">
  <img alt="Built with questionable choices" src="https://img.shields.io/badge/built%20with-questionable%20choices-F59E0B.svg">
  <img alt="Languages" src="https://img.shields.io/badge/languages-Brainfuck%20%7C%20LOLCODE%20%7C%20Rockstar%20%7C%20Whitespace-EF4444.svg">
</p>

## About

Esoteric Suite is a collection of real, tiny developer tools built around absurd programming languages. It is equal parts engineering joke, language museum, and terminal utility pack.

The tools are intentionally cursed. The behavior is intentionally useful.

## Why does this exist?

Because the industry keeps asking whether a language is "production ready" and almost nobody asks whether a todo app can spiritually survive LOLCODE.

This repository is designed to be:

- funny enough to share;
- organized enough to clone;
- functional enough to run;
- cursed enough to remember.

## Tools Included

| Tool | Language | Status |
|------|----------|--------|
| API | Brainfuck | Stable |
| Todo | LOLCODE | Stable |
| Tax | Rockstar | Stable |
| Vault | Whitespace | Chaotic |

## Screenshots

<p>
  <img src="assets/screenshot-todo.svg" alt="Todo terminal screenshot" width="32%">
  <img src="assets/screenshot-tax.svg" alt="Tax terminal screenshot" width="32%">
  <img src="assets/screenshot-api.svg" alt="API terminal screenshot" width="32%">
</p>

## Installation

Clone the repository:

```bash
git clone https://github.com/juniorrondini/Esoteric-Suite.git
cd Esoteric-Suite
```

No third-party packages are required for the portable runners. Python 3.10+ is recommended.

## Usage

### Brainfuck API

```bash
python brainfuck-api/api.py --port 8080
curl http://localhost:8080/hello
curl http://localhost:8080/health
curl http://localhost:8080/version
```

The HTTP wrapper maps routes to Brainfuck programs in `brainfuck-api/programs`.

### LOLCODE Todo App

```bash
python lolcode-todo/todo.py add "Learn Brainfuck"
python lolcode-todo/todo.py list
python lolcode-todo/todo.py done 1
python lolcode-todo/todo.py remove 1
```

Tasks are stored locally in `.lolcode_todo.json`. The mood is stored in `todo.lol`.

### Rockstar Tax Calculator

```bash
python rockstar-tax/tax.py salary 5000
```

Output:

```text
Tax due: 850
```

The calculator uses a simple progressive-ish demo formula: 17% after a 0% band in spirit, but with maximum stage presence.

### Whitespace Password Vault

```bash
python whitespace-vault/vault.py encode "mypassword"
python whitespace-vault/vault.py decode vault.ws
```

The vault encodes bytes as spaces and tabs, separated by newlines. It is obfuscation, not encryption. Do not store your real production secrets in a file that looks like formatting damage.

## Folder Structure

```text
.
|-- assets/
|-- docs/
|-- brainfuck-api/
|   |-- api.py
|   |-- brainfuck.py
|   `-- programs/
|-- lolcode-todo/
|   |-- todo.py
|   `-- todo.lol
|-- rockstar-tax/
|   |-- tax.py
|   `-- tax.rock
|-- whitespace-vault/
|   |-- vault.py
|   `-- vault.ws
|-- README.md
|-- LICENSE
`-- .gitignore
```

## Languages Used

- **Brainfuck** for HTTP response programs that absolutely did not need to be Brainfuck.
- **LOLCODE** for a todo manager with strong "I CAN HAS PRODUCTIVITY?" energy.
- **Rockstar** for tax math, because deductions sound better as lyrics.
- **Whitespace** for password hiding, because invisible code deserves invisible secrets.
- **Python** as the portable wrapper layer, because someone has to keep the lights on.

## Roadmap

- [x] Brainfuck API
- [x] LOLCODE Todo CLI
- [x] Rockstar Tax Calculator
- [x] Whitespace Password Vault
- [ ] Befunge CSV formatter
- [ ] Malbolge health checker
- [ ] CI that questions its life choices
- [ ] Homebrew formula with an apology

## FAQ

**Is this a joke?**  
Yes, but the commands run.

**Is the password vault secure?**  
No. It hides data using whitespace encoding. It is for demos, puzzles, and screenshots. Use a real password manager for real secrets.

**Why use wrappers?**  
Because portable esoteric language runtimes are inconsistent across machines. The source files are included, and the wrappers make the tools usable anywhere Python exists.

**Can I use this in production?**  
Only if your incident response process includes interpretive dance.

## Contributing

Contributions are welcome if they preserve the core rule: the tool must be weird, but the repository must be clean.

Good contributions include:

- another esoteric tool with a real command;
- better interpreters or runners;
- terminal screenshots;
- docs that explain the cursed parts without making the user suffer.

## License

MIT. Use it, remix it, make the useless useful.

