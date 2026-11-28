# Research step

Runs in every mode before `intent.md` is written: the interview's step 1, auto's step 2, the size gate's step 1 (the Map section starts only after it). It searches outside the project on every run, through the research skill. It also searches the whole skill inventory on every run, so the plan uses the skills that fit. It writes `research.md` in the run folder (layout in `templates.md`). Questions, picks and rulings later in the run rest on its lines, so nothing is asked or ruled before it exists.

Number every line under What we found (`F1`, `F2`, ...), every skill (`S1`, `S2`, ...) and every approach (`A1`, `A2`, ...): later steps cite them by number.

1. **Unknowns.** From the request and the principles, list each thing the plan depends on that you do not know yet: how a part of the project works, which tool, API or platform fits, what it costs, the best current way to do the work, whether someone has done it before.
   Done when Unknowns lists each one, or says none and why the request leaves nothing open.

2. **Local sources.** Read the project docs and principles, the files the request names, `git log` for the area (in git), `.jack/INDEX.md` and the `intent.md` Locked lines and `rulings.md` of each earlier run that bears on this work, `.jack/pitfalls.md`, and memory search when claude-mem is present (`when-present.md`).
   Done when every unknown a local source answers has a What we found line naming the file, dated today, tagged `[verified]`.

3. **Outside sources, on every run.** Load the research skill first ("Web sources" in `when-present.md`: `jack:research`, this plugin's `skills/research/SKILL.md`) and follow its "Inside a Jack run" section. Look outside even when the request raises no outside unknown, because every run asks one standing question: what is the best current way to do this work, and has someone done it already. Each unknown about anything outside the project (a tool, API, platform, price, market or method) gets its own lookup as well. The whole step is light and free: at most 4 search or fetch calls in this step, the standing question included, and it never starts a deep run or a paid call; when 4 calls leave an unknown open, write a What we found line saying so, tagged `[assumed]`.
   - With a web tool: each answer is a What we found line with its link and "as of <the source's date, or today if it has none>", tagged `[cited]`. Prior art lists the closest existing work with links, or "none found" with the searches run. These lines are the whole output: no chat brief.
   - With no web tool: the first line under What we found is exactly `web not available: local sources only`, and every claim about anything outside the project is tagged `[assumed]`. The run goes on.
   A later pass for one new unknown (the interview's step 4, a Map decision) looks up that unknown only, in at most 2 more calls, and does not ask the standing question again.
   Done when the standing question and every outside unknown have a What we found line, and Prior art is filled or says why it is empty.

4. **Skills, on every run.** Find the skills that fit this work in the whole inventory ("Skill inventory" in `when-present.md`).
   1. List the run's needs, at most 5: each kind of knowledge the plan has to get right (the domain, the method, the tool) and each kind of work it will take (writing, building, design, review, release).
   2. Load `jack:scout` and give it all the needs in one call, with the request and what `research.md` has settled so far as the context. Its picks are the candidates for each need.
   3. Read in full, now, each skill that helps decide the plan, at most 3, and write what it settles as a What we found line tagged `[verified]` with the skill's path.
   4. Write one `S<n>` line per chosen skill under Skills: its name, the path of its SKILL.md, its fit as scout gave it, when it is read (research, build or check), and what it is for. Skills that serve build or check are named here and read when their ticket is built. Add the searches run.
   A need no skill fits says so on its own line. A later pass for a new need (the interview's step 4) asks `jack:scout` for that need and adds its `S<n>` line.
   Done when every need has an `S<n>` line or a "no skill fits" line, every skill read in full has its What we found line, and Searches run names the scout call with its needs, or holds the no-scout-engine line.

5. **Approaches.** Write two or three ways to do the work. Each names what it costs (time, money, new dependencies), what it risks, and the `F<n>` and `S<n>` lines it rests on. One approach is allowed only when the request or a principle rules out every other; say which line does.
   Done when every approach has its cost, its risk and the lines it rests on.

6. **Pick.** Name the approach you recommend, the reason from the lines it rests on, and the strongest argument against it. The pick is the best option on the evidence, never the easiest one to build or the one you expected before reading. In auto and the size gate the pick is also a ruling (`rulings-and-stops.md`).
   Done when Pick names one `A<n>`, its reason with `F<n>` citations, and one counter-argument.

Done when `research.md` has all six headings filled (or each empty one says why), and every What we found line has a source, a date and one tag.
