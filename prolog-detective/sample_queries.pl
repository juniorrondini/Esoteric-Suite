:- ['detective.pl'].

:- initialization(run_samples, main).

run_samples :-
    writeln('Suspects:'),
    forall(suspect(Suspect), writeln(Suspect)),
    writeln('Likely culprits:'),
    forall(likely_culprit(Person), writeln(Person)),
    halt.

