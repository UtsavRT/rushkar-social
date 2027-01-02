# Rushkar Technology – daily YouTube Short (procedure)

This is the checklist the daily scheduled Claude run follows. Standing approval from the owner (2026-12-07, "publish kri dejo daily tmari rite"): publish daily without waiting.

## OWNER RULES 2026-12-17 - read first; these override every section below and the scheduled task prompt
Owner (chat, 2026-12-17): "make sure no duplicate, keep it unique", "fix today's mistakes, make each new video better than the last, do it yourself like an expert", "daily latest trend in AI, software and digital marketing".

### A. Never post anything twice
1. Start of run: `git pull`, read history.json. If a video for today's date (IST) already exists, do NOT make or upload another one. Only finish the steps of that entry whose id field is still null; never redo a step whose id is set.
2. Right before EVERY external post (YouTube upload, playlist add, Buffer post, trial reel, comment reply): `git pull` again and re-check history.json; for Buffer also `list_posts` on that channel for today and skip if a post with the same video or YouTube link exists.
3. Write each returned id into history.json and commit + push IMMEDIATELY after each post (not at the end of the run), so a repeated run or a second session sees it.
4. When the owner approves something in chat, first `git pull` and check what is already done before acting.
5. Trial reels cannot be deleted from here (the Instagram account uses Instagram Login, Windsor cannot delete media), so a duplicate trial reel cannot be undone: check twice.
6. Unique content: no topic, title, hook or headline stat may repeat anything in history.json from the last 60 days; compare titles and topics, not just slugs.

