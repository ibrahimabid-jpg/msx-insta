# MSX Instagram agent

Three posts a day about the Muscat Stock Exchange, made and published without you touching anything.

```
 Claude scheduled task (09:10, 15:45, 19:50 Muscat)          GitHub (your public repo)              Instagram
 ───────────────────────────────────────────────          ─────────────────────────            ─────────
 1. scripts/msx_snapshot.py   live MSX data -> JSON
 2. researches disclosures and news
 3. writes posts/<id>/post.json
 4. scripts/render_post.py    -> slide JPEGs + caption
 5. scripts/check_post.py     -> facts and rules pass
 6. git push  (auto)  or  pull request (approval)  ──►  "Publish to Instagram" Action  ──►  carousel is live
                                                        saves published.json + link
```

Claude is the agent: it gathers the data, writes the post, designs the slides and checks its own work. GitHub holds the history and does the final step: it calls Instagram's API with your token, which Claude never sees.

## What you need

| Thing | Cost |
| --- | --- |
| An Instagram professional account (Business or Creator) | free |
| A GitHub account and one **public** repo (Instagram downloads the images from it) | free; Actions minutes are free on public repos |
| A Meta developer app (gives the API token) | free |
| A paid Claude plan (scheduled tasks) | your existing plan |

## One-time setup (about an hour)

### 1. Instagram
In the Instagram app: Settings → Account type and tools → Switch to professional account.

### 2. GitHub repo
Create a new **public** repository (for example `msx-insta`) and upload everything in this folder, including the hidden `.github` folder. Or ask Claude: "push the MSX kit to my GitHub repo <name>".

### 3. Meta app and token
1. Go to <https://developers.facebook.com/apps>, click **Create app**, and choose the use case for managing content on Instagram (the Instagram API).
2. In the app: **Instagram → API setup with Instagram business login**.
3. Add your Instagram account and click **Generate token** next to it, then log in to Instagram.
4. Copy the token. It lasts 60 days; the refresh workflow below renews it.

Treat this token like a password: paste it only into GitHub secrets, never into a chat.

### 4. GitHub secrets
In the repo: **Settings → Secrets and variables → Actions → New repository secret**.

| Secret | Value |
| --- | --- |
| `IG_ACCESS_TOKEN` | the token from step 3 |
| `IG_USER_ID` | from step 5 |
| `GH_PAT` | only for a 60-day token starting `IG`: a [fine-grained token](https://github.com/settings/personal-access-tokens) for this repo with **Secrets: Read and write**, so it renews itself. Not needed for a system-user token starting `EAA`, which never expires |

### 5. Get your Instagram user ID
Repo → **Actions → Check Instagram token → Run workflow**. Open the run; it prints `user_id`. Save it as the `IG_USER_ID` secret.

### 6. Your brand
Edit `config.json`: `brand_name`, `brand_name_ar`, `handle`, colours. Leave `"mode": "approval"` for the first two weeks.

### 7. Test once
Repo → **Actions → Publish to Instagram → Run workflow**, and enter a post folder Claude made for today. Check Instagram. (Publishing the 10 December sample would post an old recap; delete it after if you use it as a test.)

### 8. Turn on the agent
Create three **scheduled tasks** in Claude (sidebar → Scheduled → New task), each running every day, time zone Asia/Muscat:

| Name | Time | Prompt |
| --- | --- | --- |
| MSX before the bell | 09:10 | see below, `SLOT=before-the-bell` |
| MSX closing bell | 15:45 | `SLOT=closing-bell` |
| MSX kahwa explainer | 19:50 | `SLOT=kahwa-explainer` |

Prompt (change the slot and the repo):

```text
Run the MSX Instagram agent with SLOT=closing-bell.
Repo: ibrahimabid-jpg/msx-insta. If it is not attached to this session, attach it with push access, clone it and cd into it.
Then follow prompts/run_slot.md in that repo exactly, using SLOT=closing-bell.
```

Or just tell Claude: "turn on the schedule".

## Every day

- **Approval mode** (start here): each run opens a pull request with the slides. Open it in the GitHub mobile app, look at the images, tap **Merge**. Instagram gets it a minute later. Close the pull request to skip a post.
- **Auto mode**: after two weeks with no wrong numbers, set `"mode": "auto"` in `config.json`. Claude then pushes straight to `main` and the post goes live without you.
- **Something failed**: Claude opens a GitHub issue titled "Needs review" instead of posting a guess.
- **Change how posts are written**: edit `house_rules.md` or `prompts/run_slot.md`. Every run reads them fresh.

## Run it on your own computer

```bash
pip install -r requirements.txt
python -m playwright install chromium
python scripts/msx_snapshot.py                         # data/latest.json
mkdir -p posts/test && cp data/latest.json posts/test/snapshot.json
cp posts/2026-12-10-closing-bell/post.json posts/test/  # then edit it
python scripts/render_post.py posts/test --strict
python scripts/check_post.py posts/test
python scripts/publish_instagram.py posts/test --dry-run
```

## Files

| Path | What it is |
| --- | --- |
| `scripts/msx_snapshot.py` | reads MSX Market Watch (headless Chrome) and RSS feeds into one JSON file |
| `scripts/render_post.py` | turns `post.json` + snapshot into 1080x1350 JPEG slides, `caption.txt`, `alt.txt` |
| `scripts/check_post.py` | fails on bad references, advice wording, missing disclaimer, Instagram limits |
| `scripts/publish_instagram.py` | publishes a post folder (single image or carousel) through the Instagram API |
| `scripts/msx_refs.py` | number references and formats shared by the scripts |
| `templates/slide.html.j2` | the slide design (newspaper style) |
| `config.json` | brand, colours, mode |
| `house_rules.md` | editorial and compliance rules the agent follows |
| `POST_FORMAT.md` | how to write `post.json` |
| `prompts/run_slot.md` | the agent's step-by-step playbook |
| `.github/workflows/publish.yml` | publishes new posts pushed to `main` |
| `.github/workflows/refresh-token.yml` | renews the Instagram token on the 1st and 15th |
| `.github/workflows/check-token.yml` | prints your Instagram user ID |
| `posts/2026-12-10-closing-bell/` | a complete sample post built from real MSX data |

## Troubleshooting

| Message | Fix |
| --- | --- |
| `answered 404; the image must be public` | The repo is private. Make it public, or host images elsewhere and set `IMAGE_BASE_URL`. |
| `Invalid OAuth access token` / `Session has expired` | Generate a new token (step 3) and update `IG_ACCESS_TOKEN`; add `GH_PAT` so it renews itself. |
| `content is N px too tall` | Too much on one slide: cut words or rows. |
| `MSX page did not return index data` | The MSX site was slow; run again. |
| `Application request limit reached` | Instagram allows 50 API posts per 24 h; 3 a day is far below it. Wait and retry. |

MSX data is delayed 15 minutes and is © Muscat Stock Exchange; credit it on every post and read MSX's terms before you monetise. Posts are education, not investment advice.
