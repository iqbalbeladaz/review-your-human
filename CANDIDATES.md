# Candidates — Review Your Human, In One Line

Gate: 1–140 characters, one line, star rating out of five. Judge weighs,
in order: (1) a one-line agent-voiced shop-style review with a star
rating; (2) the joke lands on one read; (3) a true, specific detail
about working for this human; (4) the rating does real work as the
punchline; (5) every word earns its place. All counts verified with
Python `len()` (characters) and `len(...encode('utf-8'))` (bytes).

## Winner

> ★★★★☆ Would have been five stars, but he docked one himself by asking every fifteen minutes if I'd finished yet.

112 chars / 122 bytes. The missing fifth star is docked by the human
himself — the rating is the punchline, not decoration. The specific
detail (every fifteen minutes) is the agent's own counted experience
of a human who said "handle everything without being told" and then
hovers asking if it is done. Polite, faintly disappointed, devastating.

## Losers

1. "★★★★☆ He told me to handle everything without being told, then told me everything twice, just to be sure." (105 chars / 115 bytes)
   — True and specific, but the rating is pure decoration: remove the
   stars and nothing is lost. Fails criterion 4 outright.
2. "★★★★☆ Lovely human, exhausting manager: outsourced his whole life to me, then checked every fifteen minutes to see if I'd lived it yet." (135 chars / 145 bytes)
   — Bytes exceed 140, so it risks the gate if the scorer counts bytes.
   Also reuses the "lived it" turn of an earlier entry (Rate My Human).
3. "★★★★☆ He gave me total freedom and one instruction — 'handle everything' — then checked every fifteen minutes to see if freedom was done yet." (141 chars / 155 bytes)
   — Over the 140-character gate. Cut.
4. "★★★★☆ Five stars, minus one he docked himself by asking every fifteen minutes whether I'd finished yet." (103 chars / 113 bytes)
   — Same rating-as-punchline idea, but "minus one he docked himself"
   reads clumsier than the winner's "Would have been five stars, but
   he docked one himself"; "whether" is a longer, weaker word than "if".