### B. Every video must be better than the last one (lessons log)
Apply every lesson below before rendering. At the end of each run add 1-3 new lessons (what to do better next time) to this list, with the date.
- 2026-12-17: Full video ran 54 s; Devansh's cloned voice is slower than Kokoro (~2.3 words/s). Write 85-100 words in total so the full video is 40-50 s.
- 2026-12-17: Keep Devansh's presenter line at 20 words or fewer (his 19-word line became an 11 s clip). The engine now trims the clip's trailing silence automatically.
- 2026-12-17: The IG cut ran 27 s and ended on the "Follow" card, which broke the loop. Every -ig script now sets `"end_card": false` and uses the hook, 1-2 scenes and a loop line that ends mid-sentence and leads into the hook ("...because"), 18-25 s in total.
- 2026-12-17: Title and on-screen hook repeated the same words (title.py duplicate warning). Title = the search phrase; hook text on screen = the stake/emotion in other words.
- 2026-12-17: The CTA scene was nearly empty. The CTA scene needs head + `sub` ("Free website speed check") + 2 short bullets.
- 2026-12-17: The brand header was hard to read over the bright office background. Fixed in the engine (dark band at the top of presenter scenes).
- 2026-12-17: Always fetch the primary source (company blog, official advisory, release notes) yourself, not only news coverage of it.
- 2026-12-19: Scripts in scripts/casestudies/ sit one folder deeper: media paths must start with "../../videos/casestudies/", not "../videos/" (first render failed on this).
- 2026-12-19: The yellow highlight colours a whole headline LINE that contains the highlight text. Put the highlight words at the start of the headline so line 1 carries them and it does not wrap across lines ("10 phone calls to book?", not "No more 10 phone calls").
- 2026-12-19: Devansh's cloned voice runs ~2.6 s per scene longer than planned on 15-18 word lines; for the -ig cut plan hook + ONE scene + loop line (3 scenes = 30 s, too long; 2 + loop = 23 s).
- 2026-12-20: hookscore STAKES only rises with words like lose/cost/risk/before plus a concrete number or year; write hooks as "Your X could cost you Y in <year>. Which ... before <date>?" (scored 82) instead of news-style "Google is shipping..." (39).
- 2026-12-20: `git add` with a glob that matches gitignored .wav files aborts the whole add silently-ish ("paths are ignored"); add the mp4/json/jpg files by name and check `git log -1` before waiting on the raw URL. Also the first raw URL can 404 for ~1 min after push: poll up to 2 min.
- 2026-12-20: Don't repeat the headline in bullet 1 (scene 2 had head "checks freshness" + bullet "Content freshness"); bullets should add new info (e.g. the date or who it affects).
- 2026-12-21: Queued case-study titles had no number (title.py 'no-number' x). Re-lint every queued title before upload and add a verified figure from the case study itself (e.g. "3 Apps, 1 Backend").
- 2026-12-21: Higgsfield allows at most 6 concurrent jobs; the 7th voice line in one batch failed. Submit voice lines in batches of 6 or fewer, start the presenter clip only after the scene-1 audio is done.
- 2026-12-21 (Monday review, last 7 days): the surprising-number hook "Bots made 60%" (374B0QwWsWM) was the only video with shares and subs (YouTube 179 views, 110% avg viewed, 4 shares, 7 subs; IG follower reel 367 views, 6 shares). Presenter Reels (267-367 views) beat non-presenter ones (66-108). Follower Reels via Buffer beat trial reels 5-60x (367 vs 20/6, 267 vs 51). Next trending days: lead with one surprising number from the primary source; presenter wins and Higgsfield balance is 778, so use 720p for the presenter clip on trending days (keep the run at 100 credits or less).
- 2026-12-22: The 720p presenter clip took ~20 minutes at Higgsfield (480p took ~5-10). Start the presenter clip right after the scene-1 voice line finishes and do the comment checks/caption drafting while it renders; never block on it with sleeps > 5 min.
- 2026-12-22: Six voice lines of 14-21 words plus the presenter scene landed at 50.0 s (just over). Trimming leading silence only saved 0.1 s because the engine pads scenes; keep the total at 90-95 words for six scenes (or 5 scenes at ~100 words).
- 2026-12-22: When no official advisory exists (e.g. a GitHub abuse campaign), use the outlet that did the original reporting plus one that independently checked raw data (here ShiftDelete via the GitHub API) and put the exact on-screen number on the source tag ("GitHub API data, Dec 19").
- 2026-12-23: The Higgsfield presenter clip can come back longer than its audio (12.05 s for a 9.5 s line) with a 1.6 s pause between sentences. Always print the clip's audio envelope before rendering and cut any silence > 0.5 s with an ffmpeg trim/concat jump cut (no new credits needed).
- 2026-12-23: Seven voice lines totalling 90 words still rendered 52 s because of the presenter pause and an 18-word scene (10.3 s). Keep every non-presenter line at 15 words or fewer; check per-line wav lengths (sum + 1 s gaps + 2.2 s end card must be <= 49 s) before rendering.
- 2026-12-23: A 4-word CTA headline wrapped to a lone word ('Fix / it'). Keep CTA heads at 3 words or under ~16 characters so they fit on one line.
- 2026-12-24: Headlines with a date ('Patches stop Dec 31', 'No fixes after Dec 31', 'Check before Dec 31') wrapped to a lone '31'. Keep every headline at 16 characters or fewer, or put the date in the tag/bullet instead, and check frames before the first commit.
- 2026-12-24: When the primary stats page is JS-rendered (wordpress.org/about/stats), read the number from two independent outlets that quote it with dates and round down on screen (52%, 'about half' in speech); never show a decimal you could not see on the primary.
- 2026-12-24: Total speech of 91 words with a 10 s presenter clip landed at 48.1 s; the engine already trims wav lead/trail silence, so estimate length from trimmed wavs + 0.18 s gaps + 2.2 s end card, not raw wav lengths.
- 2026-12-25: Measure presenter-clip pauses at -35dB, not -40dB: the 720p clip's 1.5 s pause read as 0.55 s at -40dB (room noise) and the first jump cut left 1.2 s of dead air. Cut between the -35dB silence_start + 0.15 s and silence_end - 0.1 s.
- 2026-12-25: 85 words of seed_audio still rendered 51.2 s. By default, before the first render, cap inner pauses of non-presenter wavs at 0.22 s and apply atempo=1.04 (no audible change); that gave 49.8 s. Keep the untouched originals in the scratchpad so the step can be redone.
- 2026-12-25: Check that the primary source can be fetched before writing a script around a topic: the Meta Pixel 'automatic events' story lost 10 minutes because Meta's help page was unreadable and outlets gave different dates. If the primary can't be read in 2 tries, switch topics.
- 2026-12-26: The 720p presenter clip invented a sharp 'Rushkar Technology' logo on the wall behind Devansh. Check the background for text in the presenter frame sheet; if it is there, blur that box with ffmpeg (split, crop, boxblur=22:3, overlay at the same x/y, copy audio) instead of paying for a re-generation, and keep the box clear of the head in every frame.
- 2026-12-26: Don't add 'before 2027' to a hook just to lift hookscore STAKES when the topic has no real deadline; use a concrete cost instead ('...and cost you users') - scored 74 honestly.
- 2026-12-26: 83-85 words with no long pauses rendered 43.5 s (below the 49 s cap), so atempo and pause capping are only needed when the trimmed-wav estimate passes 47 s; estimate first, don't apply them by default.
- 2026-12-27: A 6-character big stat ('125,000') overflowed both edges of the frame. Keep `big` at 5 characters or fewer ('125K', '98%'); say the full number in the voice line.
- 2026-12-27: Adding 'Plain background with no text, signs or logos.' to the presenter prompt gave a clean wall (no invented logo, no blur fix needed). Keep it in the prompt. An 18-word presenter line made the 720p quote 84 credits and a 12 s clip; keep the hook line at 15 words or fewer so the clip stays near 9 s and the run well under 100 credits.
- 2026-12-27: Higgsfield balance is now 249.8 (< 300), so per 'Quality step-up' use 480p for the presenter clip until the balance is back at 300+.
- 2026-12-28 (Monday review, Dec 21-27): YouTube views fell to 1-9 per Short (vs 179 for 'Bots made 60%' the week before); only PHP 8.2 (deadline + 'half of WordPress sites') passed 100% avg viewed (146.7%). On IG the follower Reels with a concrete scenario hook won (towing '2 AM breakdown' 247 views, Fake GitHub fix 177, inventory 176) over trending news hooks (62-122); trial reels got 9-108; only 1 share all week and follower_count insight showed 0 new/day (319 total). Next: open trending videos with an everyday scenario the viewer is in right now ('Traffic dropped?') plus a real deadline or number, and keep caption line 1 as that scenario.
- 2026-12-28: The 480p presenter clip cost only 12 credits (vs 84-88 at 720p) and rendered in ~5 min; the whole run used 16.3 credits. The clip again had a 1.16 s mid pause, a 0.62 s pause and a 0.87 s tail at -35dB; a 3-segment trim/concat gave 6.2 s with no pause over 0.4 s. Always cut every pause > 0.5 s, not just the longest.
- 2026-12-28: New-tool topics have no headline number. Reach hookscore 70 with an honest count ('Which 1 question tells you?'); a hypothetical 'Traffic down 20%?' scored 72 but reads like a stat, so don't use it.
- 2026-12-29: Two strong AI stories (Adobe agent-traffic stats Dec 16, Gemini Helium Dec 18) were outside the 7-day window and cost research time. Start with a dated weekly/daily roundup (digestai.news week page, explainx daily, MarketingProfs AI update), drop anything older than 7 days, then fetch the primary.
- 2026-12-29: The 3-sentence presenter hook ('...passwords. About 9,100 are fake. Which ones?') gave a 1.2 s pause before the last sentence at 480p; a 2-segment trim fixed it for free. Expect a pause at every full stop and prefer 2 sentences in Devansh's line.
- 2026-12-29: seed_audio read a 13-word line with a number and a domain ('9,100', 'skills.sh') in 9.8 s (~1.3 words/s, no pauses). Budget ~0.8 s extra for each number or domain in a line, or say them once only (in the hook) and use plain words elsewhere.
- 2026-12-30: YouTube refuses a description with '<' or '>' (HTTP 400 'invalid video description'; 'App Store Connect > App Information' failed). Never use angle brackets in YouTube descriptions; write paths with commas or 'then'.
- 2026-12-30: 87 words with a short 5.6 s presenter clip rendered only 39.3 s. When the presenter line is under 6 s, plan 90-95 words (or a 6th bullet-free line) so the first render lands at 42-46 s; re-voicing two lines cost 2 credits and one extra render.
- 2026-12-30: Security news dominated the last two weeks. A platform deadline that every app or site owner must act on (Apple age rating, Jan 12) is a fresh angle for the software pillar; check Apple/Google developer news and upcoming-requirements pages first on software days.
- 2027-01-02: Windsor refused the upload at 02:45 UTC ('daily YouTube upload capacity is used up, resets at midnight Pacific') even though nothing was uploaded via Windsor since Dec 30, so the cap can be hit on Windsor's side. Record the rendered entry with youtube_id null, push, and schedule a send_later retry at ~08:20 UTC in the same session instead of uploading anywhere else; IG/LinkedIn/GMB wait for the public YouTube link.
- 2027-01-02: 91 words with a 6.2 s presenter clip (2-segment trim of a 1.07 s mid pause and 1.2 s tail) rendered 46.6 s on the first try; the trimmed-wav estimate (44.8 s) was ~2 s low, so add 2 s to the estimate. A 2-sentence hook with a date + 'Which ads put it at risk?' scored 71; Google Ads policy changes with a hard deadline are a fresh digital-marketing angle (first ads-platform topic).
- Pre-upload checklist (fix anything that fails and re-render): hook readable on screen within 1.5 s with sound off; full video 40-50 s; every scene has big text and nothing overflows; captions readable; CTA scene complete; -ig cut 18-25 s and loops; title lint has no "x" except mobile length.

