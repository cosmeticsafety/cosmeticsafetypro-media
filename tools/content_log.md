# Instagram content log — @cosmeticsafetypro
Posts 18:00 Asia/Karachi, reels 20:00 Asia/Karachi. Metricool brand id 7514762.
Media public URL base: https://raw.githubusercontent.com/cosmeticsafety/cosmeticsafetypro-media/main/

## Blogs already turned into posts
- Why Cosmetic Product Safety Report Essential for Cosmetics? (posted by owner)
- Cosmetic Product Notification Portal (CPNP) Explained (21 Oct)
- Top 10 Benefits of Cosmetic Product Safety Assessment (23 Oct)
- Cosmetic Safety Solutions for UK and EU Compliance (26 Oct)

## Themes used (bg / accent)
- 19 Oct forest+mint, 20 navy+coral, 21 cream+green, 22 plum+pink, 23 blush+terracotta, 24 charcoal+gold, 25 ocean+aqua, 26 lavender+violet
- Posts 27 Oct slate+lime, 28 champagne+bronze, 29 violet+sunflower, 30 lemon+olive, 31 teal+candy pink, 1 Nov pink-grey+magenta
- Reels: 22 sage+leaf, 23 deep teal+saffron, 24 sky+cobalt, 25 sand+rust, 26 wine+rose; paused English update reels keep ink+yellow (27 Oct) and midnight+sky (30 Oct) — moved to REEL_THEMES on 25 Oct. Language reels (lang_reels.py) use navy+green / light grey+teal.

## Topics used
Posts: Etsy/Amazon need CPSR; CPNP notification; PIF contents; 5 benefits of safety assessment; SCPN for GB; Responsible Person duties; UK vs EU at a glance
Posts week 27 Oct–1 Nov (English reels paused; image posts only): 27 Omnibus VI approved by EP (update); 28 perfume launch checklist; 29 6 common criteria for claims; 30 PFHxA limits apply (update); 31 PAO vs best-before; 1 Nov nanomaterial 6-month notification; 3 Nov SUE reporting (cosmetovigilance); 4 Nov animal testing ban; 5 Nov INCI ingredient list rules
Reels: 3 things before selling in UK; Etsy myth vs fact; CPNP in 4 steps; PIF audit-ready; label compliance checklist; SCPN vs CPNP; what is a Responsible Person; how long a CPSR takes

## Weekly reel mix (from week of 27 Oct 2026)
Each week's 7 reels = 2–3 "Regulatory update" reels (cosmetics AND perfume/fragrance news) + 4–5 general tip reels. Update reels use the NEWS list in tools/reels.py (6th field = source line shown on screen; kicker starts with "⚡ Regulatory update · EU/UK" or "⚡ Perfume update · IFRA"). Re-verify every fact with a web search before using; drop items that are outdated.

## English reels paused until 17 Nov 2026
Multi-language reel series runs instead (reels/lang/). Rendered-but-unscheduled English NEWS reels (27 Oct allergens-81, 30 Oct 4-MBC/TPO, 3 Nov IFRA 52, 6 Nov retinol, 10 Nov Omnibus VI, 13 Nov microplastics) need new dates when reels resume on 18 Nov; Omnibus VI reel text must be updated (EP final vote 22 Oct 2026) and PFHxA/Omnibus were already used as posts 27/30 Oct.

## Regulatory update backlog (researched 19 Oct 2026; re-verify before use)
- UPDATE 25 Oct 2026: Omnibus VI — EP final plenary approval 22 Oct 2026 (477/59/41). Staggered CMR timelines replace 18-month withdrawal: no exemption sought 6 months stop placing / 12 months sell-out; unsafe 3/9 months; safe but alternatives exist 2/3 years. Next: Council formal adoption, OJ, in force +20 days. (Premium Beauty News 23 Oct; Agence Europe.) Watch for Council adoption/OJ publication.
- UPDATE 25 Oct 2026: PFHxA (Reg (EU) 2024/2462) applies to cosmetics from 10 Oct 2026 — confirmed (Personal Care Insights 9 Oct 2026). Used as post 30 Oct.
- EU fragrance allergens: Reg (EU) 2023/1545 adds 56 allergens (total 81). Label above 0.001% leave-on / 0.01% rinse-off. New units placed on EU market from 31 Jul 2026 must comply; non-compliant stock already on market may be sold until 31 Jul 2028.
- UK annex amendments (SI published 15 Jan 2026): 4-MBC banned (placing 15 Jul 2026, making available 14 Jan 2027); 16 CMRs incl. TPO (gel nails) banned (placing 15 Aug 2026, making available 14 Feb 2027); "releases formaldehyde" warning above 0.001% (15 Jul 2026 / 14 Jan 2027). Source: CTPA / OPSS.
- IFRA 52nd Amendment: consultation closed 12 Jun 2026, End of Consultation Letter 31 Aug 2026, Notification expected Jan 2027; new creations 11 months after notification, existing creations 30 months after; 48 new dermal sensitisation restriction standards; furocoumarins in NCS standard (1 ppm sun-exposure / 5 ppm other leave-on). Source: ifrafragrance.org.
- EU retinol / vitamin A, Reg (EU) 2024/996: max 0.3% RE face & hand, 0.05% RE body lotion; new products from 1 Nov 2025; off shelves by 1 May 2027; vitamin A intake warning on label. Not applicable in GB.
- EU Omnibus VI (political agreement June 2026, formal adoption pending at that time — check status): CMR ban kept; withdrawal 6 months stop placing / 12 months full withdrawal; 12 months to request derogation; nanomaterial prior notification kept.
- EU microplastics, Reg (EU) 2023/2055: rinse-off Oct 2027; leave-on Oct 2029; make-up/lip/nail Oct 2035, with microparticle labelling for those from Oct 2031.
- EU PFAS (PFHxA) REACH restriction: transitional period ended 10 Oct 2026 for relevant uses (25 ppb PFHxA / 1000 ppb related substances) — verify cosmetics scope before using.

## Reel audio (from 20 Oct 2026)
Every reel must have background music. tools/reels.py calls tools/music.py automatically (original procedurally generated music, royalty-free; needs numpy + scipy — `pip install numpy scipy` if missing). After rendering, confirm each mp4 has an audio stream (`ffprobe -show_streams`) and mean volume around -16 dB (`ffmpeg -af volumedetect`). 19 Oct reel went out silent; 20–26 Oct reels were replaced with *-music.mp4 versions.

## Rule: post and reel on the same day must cover DIFFERENT topics (from 20 Oct 2026)
On 20 Oct the post and reel were both about Etsy/CPSR; user asked that this never repeat. When planning a week, check each day's post topic vs reel topic (and YouTube Short) and make sure they don't overlap (e.g. never PIF post + PIF reel, CPNP post + CPNP reel, SCPN post + SCPN-vs-CPNP reel).
21–25 Oct reels were reshuffled: 21 label checklist, 22 CPNP 4 steps, 23 SCPN vs CPNP, 24 Responsible Person, 25 PIF audit-ready.

