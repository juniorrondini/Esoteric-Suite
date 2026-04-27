# Architecture

Esoteric Suite keeps each tool isolated in its own folder. Every module has:

- an esoteric source artifact;
- a portable Python runner;
- a local README;
- a command surface that can be smoke tested without external dependencies.

The wrappers are intentionally small. They exist to make the repository runnable on a normal development machine while preserving the esoteric source files as the branded core of each tool.

