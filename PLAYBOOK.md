# Daily LinkedIn post playbook

Each day a scheduled Claude run (5:05 PM IST) follows this file to write one post, generate its infographic, store the image in this repo, and schedule it on Buffer for **6:00 PM IST** (her best-performing time) on Puja Singhvi's personal LinkedIn profile.

## Fixed IDs

| What | Value |
|---|---|
| Buffer organization | `6b18c345e0b52fda53a79b17` ("My organization") |
| Buffer channel (LinkedIn profile "Puja Singhvi, PhD") | `6b18c63b5ead0a865d65d0c7` |
| Repo | `poonamhsjain-ux/Puja_Linkedin`, branch `main` (must be public) |
| Raw image URL pattern | `https://raw.githubusercontent.com/poonamhsjain-ux/Puja_Linkedin/main/posts/<folder>/image.png` |

## Absolute rules

- **Every post, all three formats, ends with the contact block from `tools/links.txt`** (website, WhatsApp, Topmate), pasted exactly, on its own lines just before the hashtags.

- **Never use em dashes** anywhere: post text, image text, commit messages. Use a colon, comma, full stop or parentheses instead. Check with `grep -cP "\x{2014}" post.md` (and the same on image.html) before posting; the count must be 0.
- Every number, tag name and equation must be correct. If you are not certain of a value (experimental gap, VASP tag, citation), verify it with a web search or leave it out. A wrong number on her profile costs more than a missing one.
- One post per day. If `posted.csv` already has a row for today's IST date whose status starts with `scheduled` for 18:00 or that was posted at or after 17:00 IST, stop: today's post is already handled. (Rows marked `posted` earlier on 2026-12-09 were test posts.)

## Voice and format for technical posts (match the DFT example in `posts/2026-12-08-what-does-dft-calculate/post.md`)

- Author: Puja Singhvi, PhD in computational materials science (TU Dresden), incoming PhD fellow in MSE at UT Dallas. Audience: grad students, PhD applicants and researchers in computational chemistry and materials science.
- First line: the headline in Unicode bold. Generate it with `python3 tools/bold.py "Headline here"`.
- Open by naming a common misconception or a concrete failure a practitioner hits.
- Short paragraphs and single-line statements. Technical, precise, confident. No hype words, no emojis (except in the contact block), no "Let's dive in", no questions to the reader as filler.
- Use Unicode subscripts and symbols (ρ(r), εᵢ, ∇, Δ, C₆, R⁻⁶) rather than LaTeX.
- Include at least one concrete number (a benchmark gap, an energy, a spacing) and, where relevant, the practical code-level handle (VASP tag, output file).
- Lists as plain lines (no bullet glyphs needed), as in the example.
- Close with a one or two line takeaway on how to interpret results correctly.
- Last line: 4 to 5 hashtags, always including `#ComputationalChemistry`.
- Length: 1,300 to 2,600 characters (LinkedIn limit is 3,000).

## Safety checks (added 2026-12-11)

- Before choosing a topic or a queued post, call Buffer `list_posts` for the personal channel (status sent and scheduled, last 3 days). If a post for today's IST date already exists there, stop. If a queued post's text already went out on an earlier day, rename its folder to that date, log it in `posted.csv`, and move on to the next item.
- Commit and push the `git mv` of the queued folder (or the new post folder) **before** calling Buffer, and push `posted.csv` right after `create_post`. If a push fails, retry once, then message Puja.

## Rotate three post types

Look at the most recent post folder in `posts/` (by date, ignoring `queued-*`) and which stylesheet its `image.html` links:
- `square.css` (technical infographic) -> today is a **resource post** (`handwritten.css`).
- `handwritten.css` (resource list) -> today is a **meme** (`meme.css`).
- `meme.css` (meme) -> today is a **technical post** (`square.css`).

**Ready-made posts first.** If any folder `posts/queued-*` exists, take the alphabetically first one, rename it to `posts/<today>-<slug>` with `git mv`, check it against the absolute rules (including re-opening every link), and publish it as is. Skip writing and rendering. (A queued post replaces whichever type was due.)

**Technical post topic:** the first unchecked item in `topics.md`, then tick it. If none are left, pick a new topic in the same space that does not repeat anything in `posted.csv` and add it as ticked.

**Resource post topic:** the first unchecked item in `resources.md`, then tick it.

**Meme idea:** the first unchecked item in `memes.md`, then tick it.

## Resource posts (handwritten style)

Modelled on Puja's "Free Certified Courses" post (`style-references/free-certified-courses.png`), which reached 500 to 1,000 likes.

- 6 to 8 items, each genuinely free (or with a free tier stated plainly), each with its official link. Prefer the official site over aggregators, and never link a page you have not opened today with WebFetch.
- Every count and claim (entries, courses, prices, deadlines) must come from the source page or the database paper; if a number cannot be confirmed, leave it out.
- Post text: the bold headline, one or two lines of hook, then a numbered list where each item has one line of what it is good for and the full `https://` link on its own line. Then a short "Where to start" or "Suggested order" block, one practical tip, and a one-line engagement question. 4 to 5 hashtags.
- Image: `posts/<folder>/image.html` linking `../../tools/handwritten.css`. Use `posts/2026-12-10-free-materials-databases/image.html` (or the latest handwritten post) as the reference: doodle dashes and an underlined two-colour title on one line, a byline, a red tip box, numbered coloured items (name underlined, short link underneath, outlined badge on the right), and a black rounded "Start here" or "Suggested order" box at the bottom. Keep the title to one line (about 30 characters).

## Memes