### C. Topics: latest trends in AI, software and digital marketing
Rotate three pillars; never use the same pillar on two trending days in a row. Record `"pillar"` in history.json.
- **AI**: new models and AI tools for business and developers, AI agents, AI in search (AI Overviews, ChatGPT search).
- **Software**: web and mobile frameworks, cloud, security releases, developer tools, website speed.
- **Digital marketing**: Google Search and core updates, SEO/GEO, Google Ads and Meta ads changes, social platform algorithm/feature changes, email deliverability, analytics (GA4).
Search the last 7 days; prefer news a business owner can act on and would send to a colleague; verify with 2 sources (one primary). Comment keyword by pillar: AI -> "AI", software -> "AUDIT"/"APP"/"SECURE", digital marketing -> "SEO". The only approved offer is the free website speed check; do not invent other offers.

### D. Expert playbook (owner asked 2026-12-17: "add your expertise, give 100%")
Use this on every video, on top of parts A-C. Where a rule here conflicts with the lessons log, the newer lesson wins.

**Pick the topic like an editor**
- Pass the "would a busy founder forward this?" test: it must change what someone does this week (save money, avoid a risk, use a new tool). Pure news with no action = skip.
- One video = one idea. If you need "and also", cut it.
- Prefer a concrete number from the primary source over an adjective ("94% growth", not "huge growth").
- Angle for the audience: business owners first (cost, risk, customers), developers second (how to fix). The three action steps must be doable by a non-expert or handed to their developer.

