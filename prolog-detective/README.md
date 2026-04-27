# Prolog Detective

A tiny logical investigation system with suspects, alibis, motives, evidence, and rules.

## Run

With SWI-Prolog installed:

```bash
swipl -s prolog-detective/detective.pl -s prolog-detective/sample_queries.pl
```

Interactive examples:

```prolog
?- suspect(X).
?- likely_culprit(X).
?- has_alibi(morgan).
```

## Model

The case is intentionally small: one stolen prototype, a few suspects, and rules that combine motive, evidence, and alibi status.