Puja's memes are among her highest-reach posts (her Reviewer 2 meme reached about 40k impressions). References: `style-references/meme-*.png`. Layouts live in `tools/meme.css`:
- **chat** (`.canvas.chat`): dark messenger screenshot. Use `posts/2026-12-11-meme-reviewer-2-minor-revision/image.html` as the reference. 6 to 9 short messages, the last one a lone 🙂 or a one-word reply. Never copy a real app's logo or name.
- **list** (`.canvas.listmeme`): 3 to 4 "Label: value" rows with a deadpan last row, and a scene panel below drawn in SVG (round-head character at a laptop, sticky notes, mug, poster, box with jokey text).
- **journey** (`.canvas.journey`): a title, then 3 to 4 `.stage` rows (when + emoji circle, a round-head SVG character whose look degrades, a quote), punchline last.

Rules:
- Original jokes only, aimed at PhD students and computational chemists. Do not mock real, named people or institutions. Keep technical details correct.
- Emojis go in `<span class="e">` so they render in colour.
- Caption is SHORT: one line that sets up or echoes the joke, optionally one engagement line ("Tag the friend who..."), then 4 to 5 hashtags. No explanation of the joke, no long story, no first-person confession unless the meme is clearly about a shared experience. Puja dislikes long captions on memes.
- Image must be readable on a phone: chat text 30px+ at 1080 wide, no clutter.
- Do not use the same layout twice in a row (check the last meme folder).

## Technical posts: image (square infographic)

Puja's best posts (500 to 1,000 likes) use dense, colourful, **square** infographics. Examples are in `style-references/` (look at them with the Read tool before designing). Match that look; the old portrait style in `tools/base.css` is retired because it looked flat and the 4:5 shape cropped badly.

1. Create `posts/<YYYY-MM-DD>-<slug>/image.html` linking `../../tools/square.css`. Use `posts/2026-12-09-dft-plus-u/image.html` as the reference layout:
   - `.top`: a huge condensed `.title` (Oswald, uppercase, navy with one `.hl` blue phrase), a `.sub` line with a small icon, and an `.art` SVG on the right (a 3D-looking molecule, orbital, density blob, etc. built with radial gradients).
   - A two-column `.grid` of 4 `.card`s, each with a coloured header bar (`c-navy`, `c-green`, `c-red`, `c-purple`), then one full-width card (often `c-blue light` for "In VASP" / "How to do it").
   - Use the visual vocabulary of the references: `.ilist` with round `.ico ok` (check), `.ico no` (cross), `.ico info`, `.ico num` icons; `.eq` equations; `.code` blocks; `.callout`; small bar charts or chips with big Oswald numbers; inline SVG diagrams.
   - Bottom `.banner` (navy, lightbulb icon, white `.t1` takeaway plus gold `.t2` line) and the `.tags` bar ending with "Puja Singhvi, PhD".
1b. **Real visuals are required (added 2026-12-13).** Every technical post must carry at least two code-built visuals, made with `tools/viz.py` from a `make_viz.py` script saved in the post folder: real computed graphs (convergence curves, band structures, DOS, energy vs parameter, occupation or potential curves), glossy 3D surfaces (`surface3d`: densities, bands with the Fermi level, energy landscapes), or shaded ball-and-stick structures (`ball_and_stick`, from ASE: molecules, bulk cells, slabs). Reference: `posts/2026-12-14-smearing-metals/` (or `queued-03-smearing-metals/` if not yet posted). Rules:
   - The data must be real: computed in `make_viz.py` (tight-binding or analytic models are fine, ASE structures are fine) or copied from a cited source. Never draw a curve by hand to look like data.
   - Anything from a model must say so on the image (a small "MODEL" tag on the card) and in the post ("here is a model ... computed with each scheme").
   - Numbers quoted in the post and captions must come from the script output (write them to `viz_numbers.json`).
   - Plots go in cards as `<img class="plot" src="viz_*.png">` with a one-line caption under each. Use `legend="top"` so legends never cover curves, and wide figures (about 5.3 x 2.7 inches) so text stays readable.
   - A 3D surface or ball-and-stick render makes the best hero `.art` in the top right.
   - Keep the script runtime under 3 minutes. Install missing packages first: `pip install --break-system-packages ase scipy`.
2. Fill the square: no large empty areas, no text smaller than about 14px at 1080 wide. Vary the diagrams and charts from day to day but keep the palette, fonts and structure.
3. Render: `python3 tools/render.py posts/<folder>/image.html posts/<folder>/image.png`. It produces a 2160x2160 PNG. If it reports OVERFLOW, cut text and re-render.
4. Open the PNG with the Read tool and look at it. Fix overlaps, clipped or overflowing labels, cramped or empty areas, then re-render. Image text must match the post's numbers exactly.

## Publish steps

1. Write `posts/<folder>/post.md` (exact text to post, nothing else).
2. Commit `post.md`, `image.html`, `image.png`, the `topics.md` tick, and push to `main`.
3. Buffer `upload_asset` with organizationId above, the raw image URL, name `image.png`. If status is `processing`, poll `list_assets` until `ready` (wait a few seconds between checks). If the raw URL is not yet served (GitHub can lag a minute after push), wait and retry.
4. Buffer `create_post`: channelId above, `schedulingType: automatic`, text = contents of `post.md`, assets `[{image: {id, metadata: {altText}}}]` with a one-sentence alt text describing the infographic.
   - If current IST time is before 18:00, use `mode: customScheduled` and `dueAt: <today>T18:00:00+05:30`.
   - If it is already 18:00 IST or later, use `mode: shareNow`.
5. Append a line to `posted.csv`: `date,folder,title,buffer_post_id,status`. Commit and push.

## If something fails

Do not post anything partial (never post text without its image, never post a half-checked image). Leave the files committed, write the reason in `posted.csv` with status `failed`, and send Puja a short message explaining what failed and what she can do.
