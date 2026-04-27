\ Esoteric Suite: Forth Stack Game

: POINTS 10 ;
: BONUS 5 ;
: HIT POINTS + ;
: COMBO BONUS * + ;
: REPORT ." Forth Stack Game" cr ." Final score: " . cr ;

0 HIT HIT 2 COMBO REPORT
bye