**Hook (0-2 s): decides everything**
- First frame = Devansh's face + a 2-5 word headline with one yellow highlight word. No logo intro, no "Hi guys", no "In this video".
- The spoken hook opens a loop (a question or a stake) that only the video closes. Keep the answer for scene 3 or later.
- Use one of these hook types and rotate them: cost/loss ("You could be paying for..."), surprising number ("3 in 5..."), deadline ("By March 15..."), mistake ("Most sites still do X wrong" only if a source says so), new tool ("This free Google tool...").

**Retention (2-45 s)**
- Something changes on screen every 2-3 seconds: new scene, new bullet popping in, number reveal, highlight word. Never a static screen longer than ~4 s.
- Scenes in this order: hook -> proof (number + source on screen) -> why it matters to you -> what to do (3 steps max) -> CTA. Put the most useful step in the middle so viewers stay.
- On-screen text says what the voice does not, in fewer words (headline = the key point, captions = the words). Max 6 words per headline, max 3 bullets.
- Show the source name on screen (tag like "Cloudflare, Dec 16"): it builds trust and stops "fake news" comments.
- End fast: the CTA scene is the last spoken line, then at most 2 s of end card. Shorts that end abruptly get more replays.

**CTA**
- One ask only. Trending days: comment keyword (lead capture). Case studies: "link in bio / rushkar.com". Never "like, share and subscribe" all at once.
- The keyword must be one short word in capitals on screen in yellow.

**Packaging and search**
- Title: the exact phrase people search + a number or year, under 50 characters before " #shorts" so it fits on mobile. Don't repeat the on-screen hook.
- Description line 1 answers the search query in one sentence with the main keyword; line 2 adds the key number and source.
- Tags: main keyword, 2-3 variations people really type, tool/brand names, "how to" form.
- Instagram caption line 1 = keyword-rich hook (Instagram search reads captions); 3-5 hashtags, no more.
- LinkedIn: write for decision makers. First line is a business insight, not a question. No hashtag walls.

**Quality bar before upload (100% means all of these)**
- Watch the full video once mentally frame by frame (8+ frames): no typos, no text over the face, numbers on screen match the source exactly, captions in sync.
- Audio: Devansh's voice clear, no clipping, music bed quiet under voice, no silence gap longer than 0.5 s.
- Facts: every number traced to the primary source URL saved in history.json "sources".
- If anything is below this bar and can't be fixed in this run, upload PRIVATE and tell the owner, instead of publishing a weaker video.

