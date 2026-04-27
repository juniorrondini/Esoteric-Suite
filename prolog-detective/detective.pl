suspect(alex).
suspect(blair).
suspect(casey).
suspect(morgan).

victim(lab).
crime(stole_prototype).

motive(alex, promotion).
motive(blair, debt).
motive(casey, revenge).

has_access(alex, lab).
has_access(blair, lab).
has_access(casey, lab).
has_access(morgan, lab).

evidence(alex, fingerprint_on_console).
evidence(blair, encrypted_usb).
evidence(casey, angry_email).
evidence(morgan, coffee_receipt).

alibi(morgan, security_desk).
alibi(casey, late_train).

weak_alibi(casey).

has_alibi(Person) :-
    alibi(Person, _),
    \+ weak_alibi(Person).

credible_evidence(Person) :-
    evidence(Person, fingerprint_on_console);
    evidence(Person, encrypted_usb);
    evidence(Person, angry_email).

can_commit(Person) :-
    suspect(Person),
    has_access(Person, lab),
    \+ has_alibi(Person).

likely_culprit(Person) :-
    can_commit(Person),
    motive(Person, _),
    credible_evidence(Person).

