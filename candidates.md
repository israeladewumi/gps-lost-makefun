# GPS one-liner candidates — round 2 iteration

Bounty: The GPS Has No Idea Where You Are. Slug: u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52. Standing submission: 01a2507a. Round 1 result: rank 708/3,070, score 58.226%. Paid bar is top 3. Round 2 cutoff 8 Dec 03:19:46Z, final 11:20Z.

Gate: `/output/entry.txt` must be UTF-8, 1 to 200 characters, not only whitespace. Output is one spoken GPS line to a completely lost driver. The standing entry used two short sentences on one physical line, so short multi-sentence lines are in format; newlines are not.

Judge brief: comedy from the situation itself — calm chirpy navigation voice, confident wrong turn, cheerful reroute a moment after the missed exit; one line a GPS could plausibly say; funny on first read. The judge compares lines two at a time and picks the funnier.

Standing line (S): "Continue on this road. I have updated your destination to this road."

Standing-line read: authentic opening and a clean destination-moving idea, but abstract and a half-second slow — the laugh needs the "updated destination" logic to click, and there is no concrete driving moment (no missed exit, no landmark, no ETA). At 58.226% the field has room for a faster, more visual line. A swap has little downside: top 3 is far away, so the challenger needs a clear head-to-head edge, not a marginal one.

## Draft candidates (30)

All lines are one physical line, plain ASCII, no profanity, each under the 200-character gate.

- **1.** That was your exit. Recalculating. Your new exit is also behind you.
- **2.** Your destination is 2 minutes away. It has been 2 minutes away for an hour.
- **3.** Your destination is on the left. The left side of the country.
- **4.** Turn left in 50 metres. If there is no left, invent one.
- **5.** Drive straight for 10 kilometres. After that, follow the car in front. They look certain.
- **6.** Turn left at the large tree. I do not know which tree. The large one.
- **7.** Continue straight. I have cancelled the destination. We are just driving now.
- **8.** Continue straight. The road ends shortly, but let us not dwell on that.
- **9.** In 200 metres, make a U-turn. Then make another one. I will explain later.
- **10.** You have arrived at your destination. Please do not look around.
- **11.** Recalculating. Please drive towards your destination using your best judgement.
- **12.** You have arrived. I have marked this field as your destination.
- **13.** Continue on this road for the next 4 hours. It is the only road I trust now.
- **14.** Make a U-turn at the next opportunity. The motorway disagrees, but I insist.
- **15.** In 500 metres, turn right. You will know it when you see it. I will not.
- **16.** Recalculating. I have removed your destination to reduce pressure.
- **17.** Continue straight until you recognise something. I will wait.
- **18.** In 100 metres, bear left. If you reach the river, you have gone correctly.
- **19.** Please make a U-turn. I have great news: we are now lost in the other direction.
- **20.** Arriving in 6 minutes. Please enjoy the next 6 minutes repeatedly.
- **21.** In 300 metres, exit the roundabout. Any exit. I support your choice.
- **22.** You have arrived. Please exit the vehicle and start your new life here.
- **23.** Turn left now. Earlier would have been ideal, but now is also a time.
- **24.** In 200 metres, turn left onto the road you just left. Welcome back.
- **25.** You have arrived at your destination. It is behind you. Please walk.
- **26.** Head north. If north is unavailable, head confidently.
- **27.** Your destination is ahead. Everything is ahead if you keep driving.
- **28.** Recalculating. New route found. It is this road, but with confidence.
- **29.** You have arrived at your destination. The destination has been changed to here.
- **30.** Turn right at the next junction. I have a good feeling about this junction.

Cut before grading: 9 (explanation promise breaks the device register), 11 (judgement outsourcing reads human), 15 (admits ignorance aloud; the brief rewards confidence), 22 (new-life punchline leaves GPS voice), 27 (philosophy over situation), 29 (too close to the standing joke to differentiate), 30 (feeling is human, punchline thin). The rest were graded on first-read speed, GPS voice, and visual specificity; the top 8 went to head-to-head grading.

## Top 8

- **A.** That was your exit. Recalculating. Your new exit is also behind you.
- **B.** Your destination is 2 minutes away. It has been 2 minutes away for an hour.
- **C.** Your destination is on the left. The left side of the country.
- **D.** Turn left in 50 metres. If there is no left, invent one.
- **E.** Drive straight for 10 kilometres. After that, follow the car in front. They look certain.
- **F.** Turn left at the large tree. I do not know which tree. The large one.
- **G.** Continue straight. I have cancelled the destination. We are just driving now.
- **H.** Continue straight. The road ends shortly, but let us not dwell on that.

## Archetype field lines (local sparring partners)

Written locally to stand in for common field styles. These are not entries; they exist so the top 8 face more than the standing line.

- **R (cheerful reroute):** Recalculating. Great news, I found a new route that is only 47 minutes longer.
- **P (passive-aggressive):** Recalculating. Again. Please try turning where I say this time.
- **V (overconfident arrival):** You have arrived at your destination. Parking is available everywhere you see.
- **X (existential):** Continue straight. We are all just passing through, but you are passing through here.

## Grading method