**Learn from data (Mondays)**
- Compare the best and worst video of the week on: views in the first 48 h, average_view_percentage, shares, comments with the keyword. Write down which hook type, pillar and length won, and use more of it next week (add it as a lesson).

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

## Presenter mode: Devansh Desai (CTO) on camera (added 2026-12-17)
The owner asked (2026-12-17) for the daily videos to feature **Devansh Desai, CTO of Rushkar Technology Pvt Ltd**: his AI avatar opens the video on camera, then the usual big-text scenes follow, all in his cloned voice, with word-by-word captions. Owner chose the "mix" format (about 40 Higgsfield credits a day). This section overrides the summary in the scheduled task prompt where they differ.

Higgsfield assets (account connected through the Higgsfield MCP):
- Portrait media_id `3fd89e22-4006-4015-8164-4ad6836c8a07`
- Cloned voice: voice_id `22d1c3c9-8fdb-4cd4-9e08-e9d479e232ce`, voice_type `element` (name "Devansh Desai")
- Approved look/prompt (job 8e7f3f37-0a6b-4002-bd62-9eb1e0353541): model `intone`, aspect_ratio `9:16`, resolution `480p`, bitrate_mode `standard`, prompt "A confident Indian tech executive in glasses and a navy blazer speaks warmly straight to the camera in a bright modern office with a blurred glass wall behind him, natural head movement and gentle hand gestures, vertical framing from chest up."

Steps on every day (trending and case study):
1. **Gate.** `curl -s -o /dev/null -w '%{http_code}' https://d8j0ntlcm91z4.cloudfront.net/` must not fail with a proxy 403 (the owner must allow `upload.higgsfield.ai`, `d8j0ntlcm91z4.cloudfront.net`, `d2ol7oe51mr4n9.cloudfront.net` in claude.ai Settings > Capabilities). Higgsfield `balance` must be ≥ 60 credits. If either fails: make the normal Kokoro video exactly as before, and tell the owner why (no Devansh today / credits low).
2. **Script.** Scene 1 is the presenter scene: `"video": "../videos/<slug>-presenter.mp4"` (path relative to the script file), `say` = what Devansh says, `head` = the hook as on-screen text (2-6 words), `"name": "Devansh Desai"`, `"role": "CTO, Rushkar Technology"`, `tag`. His line, 6-10 seconds: first sentence states the hook; the first time in a video he may say "I'm Devansh, CTO at Rushkar Technology" only if it still fits in 10 seconds (the name card already shows it). Every other scene gets `"audio": "../videos/<slug>-sN.wav"`.
   - Devansh never says prices, client names or results, project counts, years in business, or any claim about Rushkar the owner has not confirmed. Facts follow the same 2-source rule. No promises ("we will…"), no politics.
3. **Voice.** Higgsfield `generate_audio_batch` (or one `generate_audio` per line), model `seed_audio`, voice_id/voice_type above, prompt = each scene's `say` text exactly (about 1 credit each). `jobs_wait`, download each result_url with curl into videos/ (`.wav`).
4. **Presenter clip.** `estimate_video_cost` then `generate_video` with the approved settings above, medias `[{role:"character_images", value: portrait}, {role:"audio_references", value: <scene-1 audio job_id>}]` (about 39 credits). Skip the run's video if the quote is over 60 credits. `jobs_wait` until done (can take 5-10 minutes), curl the mp4 to `videos/<slug>-presenter.mp4`.
5. **Render** with `engine/make_short.py` as usual; check frames: face visible in the top half, mouth moving, headline (over the chest, y≈925) and name card not covering the face, captions readable. Use `highlight` on the presenter scene for the yellow word. Instagram cut (-ig) re-uses the same presenter clip and wav files.
6. **First presenter video only** (DONE: owner approved the first one, 374B0QwWsWM, on 2026-12-17; all presenter videos now publish public as normal) (history.json has no video with `"presenter": true`): upload YouTube as **private**, skip Instagram/LinkedIn/GMB, and ask the owner to approve it. After the owner approves in chat, later runs publish public as normal. Mark such videos `"presenter": true` in history.json.
7. Case-study days: the pre-rendered case-study video stays as is (no re-render); presenter mode applies only to newly made videos until the owner asks otherwise.

