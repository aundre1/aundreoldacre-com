# aundreoldacre.com publishing automation

Two scheduled tasks feed this site. Neither one ever publishes on its own: GitHub Pages
deploys `main`, and only Aundre's approval puts anything on `main`.

## Hard rules (both tasks)

- Never push to `main` without Aundre's explicit approval in the run's conversation.
- Work only in `content/` (posts, gallery data) and `assets/gallery/` (photos). Do not edit
  `scripts/build.py`, `assets/site.css`, `assets/site.js` or page layout.
- After any content change, run `python3 scripts/build.py` and commit the generated HTML with it.
- Never put an email address in page text. Email links use `data-mail` (see existing post).
- Writing style: no em dashes, no hyphenated compound words (write "net zero", not "net-zero";
  proper names like Co-GP or Off-Site Construction Council keep their hyphen), sentence case,
  plain verbs, no filler.
- Never state a fact, figure, date or quote that is not in a source you fetched this run, or
  already published on this site. Link every outside claim to its source.
- Do not name private deals, partners or counterparties (data center leads, Co-GP talks,
  NYPA bids, Youngwoo, Montgomery, Suffolk). Describe the thesis only.
- Do not publish "world's first" claims. AoRa Center is "New York's first triple net zero project".
- Commit trailer:
  ```
  Co-Authored-By: Claude <noreply@anthropic.com>
  ```

## Blog draft task (twice a month)

1. Clone the repo (shallow) and branch `blog/draft-YYYY-MM-DD` from `main`.
2. Research the last 30 days with the `last30days` skill if it is available in the session;
   otherwise use web search. Topic pillars, rotate so consecutive posts differ:
   - Permitting and AI (DOB, BIM code checking, AI in development)
   - Capital and incentives (IRA credits, NYSERDA programs, C-PACE, Local Law 97, incentive stacking)
   - Triple net zero infrastructure (district energy, water reuse, data centers and the grid)
   - Modular and offsite construction (factories, codes, labor, cost and speed)
3. Pick the one development that Aundre is best placed to comment on, and write 600 to 900
   words in his first person voice: what happened, why it matters to owners, developers or
   cities in New York, and what he is doing about it (AoRa, IncentEdge, CityLens, Modular
   Midrise, automated permitting). End with one line inviting contact via a `data-mail` link
   with a specific subject.
4. Add the body HTML as `content/posts/<slug>.html` (paragraphs, `<h2>` sections, one optional
   `<blockquote>`; same markup as `dob-made-it-policy.html`) and an entry in `content/posts.json`
   (`slug`, `date` = today, `title`, `summary` under 25 words, `tag` = pillar, `description`
   under 160 characters).
5. Build, commit, push the branch. Do not open or merge into `main`.
6. Send Aundre one message: title, two line summary, the sources used, the branch compare link
   `https://github.com/aundre1/aundreoldacre-com/compare/main...blog/draft-YYYY-MM-DD`, and
   the question "Publish this post?" If he approves in the conversation, fast forward `main`
   to the branch and push; if he asks for edits, make them on the branch first.

## Gallery batch task (monthly, runs on Aundre's PC)

1. Read `content/gallery.json`; every `source` there is already used, so skip it.
2. Look through `D:\Documents\Pictures\Dre` and `D:\Documents\Pictures\Events` and shortlist
   8 to 12 new photos. Favor: athletics (UVA track, soccer, basketball), DJ Deluxe and VMIX,
   career and industry events, family milestones, travel. Skip: shirtless photos, Halloween
   costumes, ID cards other than the Morgan Stanley badge already used, photos where Aundre
   is not visible or identifiable, blurry or tiny images, anything with children who are not
   family, and anything that could embarrass someone else in the frame.
3. Build a numbered contact sheet and save it to
   `D:\CoWork\Businesses\AoRa\Deliverables\aundreoldacre-site\gallery-review\YYYY-MM\`
   along with a list of proposed album and caption per number. Captions describe only what is
   visible or what the file or folder name states; never guess names or events.
4. Send Aundre the contact sheet and ask "Which of these can go live?" Nothing is added until
   he answers.
5. For approved numbers only: convert to WebP (longest side 1600 px, quality 80) into
   `assets/gallery/<slug>.webp`, append entries to `content/gallery.json` with `source` and
   `approved` = today, build, commit to `main` and push (his answer is the approval).
   Albums: `athletics`, `dj`, `career`, `life`.
