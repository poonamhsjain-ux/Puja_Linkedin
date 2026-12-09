# Daily LinkedIn post playbook

Each morning a scheduled Claude run follows this file to write one post, generate its infographic, store the image in this repo, and schedule it on Buffer for **8:30 AM IST** on Puja Singhvi's personal LinkedIn profile.

## Fixed IDs

| What | Value |
|---|---|
| Buffer organization | `6b18c345e0b52fda53a79b17` ("My organization") |
| Buffer channel (LinkedIn profile "Puja Singhvi, PhD") | `6b18c63b5ead0a865d65d0c7` |
| Repo | `poonamhsjain-ux/Puja_Linkedin`, branch `main` (must be public) |
| Raw image URL pattern | `https://raw.githubusercontent.com/poonamhsjain-ux/Puja_Linkedin/main/posts/<folder>/image.png` |

## Absolute rules

- **Never use em dashes** anywhere: post text, image text, commit messages. Use a colon, comma, full stop or parentheses instead. Check with `grep -cP "\x{2014}" post.md` (and the same on image.html) before posting; the count must be 0.
- Every number, tag name and equation must be correct. If you are not certain of a value (experimental gap, VASP tag, citation), verify it with a web search or leave it out. A wrong number on her profile costs more than a missing one.
- One post per day. If a post folder for today's IST date already exists in `posts/` and `posted.csv` has a Buffer id for it, stop: it is already done.

## Voice and format (match the DFT example in `posts/2026-12-08-what-does-dft-calculate/post.md`)

- Author: Puja Singhvi, PhD in computational materials science (TU Dresden), incoming PhD fellow in MSE at UT Dallas. Audience: grad students, PhD applicants and researchers in computational chemistry and materials science.
- First line: the headline in Unicode bold. Generate it with `python3 tools/bold.py "Headline here"`.
- Open by naming a common misconception or a concrete failure a practitioner hits.
- Short paragraphs and single-line statements. Technical, precise, confident. No hype words, no emojis, no "Let's dive in", no questions to the reader as filler.
- Use Unicode subscripts and symbols (ρ(r), εᵢ, ∇, Δ, C₆, R⁻⁶) rather than LaTeX.
- Include at least one concrete number (a benchmark gap, an energy, a spacing) and, where relevant, the practical code-level handle (VASP tag, output file).
- Lists as plain lines (no bullet glyphs needed), as in the example.
- Close with a one or two line takeaway on how to interpret results correctly.
- Last line: 4 to 5 hashtags, always including `#ComputationalChemistry`.
- Length: 1,300 to 2,600 characters (LinkedIn limit is 3,000).

## Topics

**Ready-made posts first.** If any folder `posts/queued-*` exists (Puja or Claude can drop a finished `post.md` + `image.png` there), take the alphabetically first one, rename it to `posts/<today>-<slug>` with `git mv`, check it against the absolute rules, and publish it as is. Skip writing and rendering.

Otherwise take the first unchecked item in `topics.md`, then tick it (`- [x]`). If none are left, pick a new topic in the same space that does not repeat anything in `posted.csv`, and add it to `topics.md` as ticked.

## Image (infographic)

1. Create `posts/<YYYY-MM-DD>-<slug>/image.html` linking `../../tools/base.css`. Use `posts/2026-12-09-vdw-dispersion/image.html` (or any earlier post folder) as the reference layout: a `.canvas` div holding `.hero` (h1 with one `.hl` highlighted phrase plus a one-line subtitle), 3 to 5 `.panel` blocks each with a `.pill` title, and the `.footer` with 4 hashtags and "Puja Singhvi, PhD". Available components: `.row` (side-by-side panels), `.eq`, `.chips/.chip`, `.tiles/.tile`, `table`, `.warn`, `.good`, inline SVG diagrams.
2. Vary the layout from day to day (table one day, tiles or a diagram another), but keep the colours and fonts of `base.css`.
3. Render: `python3 tools/render.py posts/<folder>/image.html posts/<folder>/image.png`. It produces a 2160x2700 PNG (4:5 portrait). If it reports OVERFLOW, cut text and re-render.
4. Open the PNG with the Read tool and look at it. Fix overlaps, clipped text, cramped or very empty areas, then re-render. Image text must match the post's numbers exactly.

## Publish steps

1. Write `posts/<folder>/post.md` (exact text to post, nothing else).
2. Commit `post.md`, `image.html`, `image.png`, the `topics.md` tick, and push to `main`.
3. Buffer `upload_asset` with organizationId above, the raw image URL, name `image.png`. If status is `processing`, poll `list_assets` until `ready` (wait a few seconds between checks). If the raw URL is not yet served (GitHub can lag a minute after push), wait and retry.
4. Buffer `create_post`: channelId above, `schedulingType: automatic`, text = contents of `post.md`, assets `[{image: {id, metadata: {altText}}}]` with a one-sentence alt text describing the infographic.
   - If current IST time is before 08:30, use `mode: customScheduled` and `dueAt: <today>T08:30:00+05:30`.
   - If it is already 08:30 IST or later, use `mode: shareNow`.
5. Append a line to `posted.csv`: `date,folder,title,buffer_post_id,status`. Commit and push.

## If something fails

Do not post anything partial (never post text without its image, never post a half-checked image). Leave the files committed, write the reason in `posted.csv` with status `failed`, and send Puja a short message explaining what failed and what she can do.