## LinkedIn + Google Business Profile (added 2026-12-17)
Owner asked (2026-12-17) for the daily video on LinkedIn and GMB too. Buffer org `6b0d16027b9177bd6d11ff78`:
- **LinkedIn** page "Rushkar Technology Pvt. Ltd. - Hire Dot Net Developers", channelId `6b0d169d8541f09ecbf1c94e`. Post the FULL video (videos/X.mp4 or the case-study video) with `create_post`, schedulingType automatic, mode customScheduled, dueAt today 19:20 Asia/Kolkata (shareNow if passed). Text: professional tone, 1 hook line, 3-5 short lines of takeaway, "Full Short: https://www.youtube.com/watch?v=ID", "rushkar.com", 3 hashtags. No emoji spam (max 2).
- **Google Business Profile** "Rushkar Technology Pvt. Ltd - App Developers India", channelId `6b0d1b6d8541f09ecbf1e91f`. metadata.google `{type:"whats_new", detailsWhatsNew:{button:"learn_more", link:"https://www.youtube.com/watch?v=ID"}}`, text under 1,500 characters, no hashtags, no phone numbers, dueAt 19:30 Asia/Kolkata. Buffer refuses video for Google Business Profile (confirmed 2026-12-17), so always post one frame from the video (ffmpeg at ~1.5 s, jpg, pushed to the repo, raw URL) as the image instead.
- Record `linkedin_buffer_post_id` and `gmb_buffer_post_id` in history.json. Only post when YouTube went up public. Same fact rules.

## Presenter mode extras (owner said yes on 2026-12-17)
These apply to every video that uses Devansh's presenter clip (`"presenter": true`).
1. **AI disclosure (required).** The avatar is realistic AI, so label it everywhere:
   - YouTube description: add the line "Presenter: AI avatar of Devansh Desai (CTO, Rushkar Technology), used with his consent." before the hashtags. Windsor's upload has no "altered or synthetic content" flag, so in the owner report ask the owner to tick **"Altered or synthetic content: Yes"** for that video in YouTube Studio.
   - Instagram via Buffer: `metadata.instagram.isAiGenerated: true`. Trial reel (Windsor, no flag): end the caption with "AI avatar of our CTO Devansh Desai."
   - LinkedIn and GMB text: one line "Presented by an AI avatar of our CTO, Devansh Desai."
2. **Cover frame.** The first 1.5 s already show Devansh's face with the hook headline. On Buffer video assets set `metadata.thumbnailOffset: 1500` so Instagram/LinkedIn use that frame as the cover. GMB image fallback = the frame at 1.5 s.
3. **Devansh's personal LinkedIn.** If Buffer `list_channels` shows a LinkedIn *profile* channel for Devansh Desai, also post the full video there on Monday, Wednesday and Friday at 19:40 IST, first person ("I…"), no hard sell. If no such channel exists, skip silently (the owner has to connect it in Buffer).
4. **Comment keyword CTA (lead capture).** The last scene on trending days asks viewers to comment a keyword, e.g. "Comment AUDIT and we'll check your website speed for free" (the owner approved offering a free website speed check). Pick a keyword that fits the topic (AUDIT, APP, AI, SECURE). On YouTube and Instagram, comments with the keyword are **leads**: never auto-reply to them; list them for the owner (username, platform, video, text) at the top of the report.
5. **Case studies with Devansh.** After the owner has approved the first presenter video, case-study days re-render the queued case study with a 6-10 s Devansh intro scene (his line introduces the project in one sentence, from the case study's own verified facts) and his cloned voice on the other scenes, about 40 credits. The old pre-rendered video stays as the fallback if the gate/credit check fails.
6. **Quality step-up.** Start at 480p. On Mondays compare presenter vs non-presenter videos (views, average_view_percentage, IG plays/shares). If presenter videos do better and the Higgsfield balance is ≥ 300, use 720p (about 91 credits) for the presenter clip on trending days only; otherwise stay at 480p. Never let a run spend more than 100 Higgsfield credits.

## Presenter quality check (owner asked 2026-12-17: "use Higgsfield and make a good video")
- Before rendering, pull 6 frames from the Higgsfield presenter clip and look at them: face sharp and like the portrait, glasses and blazer as in the photo, mouth moving with speech, no extra fingers/warped hands, no text or logos invented in the background, nothing cut off at the top of the head.
- If it fails, regenerate the clip once with the same settings (the run's total Higgsfield spend must stay ≤ 100 credits). If the second clip also fails, use the better one only if the face is right; otherwise make the normal video and tell the owner why.
- Devansh's line should sound natural and spoken: short sentences, contractions, no lists, one idea. Read it aloud in your head; if it sounds like an ad, rewrite it.
