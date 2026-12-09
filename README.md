# Puja_Linkedin

Automated LinkedIn posting for Puja Singhvi, PhD: Claude writes the post and builds the infographic, the image is stored here, and Buffer publishes it at 6:00 PM IST.

- `PLAYBOOK.md`: the instructions the daily Claude run follows
- Posts rotate daily: technical square infographic (`topics.md`) -> handwritten resource list with links (`resources.md`) -> meme (`memes.md`)
- `topics.md` / `resources.md` / `memes.md`: backlogs (edit freely; first unchecked item goes next)
- `posts/queued-*`: drop a finished `post.md` + `image.png` here to have it posted next, ahead of the backlog
- `posts/<date>-<slug>/`: everything that was posted
- `posted.csv`: log with Buffer post ids
- `style-references/`: Puja's best-performing images, the look to match
- `tools/`: square infographic style (`square.css`), handwritten style (`handwritten.css`), memes (`meme.css`), fonts in `fonts/`, old portrait style (`base.css`), renderer (`render.py`), Unicode bold headline helper (`bold.py`)