## Rule: post and reel on the same day must ALSO look different (from 21 Oct 2026)
User saw a post and reel on the same day in the same colour theme and asked that this not happen. Posts use THEMES[date]; reels use REEL_THEMES[date] (tools/theme.py, `theme_css(name, reel=True)`). Each week, fill BOTH dicts with 7 entries each, all 14 palettes distinct (no reel palette may match or closely resemble the same day's post palette). 22–26 Oct reels were re-rendered as *-r.mp4 with their own palettes.

## Blog check
- 25 Oct 2026: WebFetch of cosmeticsafetypro.com/blogs/ was not permitted (permission request timed out in unattended run); no new blog used this week. Retry next run.

## Networks (from 26 Oct 2026) — Metricool Pro
Every image post and reel goes to Instagram + Facebook + LinkedIn in ONE Metricool post (facebookData type POST/REEL; linkedinData type post). YouTube Shorts stay separate. Captions use the full URL https://cosmeticsafetypro.com (no "link in bio").
26 Oct: back-filled all earlier Instagram content (6 posts 20–25 Oct + reels 19–23 Oct, fr, de) to Facebook + LinkedIn, 15:15–21:15 every 30 min. All queued IG posts/reels (26 Oct–17 Nov) got FB + LinkedIn added.
Language reels: intro scene is fully visible from frame 0 (no fade from black) so auto thumbnails aren't black. it re-rendered 26 Oct; es/nl/pt due 27 Oct; de was posted manually with the old version.

## European language reel series — remaining schedule (one language per day, local midday)
Posting time (Asia/Karachi): CET countries 16:00, EET countries 15:00.
30 Oct pl (pl_PL-gosia-medium, CET) · 31 Oct sv (sv_SE-alma-medium, CET) · 1 Nov da (da_DK-talesyntese-medium, CET) · 2 Nov fi (fi_FI-harri-medium, EET) · 3 Nov cs (cs_CZ-jirka-medium, CET) · 4 Nov sk (sk_SK-lili-medium, CET) · 5 Nov hu (hu_HU-anna-medium, CET) · 6 Nov ro (ro_RO-mihai-medium, EET) · 7 Nov bg (bg_BG-dimitar-medium, EET) · 8 Nov el (el_GR-rapunzelina-medium, EET) · 9 Nov hr (NO Croatian Piper voice — owner to decide; until then text + music only, no voiceover) · 10 Nov sl (sl_SI-artur-medium, CET) · 11 Nov lt (lt_LT-ingute-medium, EET) · 12 Nov lv (lv_LV-aivars-medium, EET) · 13 Nov et (et_EE-news-medium, EET) · 14 Nov no (no_NO-talesyntese-medium, CET).
How to build one: add the language to LANGS in tools/lang_content.py (same 4-scene structure as fr/de; natural native translation; keep 35–45 s), add a unique (dark, light) palette to PALETTES in tools/lang_reels.py, download the voice with `PIPER_DIR=piper tools/get_piper_voice.sh <voice>` (needs `pip install piper-tts kokoro-onnx soundfile scipy numpy --break-system-packages`), then `PIPER_DIR=piper python3 tools/lang_reels.py /tmp/none <code>`. Check duration 35–45 s and that frame 0 is not black.
Schedule each language reel as ONE Metricool post to instagram (REEL, isAiGenerated true) + facebook (REEL) + linkedin, plus a separate YouTube Short (isAiGeneratedContent true, madeForKids false, category EDUCATION). Captions in that language, same structure as the it/es/nl/pt captions (checklist + WhatsApp + https://cosmeticsafetypro.com + local hashtags ending #CosmeticSafetyPro).

## Daily routine (from 26 Oct 2026)
Content is created ONE DAY AHEAD only, by a daily scheduled task at ~21:35 Asia/Karachi, which reports to the owner at ~22:00.
31 Oct sv reel: deep blue + yellow, built 31 Oct 08:00
1 Nov da reel: Danish red + peach (#3A0A10 / #FFB38A), 40.8 s, built 31 Oct ~21:40 PKT; IG+FB+LI 16:00 + YT Short 16:00. 1 Nov 18:00 post (nanomaterials) already existed — skipped.
31 Oct run: WebFetch of cosmeticsafetypro.com/blogs/ again not permitted (permission timed out); no blog used.
3 Nov post (18:00 IG+FB+LI): SUE reporting / cosmetovigilance (Art. 23; GB SUE form to OPSS — gov.uk) — stone + amethyst (#EDEAE4/#7A3E9D). THEMES["2026-11-03"] espresso+amber (paused IFRA 52 reel) moved to REEL_THEMES.
3 Nov cs reel: ink navy + Czech red (#12203F / #FF5C5C), 44.9 s, Piper jirka length-scale 0.74; IG+FB+LI 16:00 + YT Short 16:00. Built 2 Nov ~21:45 PKT.
2 Nov run: WebFetch of cosmeticsafetypro.com/blogs/ again not permitted; no blog used.
2 Nov fi reel: missed (task was off 1 Nov). Video exists in reels/lang/ (built by a catch-up session) but NOT scheduled by the routine — owner to decide.
2 Nov 18:00 post missed (task off); replacement post 'Changed your formula? Update these' (ice + petrol) posted 3 Nov 13:00. Finnish reel posted 3 Nov 10:05.
9 Nov hr reel: built 3 Nov from owner-supplied TTSMaker Croatian voiceover (reels/lang/hr-voice-ttsmaker.mp3) with tools/hr_reel.py; olive + lavender; 43.5 s; scheduled 9 Nov 16:00 IG+FB+LI + YT Short. Daily task: SKIP hr, already scheduled.
4 Nov post (18:00 IG+FB+LI): animal testing ban (2004 finished / 2009 ingredients / 2013 full marketing ban; GB same — EC single-market page, legislation.gov.uk Art. 18) — pale sage + navy (#E8EEE6/#1E3A8A). Built 3 Nov ~21:40 PKT.
4 Nov sk reel: deep plum + aqua (#2B1030 / #5EEAD4), 35.5 s, Piper lili length-scale 0.8; IG+FB+LI 16:00 + YT Short 16:00. Built 3 Nov ~21:40 PKT.
3 Nov run: WebFetch of cosmeticsafetypro.com/blogs/ again not permitted; no blog used.
5 Nov post (18:00 IG+FB+LI) + Pinterest pin 18:05 (Cosmetic Labelling Tips): INCI ingredient list — 5 rules (Art. 19(1)(g) Reg 1223/2009, legislation.gov.uk) — buttercream + deep teal (#FBF6E9/#0F5E63). Built 4 Nov ~21:40 PKT.
5 Nov hu reel: warm black + lime (#1C1917 / #A3E635), 40.1 s, Piper anna length-scale 0.85; IG+FB+LI+TikTok 16:00 + YT Short 16:00 + Pinterest video pin 16:10 (Cosmetic Regulations UK & EU). Built 4 Nov ~21:40 PKT.
4 Nov run: WebFetch of cosmeticsafetypro.com/blogs/ again not permitted; no blog used.
6 Nov post (18:00 IG+FB+LI) + Pinterest pin 18:05 (CPSR & Safety Assessment): GMP / ISO 22716 in 5 points (Art. 8 + Art. 11(2)(c) Reg 1223/2009, legislation.gov.uk; ISO 22716 designated standard GB — gov.uk notice 1 Jan 2021) — peach + burnt orange (#FFF1E6/#C2410C). Built 5 Nov ~21:40 PKT.
6 Nov ro reel: petrol blue + rose (#0C4A6E / #FDA4AF), 42.7 s, Piper mihai length-scale 0.9; IG+FB+LI+TikTok 15:00 + YT Short 15:00 + Pinterest video pin 15:10 (Cosmetic Regulations UK & EU). Built 5 Nov ~21:40 PKT.
5 Nov run: WebFetch of cosmeticsafetypro.com/blogs/ again not permitted; no blog used.
7 Nov post (18:00 IG+FB+LI) + Pinterest 18:05 (Perfume & Fragrance Compliance): EU fragrance allergens 80+ (Reg 2023/1545; 31 Jul 2026 / 31 Jul 2028; HPRA) — pale gold + emerald (#FAF3DC/#047857). Built 7 Nov ~07:50 PKT (catch-up: 6 Nov run had failed).
7 Nov bg reel: royal blue + tangerine (#1E2A78 / #FF8A3D), 40.8 s, Piper dimitar 0.9; IG+FB+LI+TikTok 15:00 + YT Short 15:00 + Pinterest 15:10.
8 Nov post (18:00 IG+FB+LI) + Pinterest 18:05 (CPSR & Safety Assessment): CPSR Part A / Part B (Annex I Reg 1223/2009) — sky + crimson (#E6F1FB/#B91C1C).
8 Nov el reel: charcoal green + peach (#1F2A1F / #FFC9A8), 41.6 s, Piper rapunzelina 0.9; IG+FB+LI+TikTok 15:00 + YT Short 15:00 + Pinterest 15:10. Daily task: 7 and 8 Nov fully done — next is 9 Nov (hr already scheduled; add post + hr Pinterest pin only).
9 Nov post (18:00 IG+FB+LI) + Pinterest 18:05 (Regulatory Updates): EU retinol limits (Reg 2024/996: 0.3% RE face/hand/other, 0.05% RE body lotion, vitamin A warning, 1 Nov 2025 / 1 May 2027 — Obelis, Cosmetics Business) — linen + burgundy (#F7EFE8/#9F1239). hr reel + Short already scheduled; added hr Pinterest video pin 16:10 (Cosmetic Regulations UK & EU). Built 8 Nov ~21:40 PKT.
8 Nov run: WebFetch of cosmeticsafetypro.com/blogs/ again not permitted; no blog used. Next: 10 Nov (sl reel + IFRA 52 post).
10 Nov post (18:00 IG+FB+LI) + Pinterest 18:05 (Perfume & Fragrance Compliance): IFRA 52nd Amendment — 48 new dermal sensitisation Standards, 15 revised, furocoumarins in NCS 1 ppm/5 ppm, Notification expected Jan 2027, 11/30 months (ifrafragrance.org EoC letter 31 Aug 2026) — indigo + periwinkle (#16213E/#A5B4FC).
10 Nov sl reel: deep berry + mint (#4A0D35 / #86EFAC), 47.0 s incl. end card, Piper artur 0.9; CTA "sl" added; IG+FB+LI+TikTok 16:00 + YT Short 16:00 + Pinterest 16:10 (Cosmetic Regulations UK & EU). Built 9 Nov ~21:40 PKT.
9 Nov run: WebFetch of cosmeticsafetypro.com/blogs/ again not permitted; no blog used. Next: 11 Nov (lt reel 15:00 + UK TPO/4-MBC post).
11 Nov post (18:00 IG+FB+LI) + Pinterest 18:05 (Regulatory Updates): UK bans TPO (gel nails) + 15 CMRs and 4-MBC — 4-MBC 15 Jul 2026 / 14 Jan 2027; CMRs incl. TPO 15 Aug 2026 / 14 Feb 2027; "releases formaldehyde" >0.001% 15 Jul 2026 / 14 Jan 2027 (CTPA 16 Jan 2026) — pale rose + forest green (#FDF0F0/#166534).
11 Nov lt reel: espresso + sky cyan (#241A14 / #67E8F9), 48.5 s incl. end card, Piper ingute 0.9; CTA "lt" added; IG+FB+LI+TikTok 15:00 + YT Short 15:00 + Pinterest 15:10 (Cosmetic Regulations UK & EU). Built 10 Nov ~21:50 PKT.
NOTE: lt_LT-ingute voice config says phoneme_type "lithuanian", which piper-tts 1.8.0 (latest on PyPI) does not support. Workaround: edit piper/lt_LT-ingute-medium.onnx.json to phoneme_type "espeak" (espeak voice lt; all phonemes are in the id map). Speech is intelligible (Whisper check) but may sound less natural. lv/et voices may need the same check. Owner (10 Nov): keep the Piper voice, no custom voiceover needed.
10 Nov run: WebFetch of cosmeticsafetypro.com/blogs/ again not permitted; no blog used. Next: 12 Nov (lv reel 15:00 + stability/challenge testing post).
12 Nov post (18:00 IG+FB+LI) + Pinterest 18:05 (CPSR & Safety Assessment): stability + preservation challenge testing in the CPSR (Decision 2013/674/EU guidelines, legislation.gov.uk) — oat + cobalt (#F3EDE2/#1D4ED8). Built 11 Nov ~21:50 PKT.
12 Nov lv reel: deep moss + orchid (#1A2E05 / #F0ABFC), 47.7 s incl. end card, Piper aivars 0.8; CTA "lv" added; IG+FB+LI+TikTok 15:00 + YT Short 15:00 + Pinterest 15:10 (Cosmetic Regulations UK & EU). lv voice config already phoneme_type espeak (no workaround needed).
11 Nov run: WebFetch of cosmeticsafetypro.com/blogs/ WORKED; unused blogs: Perfume CPSR guide 2026-27, Essential steps in perfume safety assessments, SCPN guide (candidate post topics). Next: 13 Nov (et reel 15:00 + microplastics post).

## Engagement changes (owner approved 7 Nov 2026; from 9 Nov)
- Reels: hook question on screen from frame 0, voice starts within ~0.25 s (lang_reels LEAD 0.25, hr_reel PAD 0.2, no big logo on scene 0); 3.4 s end card "Save this / Follow for UK & EU rules / Free check on WhatsApp" (reels.py built in; lang_reels.py via with_end() + CTA dict — add a CTA entry for every new language).
- Captions: "📌 Save this for your launch · Follow for UK & EU cosmetic rules" line before WhatsApp. firstCommentText = one easy question (reel, Short, image post; never Pinterest). YouTube titles "<topic> | Subscribe for Weekly UK & EU Rules #Shorts" when under 100 chars; description has "🔔 Subscribe for weekly UK & EU cosmetic rules."
- Rebuilt and re-uploaded 7 Nov: 9 Nov hr reel (46.2 s) + Short; 15 Nov rp-r, 16 Nov pif-r, 17 Nov how-long-r reels + Shorts (captions, first comments, YouTube titles updated). Commit 1ad6f3b. Pinterest pins for 9 and 15–17 Nov still to be added by the daily task.
- Owner's part: pin the first-comment question on IG/TikTok/YouTube if possible and reply to comments; engage with 5–10 brand accounts a day.

## Planned image posts 9–14 Nov 2026 (owner approved 8 Nov; 18:00 IG+FB+LI + Pinterest 18:05)
Daily task: use these topics (re-verify every fact first; do not repeat). Reels 9–14 Nov stay the language series (hr, sl, lt, lv, et, no).
- 9 Nov: Retinol in the EU — Reg (EU) 2024/996 limits, new products from 1 Nov 2025, off shelves 1 May 2027 (update; Pinterest board: Regulatory Updates)
- 10 Nov: IFRA 52nd Amendment — what perfumers should prepare before Jan 2027 (update; board: Perfume & Fragrance Compliance). Re-check ifrafragrance.org for Notification date.
- 11 Nov: UK ban on TPO gel nail products and 4-MBC — deadlines (update; board: Regulatory Updates)
- 12 Nov: Stability and challenge testing — what your CPSR needs before launch (board: CPSR & Safety Assessment)
- 13 Nov: EU microplastics restriction timeline, Reg (EU) 2023/2055 (update; board: Regulatory Updates)
- 14 Nov: 6 label items besides INCI — batch number, function, PAO, warnings etc. (board: Cosmetic Labelling Tips)
Dropped: "Importing cosmetics = Responsible Person" post (covered by 15 Nov RP reel).

## Long videos (16:9, YouTube + LinkedIn + Facebook) — built 10/11 Nov 2026 on owner request, NOT yet scheduled
- videos/perfume-brand-compliance-steps.mp4 (202.9 s, aubergine + champagne gold): perfume = cosmetic, IFRA certificate (Cat. 4), allergens 80+ (31 Jul 2026 / 2028), label, candles/diffusers = CLP, 3 mistakes.
- videos/7-mistakes-amazon-etsy-cosmetics.mp4 (179.9 s, graphite + coral): no CPSR, no RP, not notified, INCI list, medicinal claims, banned ingredients, formula change.
- Scripts in tools/video_content.py; build: `python3 tools/video.py <tts_dir> <out.mp4> <key>` (Kokoro bf_emma; tts_dir = kokoro-q8.onnx joined from npm kokoro-q8-shards + voices.bin npz built from npm kokoro-js voices/*.bin).
- Owner wants extra EU-language AUDIO TRACKS for YouTube (one video, multi-language audio), not separate videos. Pending his OK on the English versions.

## Topic plan 15–30 Nov 2026 (owner approved 12 Nov) — RULE: no reel topic may match any post topic or earlier reel/post
No MoCRA/US topic (owner removed it). Re-verify every fact with official sources before use; swap the topic if it does not hold up.
Image posts 18:00 (+ Pinterest 18:05): 13 microplastics · 14 label items besides INCI · 15 colourants in cosmetics (Annex IV) — replaces the perfume CPSR post, which would match the 18 Nov German perfume reel · 16 SPF/sun-care claims · 17 banned vs restricted ingredients (Annex II/III) · 18 handmade products still need a CPSR · 19 candles/diffusers = CLP not cosmetics · 20 "free-from"/"hypoallergenic" claims · 21 who can legally sign a safety assessment · 22 selling online across borders: what each market needs (replaces the perfume assessment steps post — same reason) · 23 "natural" ≠ safe · 24 SCPN step by step (blog) · 25 Northern Ireland: which rules apply · 26 gift sets and multipacks · 27 recalls / Safety Gate · 28 update slot (latest verified news) · 29 importer duties · 30 7-step launch checklist for 2027.
English reels 20:00 (from 18 Nov; 15–17 already scheduled: RP, PIF audit-ready, how long a CPSR): 18 cosmetic or medicine? (VERIFIED: CTPA borderline guide — function, site, composition, presentation; acne/eczema treatment = medicine; sanitisers = biocides) · 19 documents to collect from ingredient suppliers · 20 ⚡ update slot · 21 shades/variants: separate paperwork? · 22 contract manufacturer: what you stay responsible for · 23 ⚡ update slot · 24 label language rules by country (VERIFIED: Art 19(5) — language of content, durability/PAO, precautions, function set by Member State law where sold; INCI list exempt) · 25 products for children: extra safety attention · 26 3 red flags of a weak safety report · 27 ⚡ update slot · 28 OPEN SLOT (MoCRA removed): choose an evergreen topic, verify it, must not match any post/reel · 29 free samples and testers still need an ingredient list (VERIFIED: UK Business Companion — ingredient list applies to samples/testers; nominal content exempt for free samples) · 30 ⚡ update slot.
⚡ update slots: ONLY genuinely new, verified news not already used in a post/reel; otherwise replace with an evergreen tip (so ~2 update reels/week). Do not reuse the rendered news reels (allergens, IFRA 52, retinol, TPO, microplastics, Omnibus) — those topics were posts.
## EU-language reels, 2 per week (from 18 Nov; second round in the big languages) — own topics, different from every post and English reel
18 Nov de (perfume safety assessment) · 21 Nov fr · 24 Nov es · 27 Nov it · 30 Nov pl (then ro, nl, pt in December). Posted at local midday (CET 16:00 / EET 15:00 PKT) as the usual set: IG+FB+LI+TikTok + YT Short + Pinterest video pin 10 min later (board "Cosmetic Regulations UK & EU"). TikTok max 3/24 h: language reel + English reel = 2/day, fine.
Topics (verify at build): 18 de PERFUME SAFETY ASSESSMENT (owner request 12 Nov): what a perfume safety assessment covers and the steps (perfume = cosmetic; CPSR Part A/B; IFRA certificate; allergen labelling; verify with official sources first) · 21 fr preservatives (Annex V) · 24 es UV filters (Annex VI) · 27 it CMR substances (Art. 15) · 30 pl open slot (nightly run picks a verified topic that matches nothing else).
Build: new 4-scene script per language in tools/lang_content.py (same structure as the checklist reels, native wording, 38–49 s incl. 3.4 s end card), unique palette (reuse the language's existing PALETTES entry or add one), make sure CTA[<code>] exists, hook question from frame 0, Piper voice via tools/get_piper_voice.sh. Output filename must differ from the checklist reel (do not overwrite reels/lang/<code>-cosmetics-checklist.mp4).

NOTE 12 Nov: perfume blog topics (Perfume CPSR guide, Essential steps in perfume safety assessments) are now covered by the 18 Nov German reel, so no image post may use them (reel/post topics must never match).

## RULE (owner, 12 Nov 2026): ONE reel + ONE image post per day
On days with an EU-language reel (18 de, 21 fr, 24 es, 27 it, 30 pl) DO NOT make the English reel — the language reel is that day's only reel. The English reels planned for those days are dropped: 18 cosmetic or medicine? · 21 shades/variants · 24 label language rules · 27 ⚡ update slot · 30 ⚡ update slot. Keep them as a reserve pool for December (the first two are already verified; re-verify before use). English reels still run 19, 20, 22, 23, 25, 26, 28, 29 Nov (with the update-slot rule above), plus the already-scheduled 15–17 Nov.

## ALL 13–30 Nov content built + scheduled on 12 Nov 2026 (owner "create all now") — nightly run: getScheduledPosts first, SKIP anything that exists for 13–30 Nov
Posts 18:00 IG+FB+LI + Pinterest 18:05 (light palettes): 13 microplastics · 14 label items · 15 colourants Annex IV · 16 SPF claims · 17 Annex II vs III · 18 handmade · 19 candles CLP · 20 free-from claims · 21 who signs assessment · 22 selling online · 23 natural≠safe · 24 SCPN steps (partly verified) · 25 Northern Ireland · 26 gift sets/advent calendars · 27 Safety Gate · 28 Reg 2026/909 TPP ban (placing date 1 Jan 2027) · 29 importer duties · 30 2027 launch checklist.
English reels 20:00 + Short + Pinterest 20:10 (dark palettes): 15/16/17 pins added; 19 supplier documents · 20 UK IPO "Face the Fakes" counterfeit cosmetics (2 Nov 2026) · 22 contract manufacturer · 23 EU green claims Directive 2024/825 (applies since 27 Sep 2026) · 25 children under 3 · 26 3 red flags of a weak CPSR · 28 exposure in safety assessment · 29 samples/testers ingredient list.
Language reels (Piper, new tools/lang_content.py TOPICS dict; Pinterest +10 min): 13 et checklist 15:00 · 14 no checklist 16:00 · 18 de perfume safety assessment · 21 fr preservatives Annex V · 24 es UV filters Annex VI · 27 it CMR Art. 15 · 30 pl frame formulation + poison centres Art. 13 (all 16:00).
Do NOT reuse for new posts/reels: counterfeit cosmetics, green claims, TPP ban, exposure assessment, frame formulation/Art. 13 topics. Close calls: 23 Nov green-claims reel vs "natural≠safe" post; 30 Nov pl topic near CPNP content.
17 Nov run: 18 Nov fully pre-scheduled (handmade post 18:00 + pin 18:05; de perfume reel 16:00 + Short + pin 16:10) — nothing new built; no English reel on 18 Nov per owner's one-reel rule.
18 Nov run: 19 Nov fully pre-scheduled (candles/diffusers CLP post 18:00 + pin 18:05; supplier documents reel 20:00 IG+FB+LI+TikTok + Short 20:00 + pin 20:10) — nothing new built.
19 Nov run: 20 Nov fully pre-scheduled (free-from/hypoallergenic claims post 18:00 + pin 18:05; UK IPO "Face the Fakes" counterfeit reel 20:00 IG+FB+LI+TikTok + Short 20:00 + pin 20:10) — nothing new built.
20 Nov run: 21 Nov fully pre-scheduled (who can sign a safety assessment post 18:00 + pin 18:05; fr preservatives Annex V reel 16:00 IG+FB+LI+TikTok + Short 16:00 + pin 16:10) — nothing new built; no English reel on 21 Nov per one-reel rule.
21 Nov run: 22 Nov fully pre-scheduled (selling online across borders post 18:00 + pin 18:05; contract manufacturer reel 20:00 IG+FB+LI+TikTok + Short 20:00 + pin 20:10) — nothing new built.
22 Nov run: 23 Nov fully pre-scheduled ("natural ≠ safe" post 18:00 + pin 18:05; EU green claims Directive 2024/825 reel 20:00 IG+FB+LI+TikTok + Short 20:00 + pin 20:10) — nothing new built.
23 Nov run: 24 Nov fully pre-scheduled (SCPN step by step post 18:00 + pin 18:05; es UV filters Annex VI reel 16:00 IG+FB+LI+TikTok + Short 16:00 + pin 16:10) — nothing new built; no English reel on 24 Nov per one-reel rule.
24 Nov run: 25 Nov fully pre-scheduled (Northern Ireland rules post 18:00 + pin 18:05; children under 3 CPSR reel 20:00 IG+FB+LI+TikTok + Short 20:00 + pin 20:10) — nothing new built.
25 Nov run: 26 Nov fully pre-scheduled (gift sets & advent calendars labelling post 18:00 + pin 18:05; 3 red flags in a CPSR reel 20:00 IG+FB+LI+TikTok + Short 20:00 + pin 20:10) — nothing new built.
26 Nov run: 27 Nov fully pre-scheduled (EU Safety Gate 2025 / recalls post 18:00 + pin 18:05; it CMR substances Art. 15 reel 16:00 IG+FB+LI+TikTok + Short 16:00 + pin 16:10) — nothing new built; no English reel on 27 Nov per one-reel rule.
28 Nov run: 29 Nov fully pre-scheduled (importer duties / Responsible Person post 18:00 + pin 18:05; samples/testers ingredient list reel 20:00 IG+FB+LI+TikTok + Short 20:00 + pin 20:10) — nothing new built. Note: content pre-built on 12 Nov runs out after 30 Nov; from the 30 Nov run (for 1 Dec) a full build is needed.
29 Nov run: 30 Nov fully pre-scheduled (7-step 2027 launch checklist post 18:00 + pin 18:05; 🌍 Polish pl frame-formulation/CPNP reel 16:00 IG+FB+LI+TikTok + Short 16:00 + pin 16:10; no English reel on 🌍 day) — nothing new built. Next run (30 Nov, for 1 Dec) = first full build from the December plan.

## RULE (owner, 1 Dec 2026): EVERY reel has a VOICEOVER from now on
English reels too, not just language reels. tools/reels.py makes music-only reels, so build English reels with tools/lang_reels.py instead: add an "en-<slug>" entry to TOPICS in tools/lang_content.py (base "en", "out": "../<date>-<slug>-voiced" so it lands in reels/, flag "⚡" for update reels or "EN", tts ("piper", "en_GB-jenny_dioco-medium", 0.95)), add a unique PALETTES["en-<slug>"] entry, then `PIPER_DIR=piper tools/get_piper_voice.sh en_GB-jenny_dioco-medium` and `PIPER_DIR=piper python3 tools/lang_reels.py /tmp/none en-<slug>`. Same 4-scene structure, 38–49 s incl. end card (CTA["en"]). AI-voice flags: instagram isAiGenerated true, tiktok isAigc true, youtube isAiGeneratedContent true. First used 2 Dec (hexyl salicylate).

## DECEMBER 2026 PLAN (owner approved 29 Nov 2026) — nightly run builds TOMORROW from this table
Rules: ONE image post 18:00 (+ Pinterest 18:05) + ONE reel per day. On 🌍 days the language reel (IG+FB+LI+TikTok + Short + Pinterest +10 min) is the ONLY reel — no English reel. English reels 20:00 (+ Short + Pinterest 20:10). ⚡ = regulatory update reel ("⚡ Regulatory update" kicker). 💬 = lead reel (free check offer). * = verify carefully with official sources; if it does not hold up, swap for an unused evergreen topic and log the swap. ⚡ news slots: ONLY genuinely new verified news not used before; otherwise an evergreen tip. Omnibus VI (12 Dec) only if published in the OJ by then (Council adopted ~19 Nov 2026), else move it to a later news slot. Hexyl salicylate / Omnibus IX / UK SI 2026/109 facts so far from expert blogs (Phoenix Cosmetic Safety, Belab) — verify against EUR-Lex / legislation.gov.uk / CTPA before building.
Day | Image post | Reel
1 Tue | Instagram/TikTok captions count as cosmetic claims (Reg 655/2013) | Selling attar/oud oils in UK/EU? They're cosmetics (CPSR, IFRA, allergens)
2 Wed | Keep your PIF 10 years after the last batch (Art 11) | ⚡ Hexyl salicylate limits for perfumes (EU 2026/78; GB from 15 Aug 2026)
3 Thu | Hair & body mists: same rules as perfume | 🌍 ro (EET 15:00): label language rules
4 Fri | Distributor vs importer duties | Shipping perfume abroad: dangerous goods*
5 Sat | Packaging & your CPSR: material compatibility | ⚡ CLP labelling deadline moved 2028 → 2030 (candles, diffusers, fragrance oils; via Omnibus VI)
6 Sun | Beard oils & men's grooming are cosmetics | 💬 Free label check
7 Mon | Country of origin on imported products (Art 19(1)(i)) | 🌍 nl (CET 16:00): cosmetic or medicine? (CTPA borderline guide)
8 Tue | Perfume label: bottle vs box | Rebranding/relabelling makes you the Responsible Person (Art 4(6))
9 Wed | When to update your CPNP/SCPN notification | ⚡ Omnibus IX draft: 16 new Annex II bans, CBD 0.19%, BHA 0.07% (draft, not law)
10 Thu | Microbiological limits in the safety assessment* | 🌍 pt (CET 16:00): shades & variants — separate paperwork?
11 Fri | Myth: "my supplier's IFRA certificate is enough" | White-label products: who owns the PIF?
12 Sat | Trading Standards visit: what to show | ⚡ Omnibus VI final: new CMR grace periods (if in OJ)
13 Sun | Essential oils: cosmetic or CLP product? | 💬 Free PIF/CPSR gap check
14 Mon | Selling in Switzerland or Norway* | 🌍 sv (CET 16:00): influencer collab products — who is responsible?
15 Tue | Toothpaste/mouthwash fluoride limits & warnings* | Made in Pakistan/India, selling in UK: 4 steps
16 Wed | Batch numbers & traceability | ⚡ UK SI 2026/109: silver nano + further CMR bans from 23 Mar 2027*
17 Thu | SCCS opinions: what they mean for your formula | 🌍 cs (CET 16:00): salon/professional-use products, same rules
18 Fri | Launching in January? Compliance timeline starts now (lead) | Organic/COSMOS certificates are not legal compliance
19 Sat | Nominal content & the ℮ mark | ⚡ news slot
20 Sun | Mini/travel perfumes 5 ml: where label info goes (Art 19(4)) | 💬 "Send us your perfume label" free check
21 Mon | Vegan & cruelty-free claims: what you can say* | 🌍 da (CET 16:00): made-to-order custom blends need assessment
22 Tue | Soap, body butter, bath bombs: which are cosmetics? | EDP/EDT/parfum aren't legal categories; CPSR needs the real %*
23 Wed | How to choose a Responsible Person: 5 questions | ⚡ news slot
24 Thu | Old stock after a rule change: sell-through explained | Before/after photos & filters in ads (ASA)*
25 Fri | Season's greetings + free check in January (light) | 12 quick cosmetic rules in 40 seconds
26 Sat | Deodorant vs antiperspirant: both cosmetics | Black henna/mehndi: PPD on skin not allowed*
27 Sun | Nail products are cosmetics: what that means | Your top 2026 questions answered (needs real questions from owner; else evergreen tip)
28 Mon | Hand sanitiser is a biocide, not a cosmetic | 3 common perfume compliance mistakes
29 Tue | 2027 deadlines calendar (save this) | ⚡ news slot
30 Wed | 2026 recap: 5 rule changes brands missed | Your 2027 compliance resolution: 3 things
31 Thu | Happy New Year + book your 2027 check | ⚡ news slot or reserve tip
New languages sv, cs, da need their CTA entries checked/added in tools/lang_reels.py and their own (non-checklist) output filenames. TikTok stays ≤3/24 h (1 reel/day).

## December 2026 runs
1 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (Cosmetic Labelling Tips): social captions = cosmetic claims (Reg 655/2013 Art 1 "irrespective of the medium or type of marketing tool"; texts, names, trademarks, pictures, signs — legislation.gov.uk) — ice blue + deep coral (#EAF2FB/#D9472F).
1 Dec reel (English, 20:00 IG+FB+LI+TikTok + YT Short 20:00 + Pinterest 20:10 Perfume & Fragrance Compliance): attar/oud oils are cosmetics — CPSR, IFRA certificate, allergens >0.001% leave-on, RP + SCPN/CPNP (OPSS GB guidance on Reg 1223/2009) — oud brown + saffron gold (#1F1410/#F5C04A), 13.6 s, music -16 dB. Built 30 Nov ~21:40 PKT, media commit 63d38bc.
30 Nov run: WebFetch of cosmeticsafetypro.com/blogs/ not permitted (permission timed out); December plan topics used.
2 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (CPSR & Safety Assessment): keep the PIF 10 years after the last batch (Art 11 Reg 1223/2009, legislation.gov.uk; RP address on label, readily accessible, language authorities understand) — light sand + teal green (#F7F1E3/#0D9488).
2 Dec reel ⚡ (English, VOICED Piper jenny_dioco, 20:00 IG+FB+LI+TikTok + YT Short 20:00 + Pinterest 20:10 Perfume & Fragrance Compliance): hexyl salicylate limits — fragrance 2%, leave-on 0.3%, rinse-off 0.5%, lower for under-3s; EU Reg 2026/78 applies 1 May 2026 (HPRA); GB SI 2026/109 entry 325, new products 15 Aug 2026, older stock until 14 Feb 2027 (legislation.gov.uk) — midnight teal + lemon / cream (#062A35/#FDE047), 46.1 s, -17 dB. Built 1 Dec ~21:40 PKT, media commit b409207.
1 Dec run: blog check skipped (no WebFetch tool in session); December plan topics used. Owner asked mid-run: voices in ALL reels from now on (rule above).

3 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (Perfume & Fragrance Compliance): hair & body mists = same rules as perfume (cosmetic; CPSR + RP + CPNP/SCPN; IFRA cert for the right category; EU 80+ allergens >0.001% leave-on; aerosol rules) — pale aqua + indigo (#E6F6F7/#3730A3).
3 Dec 🌍 ro reel (VOICED Piper mihai 0.84, TOPICS "ro-labels" → reels/lang/ro-label-language-rules.mp4, 48.1 s incl. end card, -17.5 dB; CTA "ro" added): label language rules — Art 19(5) Reg 1223/2009 (nominal content, durability/PAO, precautions, function in language set by Member State; Romania = Romanian; INCI list not translated) — graphite olive + coral red (#262A10/#FF6B6B). IG+FB+LI+TikTok 15:00 + YT Short 15:00 + Pinterest 15:10 (Cosmetic Regulations UK & EU). Media commit 788d138. Built 2 Dec ~21:45 PKT.
2 Dec run: WebFetch of cosmeticsafetypro.com/blogs/ not permitted (permission timed out); shell access to legislation.gov.uk/hpra/ifra blocked by proxy — facts checked via web search results + earlier verified log entries. December plan topics used.

4 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (Cosmetic Regulations UK & EU): distributor duties — Art 6 Reg 1223/2009 (verify RP name/address, batch, ingredient list, Art 19(5) language, durability date; storage/transport; stop selling + inform RP/authorities; legislation.gov.uk) + importer = RP by default — ice lilac + emerald (#F1EEF8/#047857). Kept distinct from 29 Nov importer post by focusing on distributor checks.
4 Dec reel (English, VOICED Piper jenny_dioco 0.95, TOPICS "en-shipping" → reels/2026-12-04-shipping-perfume-dangerous-goods-voiced.mp4, 43.3 s incl. end card, -17.3 dB): shipping perfume abroad = dangerous goods (UN1266 Perfumery products, Class 3 flammable liquid; check SDS flash point; no perfume in international post (UPU); courier with DG service; marks/labels/LQ limits by air) — sources: triplicatedocs DG trade note, carrier guides (Royal Mail page not fetchable); kept general, no litre limits on screen — oxblood + amber (#2A0E0A/#FBBF24). IG+FB+LI+TikTok 20:00 + YT Short 20:00 + Pinterest 20:10 (Perfume & Fragrance Compliance). Media commit 7fce709. Built 3 Dec ~21:45 PKT.
3 Dec run: WebFetch of cosmeticsafetypro.com/blogs/ not permitted (permission timed out); December plan topics used.

5 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (CPSR & Safety Assessment): packaging & your CPSR — Annex I Part A §4 Reg 1223/2009 (packaging material purity + stability), stability in final pack, migration, pumps/droppers/airless vs contamination + PAO, update CPSR/PIF on packaging change (legislation.gov.uk Annex I; Decision 2013/674/EU) — butter + plum magenta (#FDF8E1/#86198F).
5 Dec reel ⚡ (English, VOICED Piper jenny_dioco 0.78, TOPICS "en-clp" → reels/2026-12-05-clp-label-deadline-2030-voiced.mp4, 47.4 s incl. end card, -17.8 dB): CLP label format rules (Reg 2024/2865) — first delayed to 1 Jan 2028 by stop-the-clock Reg (EU) 2025/2439 (EUR-Lex), now 1 Jan 2030 under chemicals Omnibus VI (Council adoption 19 Nov 2026; NOT yet in OJ at build — chem-consulting.si 24 Nov, courtscast 19 Nov, Packaging Insights 25 Jun); current CLP labels still apply; GB CLP separate — carbon + hazard orange (#151515/#F97316). IG+FB+LI+TikTok 20:00 + YT Short 20:00 + Pinterest 20:10 (Regulatory Updates). Media commit 01fda05. Built 4 Dec ~21:45 PKT. Omnibus VI OJ publication still pending → the 12 Dec ⚡ slot can use it only if published by then (cosmetics CMR grace periods; do not repeat the CLP 2030 angle).
4 Dec run: blog check skipped (no direct WebFetch; Council press release page also failed via fetch agent); December plan topics used.
4 Dec 20:10 Pinterest video pin (shipping perfume) FAILED in Metricool: "Could not upload Pinterest media" (same video format as the 2/3 Dec pins that worked → likely a one-off upload error). Owner asked to check it 4 Dec 22:15: re-posted as a new pin at 22:25 with reels/2026-12-04-shipping-perfume-dangerous-goods-voiced-pin.mp4 (48 kHz audio copy). tools/lang_reels.py now outputs 48 kHz audio (loudnorm had upsampled to 96 kHz). Nightly run: after scheduling, also check the previous day's Pinterest pins for ERROR status and re-post failed ones.

6 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (Cosmetic Regulations UK & EU): beard oils, balms, aftershave, shaving foam = cosmetics (Art 2(1)(a) definition Reg 1223/2009; CPSR + RP + SCPN/CPNP; IFRA + allergens if fragranced; gov.uk/legislation.gov.uk; a beard oil recall on gov.uk 2609-0073 shows enforcement) — warm greige + cedar brown (#F2ECE4/#9A5B13).
6 Dec reel 💬 (English lead reel, VOICED Piper jenny_dioco 0.9, TOPICS "en-labelcheck" → reels/2026-12-06-free-label-check-voiced.mp4, 40.4 s incl. end card, -17.5 dB, 48 kHz): free label check — 8 Art 19(1) items (RP name/address, nominal content, best-before/PAO, precautions, batch, function, INCI list, country of origin for imports) — dark cobalt + peach (#0B1D51/#FDBA8C). IG+FB+LI+TikTok 20:00 + YT Short 20:00 + Pinterest 20:10 (Cosmetic Labelling Tips). First comment: "Comment LABEL". Media commit 1b983df. Built 5 Dec ~21:45 PKT.
5 Dec run: all 5 Dec posts and pins PUBLISHED (no Pinterest errors). WebFetch of cosmeticsafetypro.com/blogs/ not permitted (permission timed out); December plan topics used.

7 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (Cosmetic Labelling Tips): country of origin on imported products — NOTE the plan said Art 19(1)(i) but the rule is the last sentence of Art 19(1)(a) (with RP name/address; verified legislation.gov.uk chapter VI); on container and packaging, indelible/legible/visible; address = UK/EU RP not factory — pale denim + mustard (#E8EEF6/#A16207). First comment: where made / where sold.
7 Dec 🌍 nl reel (VOICED Piper nl_BE-nathalie 0.9, TOPICS "nl-borderline" → reels/lang/nl-cosmetic-or-medicine.mp4, 48.8 s incl. end card, -17.7 dB, 48 kHz; CTA "nl" added): cosmetic or medicine? — function, presentation/claims, composition, site of application; "cures acne/eczema" = medicine; "kills bacteria" hand gel = biocide (Reg 528/2012; NVSC borderline FAQ); in doubt medicines law prevails (Dir 2001/83/EC Art 2(2)) — deep jade + lavender (#073B3A/#C4B5FD). IG+FB+LI+TikTok 16:00 + YT Short 16:00 + Pinterest 16:10 (Cosmetic Regulations UK & EU). Media commit afae7a0. Built 6 Dec ~21:40 PKT.
6 Dec run: all 6 Dec posts and pins PUBLISHED (no Pinterest errors). Blog check via fetch agent not attempted (time); December plan topics used.

8 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (Perfume & Fragrance Compliance): perfume label bottle vs box — Art 19 Reg 1223/2009 (legislation.gov.uk ch. VI): items on container AND packaging; ingredient list may be on packaging alone (19(1)(g)); batch on packaging only if too small (19(1)(e)); leaflet/tag + hand-in-book symbol for precautions/ingredients if impossible (19(2), Annex VII); nominal content exempt <5 g/5 ml, free samples, single-use (19(1)(b)) — vanilla + deep rose (#FBF4EC/#BE185D). First comment: ingredient list on bottle/box/both?
8 Dec reel (English, VOICED Piper jenny_dioco 0.9, TOPICS "en-rebrand" → reels/2026-12-08-rebranding-makes-you-responsible-person-voiced.mp4, 42.3 s incl. end card, -17.4 dB, 48 kHz): rebranding/private label makes a distributor the Responsible Person — own name/trademark, or modification that may affect compliance (EU Art 4(6); GB numbering Art 4(8) — legislation.gov.uk); then own PIF+CPSR, CPNP/SCPN, name on label. Translation-not-a-modification point NOT used (not verified in GB text) — dark slate violet + mint (#1E1B3A/#6EE7B7). IG+FB+LI+TikTok 20:00 + YT Short 20:00 + Pinterest 20:10 (Cosmetic Regulations UK & EU). Media commit 3a35da3. Built 7 Dec ~21:40 PKT.
7 Dec run: all 7 Dec posts and pins PUBLISHED (no errors). Blog check skipped (no direct WebFetch); December plan topics used.

9 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (Cosmetic Regulations UK & EU): when to update your CPNP/SCPN notification — Art 13(1) items (name/category, RP name/address, contact person, nanomaterials, CMRs, frame formulation) + Art 13(7) "update without delay" (legislation.gov.uk Art 13 original text); new product = notify before placing on market (gov.uk SCPN guidance) — pistachio + ocean blue (#EEF5E1/#0E4C92). First comment: changed anything since you notified? (Kept distinct from 2 Nov "Changed your formula? Update these" post by focusing on notification fields.)
9 Dec reel ⚡ (English, VOICED Piper jenny_dioco 0.82, TOPICS "en-omnibus9" → reels/2026-12-09-omnibus-ix-draft-bans-voiced.mp4, 48.2 s incl. end card, -17.8 dB, 48 kHz): Omnibus IX DRAFT (WTO notified 8 Jul 2026; still a draft per immconsultancy 27 Nov, coslaw, Certified Cosmetics, Obsidian, GPC Gateway) — 16 new Annex II entries (11 CMR-linked planned from 1 Feb 2027); CBD max 0.19% (THC ≤0.00025%); BHA max 0.07%, not in oral care/inhalable; others +12 months after entry into force, +24 sell-out; EU only, not GB — deep forest + hot pink (#0F2A1D/#F472B6). IG+FB+LI+TikTok 20:00 + YT Short 20:00 + Pinterest 20:10 (Regulatory Updates). First comment: CBD or BHA in your products? Media commit 9297d64. Built 8 Dec ~21:40 PKT. Do not reuse Omnibus IX unless it is adopted/published in the OJ (then: final dates angle).
8 Dec run: all 8 Dec posts and pins PUBLISHED (no errors). Blog check skipped (no direct WebFetch); December plan topics used.

10 Dec post (18:00 IG+FB+LI) + Pinterest 18:05 (CPSR & Safety Assessment): microbiological limits in the safety assessment — Cat 1 (eye area, mucous membranes, under-3s) ≤100 CFU/g or ml; Cat 2 ≤1,000 CFU/g or ml; E. coli, P. aeruginosa, S. aureus, C. albicans absent in 1 g/ml (SCCS Notes of Guidance 12th rev. Appendix 9 Table A.9; ISO 17516); Annex I Part A §3 specs for raw materials + product, challenge test results; low-risk products (>20% alcohol etc.) may be exempt if justified (ISO 29621; Annex I guidelines) — pale seafoam + deep violet (#E7F6F2/#5B21B6). First comment: micro test done? Kept distinct from 12 Nov stability/challenge-testing post by focusing on numeric limits.
10 Dec 🌍 pt reel (VOICED Piper pt_PT-tugão-medium 0.9 — first Piper pt voice; old pt checklist used Kokoro; TOPICS "pt-shades" → reels/lang/pt-shades-and-variants.mp4, 42.1 s incl. end card, -18.4 dB, 48 kHz; CTA "pt" added): shades & variants — each shade placed on the market is a product; exact formula per shade in the assessment; colourants Annex IV; check CPNP covers all shades; one combined safety report for a range only if shades differ only in colourant with no safety impact and it is justified (Decision 2013/674/EU guidelines, Part B footnote). CPNP multi-shade mechanics NOT verified (CPNP manual not fetchable) → kept to "check all shades are covered" — rosewood + butter yellow (#3B0A2A/#FDE68A). IG+FB+LI+TikTok 16:00 + YT Short 16:00 + Pinterest 16:10 (Cosmetic Regulations UK & EU). Media commit 84bdc19. Built 9 Dec ~21:45 PKT.
9 Dec run: all 9 Dec posts and pins PUBLISHED (no errors). Blog check skipped (time; fetch agent used for fact checks); December plan topics used.
