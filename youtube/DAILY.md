# Rushkar Technology – daily YouTube Short (procedure)

This is the checklist the daily scheduled Claude run follows. Standing approval from the owner (2026-12-07, "publish kri dejo daily tmari rite"): publish daily without waiting.

## Channel
- YouTube channel: **Rushkar Technology** (connected through the Windsor.ai connector, connector id `youtube`, account `165562`).
- Audience: business owners and startup founders (USA, UK, Australia, India) who buy websites, apps, AI and cloud work, plus developers. Language: **English**.
- Goal: one useful, trending IT Short a day that people search for and share, with a soft link to rushkar.com.

## Rules that never change
1. **Auto-publish is approved by the owner.** Upload as `public` only after every quality check passes (facts verified by 2 sources, frames checked, title lint OK). If any check fails or a fact can't be verified, upload `private` instead and ask the owner. Routine comment replies (thanks, simple tech questions) are posted directly; anything about prices, quotes, hiring, complaints, criticism of Rushkar, legal, or a sales lead is NOT replied to - list it for the owner.
2. **No invented facts or numbers.** Every claim comes from a source found today (search) or is common, checkable knowledge. Name versions/dates exactly. If unsure, leave it out.
3. **No claims about Rushkar** (years, project counts, client results) unless the owner confirmed them in chat.
4. No other company's logo, no copyrighted music, no faces of real people.
5. Topics must not repeat anything in `history.json` from the last 60 days.

## Steps
1. **Set up**: attach repo `UtsavRT/rushkar-social` with push access, clone it, `git checkout youtube`, run `youtube/setup.sh`.
2. **Pick today's topic** (WebSearch, last 7 days): AI tools for business and developers, web development (frameworks, browsers, Core Web Vitals, SEO), mobile apps (iOS/Android/.NET MAUI/Flutter), cloud and DevOps, cybersecurity incidents and simple protections, software careers. Prefer news a business owner can act on. Verify with two sources.
3. **Write the script** `youtube/scripts/YYYY-MM-DD-slug.json` (same shape as `scripts/2026-12-07-inp.json`):
   - 5–6 scenes, 35–50 seconds of speech (about 100–125 words).
   - Scene 1 = hook. Write 5 hooks, score them with the yt-script skill's `hookscore.py` (skill `yt-script`), use the best one scoring 70+ (STRONG). No fake urgency, no unprovable "most people".
   - Scenes use `head` (2–6 words), optional `sub`, `bullets` (max 3, ≤26 characters each), `code` (max 6 short lines), `big` stat, `tag`, `highlight`.
   - Last scene: one ask (comment a keyword, or follow) + rushkar.com on the end card.
4. **Title, description, tags** (skills `yt-package` + `yt-seo`):
   - Title ≤ 60 characters before " #shorts", contains the search phrase, a number or a name, max 2 all-caps words. Lint with `title.py`.
   - Description: first 2 lines answer the search query; then what's in the Short; then "Rushkar Technology builds web, mobile and AI apps: https://rushkar.com"; then 3–5 hashtags incl. #shorts.
   - Tags: 8–15, real search phrases, spellings, tool names.
5. **Render**: `cd youtube && python3 engine/make_short.py scripts/X.json videos/X.mp4` (≈3 min). Pull 6 frames with ffmpeg and look at them: text must not overflow, no empty scene, captions readable.
6. **Host**: commit the script + video + history update, push branch `youtube`. Video URL:
   `https://raw.githubusercontent.com/UtsavRT/rushkar-social/youtube/youtube/videos/X.mp4`
7. **Upload public**: Windsor `execute_action` → connector `youtube`, action `upload_video`, params: video_url, title, description, tags, `category_id` "28" (Science & Technology), `made_for_kids` false, `privacy_status` "public" (or "private" if a check failed). Save the returned video id in `history.json`.
8. **Comments**: Windsor `get_data` (youtube, fields comment_id, comment_text, comment_author, comment_video_id, comment_published_at, comment_reply_count, last 7 days). Skip ids in `history.json → replied_comments`. Draft replies with the `yt-comment` rules: triage (questions, corrections, praise, bait = no reply), under 30 words, answer first, no promises of videos, no emoji.
9. **Post routine replies** with `reply_to_comment`; add ids to `replied_comments`; set the video's `status` to "published"; commit and push.
10. **Report to the owner** (SendUserMessage + push notification, romanized Gujarati): the live link, topic + sources, title, replies posted, comments held for them, and on Mondays the weekly insight. If they ask for a change, use `update_video_details` (or set it private).
11. **Mondays**: before step 2, read the last 7 days of views, average_view_percentage, likes, subscribers_gained per video (Windsor). Name the best and worst Short and one change to try this week (yt-audit / yt-retention approach). Include it in the message.


## Case-study Shorts (added 2026-12-07)
`casestudy_queue.json` holds 8 pre-rendered Shorts made from rushkar.com/portfolio.aspx (already fact-checked; do not re-render unless broken). The Windsor plan allows **1 YouTube upload per day** (resets at midnight Pacific). So:
- If the last uploaded video in `history.json` has `kind` "trending" and the queue still has a "queued" item: today, upload the next queued case study (its JSON has title, description, tags; URL = raw GitHub link of its `video`), public, category 28. Do NOT make a trending video today. Mark it "published" with its youtube_id in the queue AND add it to history.json with `kind` "casestudy".
- Otherwise: make the normal trending Short (`kind` "trending").
- After the day's upload, try a second upload of the other kind; if Windsor says the daily limit is reached, stop - it waits for the next run.
- When the queue is empty, it is trending every day.

## Playlists (created 2026-12-07)
After every upload, Windsor `add_video_to_playlist`:
- trending Short → `PLVbGba1UuNYU` ("Daily Tech Tips (Shorts)")
- case study → `PLOea7tzm8yC4` ("Project Case Studies: How We Built It")
