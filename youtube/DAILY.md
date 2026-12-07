# Rushkar Technology – daily YouTube Short (procedure)

This is the checklist the daily scheduled Claude run follows. The owner approves every publish.

## Channel
- YouTube channel: **Rushkar Technology** (connected through the Windsor.ai connector, connector id `youtube`, account `165562`).
- Audience: business owners and startup founders (USA, UK, Australia, India) who buy websites, apps, AI and cloud work, plus developers. Language: **English**.
- Goal: one useful, trending IT Short a day that people search for and share, with a soft link to rushkar.com.

## Rules that never change
1. **Nothing goes public without the owner's "yes" in chat.** Upload as `private`. Comment replies are drafts until approved.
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
7. **Upload private**: Windsor `execute_action` → connector `youtube`, action `upload_video`, params: video_url, title, description, tags, `category_id` "28" (Science & Technology), `made_for_kids` false, `privacy_status` "private". Save the returned video id in `history.json`.
8. **Comments**: Windsor `get_data` (youtube, fields comment_id, comment_text, comment_author, comment_video_id, comment_published_at, comment_reply_count, last 7 days). Skip ids in `history.json → replied_comments`. Draft replies with the `yt-comment` rules: triage (questions, corrections, praise, bait = no reply), under 30 words, answer first, no promises of videos, no emoji.
9. **Ask the owner** (SendUserMessage + push notification), in this order: the YouTube Studio link of the private video, title, first 2 description lines, tags, and the comment drafts numbered. End with: **"Reply 'publish' to make it public and post the replies, or tell me what to change."**
10. **Only after the owner says yes in this chat**: `update_video_details` with `privacy_status` "public"; post each approved reply with `reply_to_comment`; add the comment ids to `replied_comments`; set the video's `status` to "published"; push.
11. **Mondays**: before step 2, read the last 7 days of views, average_view_percentage, likes, subscribers_gained per video (Windsor). Name the best and worst Short and one change to try this week (yt-audit / yt-retention approach). Include it in the message.