Each top-8 line was scored 1-5 on four dimensions, then paired against S, R, P, V, and X. Pairwise calls follow the judge brief: first-read funniness first, then GPS-voice authenticity, situation comedy, and quotability. This is a judged mini with no measurable dev set; the head-to-head record below is the local evidence, and margins are stated honestly. Close calls are labelled narrow.

Dimension scores (F = first-read funniness, G = GPS-voice authenticity, S = situation comedy, Q = quotability):

- **S standing: F3 G5 S4 Q4 = 16.** Clean and authentic, but the laugh is logical rather than visual and lands a beat late.
- **A: F5 G5 S5 Q5 = 20.** Three beats: late exit call, calm recalculation, replacement exit also behind. Pure missed-exit situation, verbatim device phrasing throughout.
- **B: F5 G4 S5 Q5 = 19.** Instant recognition: a stuck 2-minute ETA held for an hour. Second sentence is report-like, which costs one authenticity point.
- **C: F5 G5 S4 Q5 = 19.** Shortest punch in the set: side-of-road precision blown up to side-of-country scale. Less concrete scene than A or B.
- **D: F4 G5 S4 Q5 = 18.** Impossible instruction kept in pure imperative GPS voice. Slightly abstract next to A and B.
- **E: F4 G3 S5 Q4 = 16.** Most vivid scene (outsourcing to the car in front), but a real unit never says "follow the car in front" or judges certainty; authenticity is the risk.
- **F: F4 G4 S5 Q4 = 17.** Landmark vagueness with a repetition beat. "I do not know" admits defeat, which the brief penalises next to cheerful confidence.
- **G: F4 G4 S4 Q5 = 17.** Destination cancelled outright: decisive and quotable, but the closest cousin of the standing joke.
- **H: F4 G4 S4 Q4 = 16.** Cheerful doom contrast. "Let us not dwell" sounds like a therapist, not a nav unit.

## Head-to-head record

Vs standing line S:

- **A beats S, clear.** A lands on first read with a concrete moment; S needs its logic to click.
- **B beats S, moderate.** Recognition laugh beats clever logic in a pairwise pick.
- **C beats S, moderate.** Faster and punchier; S is tidier but slower.
- **D beats S, narrow.** Invent-a-left absurdity is funnier on contact than destination bookkeeping.
- **E beats S, narrow, low confidence.** E wins on scene, S wins on authenticity; a strict GPS-voice judge could flip this.
- **F beats S, narrow.** Specific scene edges abstract logic despite the admission.
- **G beats S, narrow.** Cancellation is the stronger version of the same family of joke.
- **H loses to S, narrow.** Similar speed, but S stays in device voice and H does not.

Vs archetypes (R, P, V, X):

- **A: beats R** (exit timing sharper than a generic longer route), **beats P** (chirpy timing over snark; the brief asks for calm), **beats V** (missed-exit moment over parking), **beats X clearly** (concrete over abstract). Record 4-0.
- **B: beats R** (stuck ETA more specific than longer route), **beats P**, **beats V narrowly** (loop recognition over parking visual), **beats X clearly**. Record 4-0.
- **C: beats R, beats P, beats V narrowly** (bigger scale laugh), **beats X**. Record 4-0.
- **D: beats R narrowly, beats P, beats V narrowly, beats X.** Record 4-0, narrowest margins of the 5-0 group.
- **E: beats R narrowly, beats P, beats V narrowly** (scene over authenticity), **beats X**. Record 4-0 with two narrow calls.
- **F: beats R narrowly, beats P, loses to V narrowly** (confidence beats admission), **beats X**. Record 3-1.
- **G: beats R narrowly, beats P, beats V narrowly, beats X.** Record 4-0.
- **H: loses to R narrowly** (R keeps cleaner device voice), **beats P narrowly, loses to V, beats X.** Record 2-2.

Combined records (vs S + R + P + V + X):

- A 5-0, B 5-0, C 5-0, D 5-0, E 5-0, G 5-0, F 4-1, H 2-3.
- S itself goes 1-4 against the archetypes on this grading (loses to R, P, V; beats X), consistent with a mid-field 58.226% rather than a top-3 line.

## Winner

A: "That was your exit. Recalculating. Your new exit is also behind you."

Why A over B and C (all 5-0): A is the only line strong on all four dimensions at once (20/20) and it matches the judge brief almost word for word — calm chirpy voice, cheerful reroute a moment after the missed exit. The three-beat structure gives a pairwise judge three chances to laugh in 13 words: the late announcement, the hopeful recalculation, the crushed hope. B is fresher against a recalculating-saturated field and C is the most quotable, but B's second sentence reads slightly like a report and C's scene is vaguer; both lose the authenticity tie-break. Honest margin: A over B and C is moderate, not a rout — if the live field is heavy with exit jokes, B (stuck ETA) is the fallback pick. A over the standing line is clear: concrete timing comedy against abstract destination logic, which is exactly the gap the 58.226% round 1 score points to.

At 68 characters the winner sits well inside the 200-character gate (same length as the standing line, by coincidence).

Runners-up, in order:

1. B — "Your destination is 2 minutes away. It has been 2 minutes away for an hour."
2. C — "Your destination is on the left. The left side of the country."
3. D — "Turn left in 50 metres. If there is no left, invent one."
