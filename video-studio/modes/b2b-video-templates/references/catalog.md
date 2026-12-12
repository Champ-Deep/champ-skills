# B2B video template catalog

84 templates lifted from Champ Studio (engine/champstudio/assets/templates/*.json). 53 full videos and 31 motion graphics.
Slots marked * are required. Kinds: text, media (image or clip), voiceover, music, color, list.

## social-ads (7)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `b2b-stat-ad` | Single Stat Ad | Hook question, one big number, proof line and CTA. Built for LinkedIn and paid social. | 16:9, 9:16, 1:1, 4:5 | 3 | hook* (text); stat* (text); stat_label* (text); proof (text); cta* (text); bg* (media); vo_hook (voiceover); vo_stat (voiceover); vo_cta (voiceover); music (music) |
| `carousel-slideshow` | Carousel Slideshow | Four full-bleed visuals with punchy captions and a branded end card. Turns a static carousel into a video ad. | 16:9, 9:16, 1:1, 4:5 | 5 | title* (text); image_1* (media); caption_1* (text); image_2* (media); caption_2* (text); image_3 (media); caption_3 (text); image_4 (media); caption_4 (text); cta_headline (text); cta* (text); music (music) |
| `data-offer-ad` | Data Sample Offer | Lead-gen ad for a free data sample: hook, a big record count with the filters you can pick, then claim CTA. | 16:9, 9:16, 1:1, 4:5 | 3 | hook* (text); count* (text); count_label* (text); filters_title (text); filters (list); cta_headline (text); cta* (text); bg* (media); vo_hook (voiceover); vo_offer (voiceover); vo_cta (voiceover); music (music) |
| `hook-benefits-cta` | Hook · Benefits · CTA | A bold one-line hook, three numbered benefits and a CTA. The workhorse paid-social format. | 16:9, 9:16, 1:1, 4:5 | 3 | hook* (text); hook_sub (text); benefits_title (text); benefits* (list); cta_headline (text); cta* (text); vo_hook (voiceover); vo_benefits (voiceover); vo_cta (voiceover); music (music) |
| `problem-solution-ad` | Problem to Solution Ad | Name the pain over a moody visual, flip to your fix with a product shot, back it with proof, close on a CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | problem* (text); solution_kicker (text); solution* (text); solution_body (text); proof (text); cta_headline (text); cta* (text); bg_problem* (media); product (media); vo_problem (voiceover); vo_solution (voiceover); vo_proof (voiceover); vo_cta (voiceover); music (music) |
| `retargeting-reminder` | Retargeting Reminder | For warm audiences who visited but didn't convert: a friendly nudge, three objection-busters and an urgent CTA. | 16:9, 9:16, 1:1, 4:5 | 3 | nudge* (text); nudge_sub (text); reasons* (list); urgency (text); cta* (text); vo_nudge (voiceover); vo_reasons (voiceover); vo_cta (voiceover); music (music) |
| `ugc-talking-head` | UGC Talking Head | Native-feeling vertical ad: a talking-head clip (uploaded or AI avatar) with a hook banner, a key-point pill, burned-in captions and an end card. | 16:9, 9:16, 1:1, 4:5 | 2 | talking_head* (media); hook* (text); point (text); cta_headline (text); cta* (text); vo_script* (voiceover); vo_cta (voiceover); music (music) |

## product-promo (6)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `before-after` | Before / After | Contrast life before and after your product: two full-bleed scenes with labels, a side-by-side metric comparison and a CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | before* (text); after* (text); before_img (media); after_img (media); metric_label* (text); before_value* (text); after_value* (text); cta_headline (text); cta* (text); vo_before (voiceover); vo_after (voiceover); vo_compare (voiceover); vo_cta (voiceover); music (music) |
| `feature-launch` | Feature Launch | Announce a new feature: dark reveal of the name, product visual, three benefits and a try-it CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | badge (text); feature* (text); tagline* (text); screen (media); screen_caption (text); benefits* (list); cta_headline (text); cta* (text); vo_intro (voiceover); vo_screen (voiceover); vo_benefits (voiceover); vo_cta (voiceover); music (music) |
| `integration-showcase` | Integration Showcase | Your product as the hub with up to six integrations around it, a benefit line and a CTA. | 16:9, 9:16, 1:1, 4:5 | 2 | headline* (text); tool_1* (text); tool_2* (text); tool_3* (text); tool_4 (text); tool_5 (text); tool_6 (text); benefit (text); cta_headline (text); cta* (text); vo_intro (voiceover); vo_hub (voiceover); vo_cta (voiceover); music (music) |
| `pricing-plans` | Pricing Plans | Hook, three plan cards with the middle one featured, and a start-trial CTA. Transparent pricing as a video. | 16:9, 9:16, 1:1, 4:5 | 3 | hook* (text); hook_sub (text); plan_1_name* (text); plan_1_price* (text); plan_1_line (text); plan_2_name* (text); plan_2_price* (text); plan_2_line (text); plan_3_name* (text); plan_3_price* (text); plan_3_line (text); plans_title (text); cta_headline (text); cta* (text); vo_hook (voiceover); vo_plans (voiceover); vo_cta (voiceover); music (music) |
| `product-walkthrough` | Product Walkthrough | Title card, three screenshot steps with slow pans and numbered captions, then a CTA. Ideal for onboarding and demos. | 16:9, 9:16, 1:1, 4:5 | 5 | title* (text); subtitle (text); screen_1* (media); step_1* (text); step_1_body (text); vo_step_1 (voiceover); screen_2* (media); step_2* (text); step_2_body (text); vo_step_2 (voiceover); screen_3* (media); step_3* (text); step_3_body (text); vo_step_3 (voiceover); cta_headline (text); cta* (text); vo_intro (voiceover); vo_cta (voiceover); music (music) |
| `whats-new-release` | What's New Release | Monthly release recap: version stamp, a list of what shipped, one spotlight screenshot and a see-the-changelog CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | version (text); title* (text); updates* (list); spotlight* (text); spotlight_body (text); screen (media); cta* (text); vo_intro (voiceover); vo_updates (voiceover); vo_spotlight (voiceover); vo_cta (voiceover); music (music) |

## explainers (5)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `faq-short` | FAQ Short | One customer question on brand orange, a clear answer with a supporting detail, then a CTA. Perfect for a weekly FAQ series. | 16:9, 9:16, 1:1, 4:5 | 3 | series (text); question* (text); answer* (text); detail (text); cta_headline (text); cta* (text); vo_question (voiceover); vo_answer (voiceover); vo_cta (voiceover); music (music) |
| `how-it-works-3-steps` | How It Works · 3 Steps | Title, three numbered steps with a progress bar, then a CTA. Explains any process in under 30 seconds. | 16:9, 9:16, 1:1, 4:5 | 5 | title* (text); subtitle (text); step_1* (text); step_1_body (text); vo_step_1 (voiceover); step_2* (text); step_2_body (text); vo_step_2 (voiceover); step_3* (text); step_3_body (text); vo_step_3 (voiceover); cta_headline (text); cta* (text); vo_intro (voiceover); vo_cta (voiceover); music (music) |
| `icon-explainer` | Icon Explainer | Three concepts as icon cards (symbol in a brand-coloured badge, label, one-liner), a summary line and a CTA. | 16:9, 9:16, 1:1, 4:5 | 3 | title* (text); icon_1 (text); label_1* (text); desc_1 (text); icon_2 (text); label_2* (text); desc_2 (text); icon_3 (text); label_3* (text); desc_3 (text); summary (text); cta* (text); vo_intro (voiceover); vo_concepts (voiceover); vo_cta (voiceover); music (music) |
| `kinetic-explainer` | Kinetic Explainer (60s) | Sixty-second kinetic-typography explainer: hook word, challenge, the shift, your solution, proof and CTA, paced by voiceover. | 16:9, 9:16, 1:1, 4:5 | 6 | hook_word* (text); hook_line (text); challenge* (text); shift_from* (text); shift_to* (text); solution* (text); keywords* (list); stat (text); stat_label (text); cta_headline (text); cta* (text); vo_hook (voiceover); vo_challenge (voiceover); vo_shift (voiceover); vo_solution (voiceover); vo_proof (voiceover); vo_cta (voiceover); music (music) |
| `presenter-explainer` | Presenter Explainer | A presenter or AI avatar on one side, the key points building up beside them, with a name lower third, intro card and CTA. | 16:9, 9:16, 1:1, 4:5 | 3 | title* (text); presenter* (media); presenter_name* (text); presenter_role (text); points_title (text); points* (list); cta_headline (text); cta* (text); vo_intro (voiceover); vo_talk* (voiceover); vo_cta (voiceover); music (music) |

## data-leadership (7)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `chart-reveal` | Chart Reveal | Four horizontal bars grow in, shortest to longest, with the winner in brand colour, then the insight and a CTA. Bar lengths are fixed; order your data ascending. | 16:9, 9:16, 1:1, 4:5 | 3 | kicker (text); title* (text); bar_1_label* (text); bar_1_value* (text); bar_2_label (text); bar_2_value (text); bar_3_label (text); bar_3_value (text); bar_4_label* (text); bar_4_value* (text); source (text); insight* (text); cta* (text); vo_intro (voiceover); vo_chart (voiceover); vo_cta (voiceover); music (music) |
| `compliance-tip` | Compliance Tip | A numbered compliance tip for regulated data (GDPR, HIPAA, CAN-SPAM, TCPA): the rule, a do/don't pair and a CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | tip_number (text); regulation* (text); title* (text); explain (text); do* (text); dont* (text); cta* (text); vo_intro (voiceover); vo_explain (voiceover); vo_dodont (voiceover); vo_cta (voiceover); music (music) |
| `expert-quote` | Expert Quote | A bold pull-quote from a leader with headshot and attribution, framed by a topic intro and a branded close. | 16:9, 9:16, 1:1, 4:5 | 3 | topic (text); quote* (text); name* (text); role (text); headshot (media); cta_headline (text); cta* (text); vo_intro (voiceover); vo_quote (voiceover); vo_cta (voiceover); music (music) |
| `industry-news-bulletin` | Industry News Bulletin | A branded news-desk format: dated bulletin header, the lead story over a visual, quick hits, and what it means for the viewer. | 16:9, 9:16, 1:1, 4:5 | 3 | show_name* (text); date (text); headline* (text); lead_img (media); hits* (list); takeaway* (text); cta* (text); vo_lead (voiceover); vo_hits (voiceover); vo_takeaway (voiceover); music (music) |
| `report-teaser` | Report Teaser | Promote a research report: cover moment, three headline findings, one hero number and a download CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | report_title* (text); report_sub (text); cover* (media); findings* (list); stat* (text); stat_label* (text); cta_headline (text); cta* (text); vo_cover (voiceover); vo_findings (voiceover); vo_stat (voiceover); vo_cta (voiceover); music (music) |
| `stat-reel` | Stat Reel | Three big numbers, one per scene on alternating light, dark and orange grounds, bookended by a title and a CTA. | 16:9, 9:16, 1:1, 4:5 | 5 | kicker (text); title* (text); stat_1* (text); label_1* (text); vo_stat_1 (voiceover); stat_2* (text); label_2* (text); vo_stat_2 (voiceover); stat_3* (text); label_3* (text); vo_stat_3 (voiceover); source (text); cta_headline (text); cta* (text); vo_intro (voiceover); vo_cta (voiceover); music (music) |
| `trend-listicle` | Market Trends Listicle | Title card, three to five trends revealed one by one, takeaway and CTA. Thought leadership for LinkedIn. | 16:9, 9:16, 1:1, 4:5 | 3 | kicker (text); title* (text); items* (list); takeaway* (text); cta* (text); bg (media); vo_intro (voiceover); vo_list (voiceover); vo_outro (voiceover); music (music) |

## social-proof (4)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `case-study-results` | Case Study Results | Client case study in five beats: cover, the challenge, the solution, three result numbers, and a CTA. | 16:9, 9:16, 1:1, 4:5 | 5 | client* (text); industry (text); headline* (text); cover (media); challenge* (text); solution* (text); result_1* (text); result_1_label* (text); result_2 (text); result_2_label (text); result_3 (text); result_3_label (text); cta_headline (text); cta* (text); vo_cover (voiceover); vo_challenge (voiceover); vo_solution (voiceover); vo_results (voiceover); vo_cta (voiceover); music (music) |
| `customer-testimonial` | Customer Testimonial | Customer photo or clip beside their quote, the result they got as a big number, and a CTA. | 16:9, 9:16, 1:1, 4:5 | 3 | customer_media (media); quote* (text); name* (text); role (text); company_logo (logo); result* (text); result_label* (text); cta_headline (text); cta* (text); vo_quote (voiceover); vo_result (voiceover); vo_cta (voiceover); music (music) |
| `logo-wall` | Logo Wall | Up to six customer logos pop into a clean grid under a trust headline, then a CTA. Empty tiles stay tidy. | 16:9, 9:16, 1:1, 4:5 | 2 | headline* (text); logo_1 (logo); name_1 (text); logo_2 (logo); name_2 (text); logo_3 (logo); name_3 (text); logo_4 (logo); name_4 (text); logo_5 (logo); name_5 (text); logo_6 (logo); name_6 (text); cta_headline (text); cta* (text); vo_wall (voiceover); vo_cta (voiceover); music (music) |
| `review-rating` | Review Rating | Your star rating as a hero number, a featured review on a card, and a CTA. Built for G2, Capterra or Google reviews. | 16:9, 9:16, 1:1, 4:5 | 3 | rating* (text); platform* (text); review* (text); reviewer* (text); badge (text); cta_headline (text); cta* (text); vo_rating (voiceover); vo_review (voiceover); vo_cta (voiceover); music (music) |

## sales-enablement (5)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `demo-booking-cta` | Demo Booking CTA | Short demo-booking push: pain question, what they'll see in the demo, and a calendar-card CTA. | 16:9, 9:16, 1:1, 4:5 | 3 | hook* (text); agenda_title (text); agenda* (list); length (text); promise (text); cta* (text); vo_hook (voiceover); vo_agenda (voiceover); vo_cta (voiceover); music (music) |
| `email-thumbnail-loop` | Email Thumbnail Loop | A 5-second silent loop for email GIF thumbnails: personalised greeting, a play button and the company name. Batch with a CSV of prospects. | 16:9, 9:16, 1:1, 4:5 | 2 | line_1* (text); line_2* (text); bg (media) |
| `lead-magnet-promo` | Lead Magnet Promo | Promote a gated guide or ebook: hook, a branded cover mock-up with what's inside, and a download CTA. | 16:9, 9:16, 1:1, 4:5 | 3 | hook* (text); guide_type (text); guide_title* (text); inside* (list); cta_headline (text); cta* (text); vo_hook (voiceover); vo_guide (voiceover); vo_cta (voiceover); music (music) |
| `personalized-prospect` | Personalized Prospect Video | One-to-one prospecting video, batch-ready: greets {first_name}, names what you noticed at {company}, how you help, proof and a booking CTA. | 16:9, 9:16, 1:1, 4:5 | 5 | greeting* (text); intro_line (text); observation* (text); helps* (list); proof (text); proof_label (text); cta_headline (text); cta* (text); bg (media); vo_greeting (voiceover); vo_observation (voiceover); vo_helps (voiceover); vo_proof (voiceover); vo_cta (voiceover); music (music) |
| `ten-ways-client` | 10 Ways [Client] Can Use Data | Personalised listicle for a named prospect: ten concrete use cases in two pages, framed by an intro and a booking CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | company* (text); title* (text); subtitle (text); bg (media); ways_1* (list); ways_2* (list); cta_headline (text); cta* (text); vo_intro (voiceover); vo_ways_1 (voiceover); vo_ways_2 (voiceover); vo_cta (voiceover); music (music) |

## events (6)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `event-countdown` | Event Countdown | Social countdown teaser: a giant number of days to go, the event over a visual, then a register CTA. No voiceover needed. | 16:9, 9:16, 1:1, 4:5 | 3 | days* (text); days_label (text); event* (text); details (text); bg (media); cta* (text); music (music) |
| `event-recap` | Event Recap | Three highlight moments, the event in numbers and a thank-you with what's next. For the morning after. | 16:9, 9:16, 1:1, 4:5 | 5 | event* (text); photo_1 (media); caption_1* (text); photo_2 (media); caption_2 (text); photo_3 (media); caption_3 (text); stat_1* (text); stat_1_label* (text); stat_2 (text); stat_2_label (text); thanks* (text); cta* (text); vo_highlights (voiceover); vo_numbers (voiceover); vo_cta (voiceover); music (music) |
| `save-the-date` | Save the Date | An elegant, music-only save-the-date: the date as hero, the event over a visual, and an add-to-calendar card. | 16:9, 9:16, 1:1, 4:5 | 3 | date* (text); event* (text); place (text); bg (media); note (text); cta* (text); music (music) |
| `speaker-announcement` | Speaker Announcement | Announce a speaker: branded reveal, headshot with name, title and talk, then a get-your-ticket CTA. | 16:9, 9:16, 1:1, 4:5 | 3 | event* (text); headshot (media); name* (text); role* (text); talk (text); cta_headline (text); cta* (text); vo_reveal (voiceover); vo_speaker (voiceover); vo_cta (voiceover); music (music) |
| `trade-show-invite` | Trade Show Invite | Invite prospects to your booth: show name over a visual, booth number with dates, reasons to stop by, and a book-a-meeting CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | show* (text); bg (media); booth* (text); dates* (text); city (text); reasons* (list); cta_headline (text); cta* (text); vo_intro (voiceover); vo_booth (voiceover); vo_reasons (voiceover); vo_cta (voiceover); music (music) |
| `webinar-promo` | Webinar Promo | Promote a live webinar: title over a visual, date card with speakers, what attendees will learn, and a save-your-seat CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | title* (text); subtitle (text); bg (media); day* (text); month* (text); time (text); speakers* (list); learn* (list); cta_headline (text); cta* (text); vo_intro (voiceover); vo_details (voiceover); vo_learn (voiceover); vo_cta (voiceover); music (music) |

## recruitment (6)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `candidate-tips` | Candidate Tips | Three numbered career or interview tips, one per scene, bookended by a title and a CTA. Ideal for recruitment brands. | 16:9, 9:16, 1:1, 4:5 | 5 | title* (text); tip_1* (text); tip_1_body (text); vo_tip_1 (voiceover); tip_2* (text); tip_2_body (text); vo_tip_2 (voiceover); tip_3* (text); tip_3_body (text); vo_tip_3 (voiceover); cta_headline (text); cta* (text); vo_intro (voiceover); vo_cta (voiceover); music (music) |
| `employee-spotlight` | Employee Spotlight | Celebrate a team member: portrait with name and role, their quote in their words, three fun facts, and a join-us CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | portrait (media); name* (text); role* (text); tenure (text); quote* (text); facts (list); cta* (text); vo_intro (voiceover); vo_quote (voiceover); vo_facts (voiceover); vo_cta (voiceover); music (music) |
| `job-of-the-week` | Job of the Week | Spotlight one open role: title with location, type and level chips, three responsibilities, the package line and an apply CTA. | 16:9, 9:16, 1:1, 4:5 | 3 | role* (text); location (text); job_type (text); level (text); duties* (list); package (text); cta* (text); vo_role (voiceover); vo_duties (voiceover); vo_cta (voiceover); music (music) |
| `life-at-company` | Life at Company | Four culture moments, each with a value word and caption, closing on a careers CTA. Your employer brand in 20 seconds. | 16:9, 9:16, 1:1, 4:5 | 5 | company* (text); photo_1 (media); word_1* (text); caption_1 (text); photo_2 (media); word_2* (text); caption_2 (text); photo_3 (media); word_3 (text); caption_3 (text); photo_4 (media); word_4 (text); caption_4 (text); cta_headline (text); cta* (text); vo_story (voiceover); vo_cta (voiceover); music (music) |
| `video-job-description` | Video Job Description | A full job description as video: role overview, what you'll do, what you'll bring, the perks and how to apply. | 16:9, 9:16, 1:1, 4:5 | 5 | role* (text); team (text); bg (media); mission (text); do* (list); bring* (list); perks* (list); cta* (text); apply_note (text); vo_intro (voiceover); vo_do (voiceover); vo_bring (voiceover); vo_perks (voiceover); vo_cta (voiceover); music (music) |
| `we-are-hiring` | We're Hiring | Hiring announcement: bold headline over a team visual, open roles, three reasons to join, and an apply CTA. | 16:9, 9:16, 1:1, 4:5 | 4 | headline* (text); team (media); roles_title (text); roles* (list); reasons* (list); cta_headline (text); cta* (text); vo_intro (voiceover); vo_roles (voiceover); vo_reasons (voiceover); vo_cta (voiceover); music (music) |

## company-news (2)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `holiday-greeting` | Holiday Greeting | A warm, music-only seasonal greeting: greeting over a festive visual, a short message, and a branded sign-off. | 16:9, 9:16, 1:1, 4:5 | 3 | greeting* (text); message (text); bg (media); signoff* (text); music (music) |
| `milestone-celebration` | Milestone Celebration | Celebrate a company milestone: a giant number with confetti, the story behind it over a visual, thank-yous, and a sign-off. | 16:9, 9:16, 1:1, 4:5 | 4 | number* (text); unit* (text); story (text); photo (media); thanks (list); signoff* (text); cta (text); vo_number (voiceover); vo_story (voiceover); vo_thanks (voiceover); vo_signoff (voiceover); music (music) |

## brand-utility (5)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `caption-bar` | Caption Bar | Overlay: a branded caption bar with a small label for key messages, quotes or translations. Drop on any track in the editor. | 16:9, 9:16, 1:1, 4:5 | 1 | label (text); text* (text) |
| `logo-reveal-intro` | Logo Reveal Intro | A four-second branded opener: brand-colour panels sweep across, then the logo pops on dark with the tagline. Put it before any video. | 16:9, 9:16, 1:1, 4:5 | 2 | tagline (text); music (music) |
| `lower-third` | Lower Third | Name and title bar that slides in over footage. Drop it on any track in the editor. | 16:9, 9:16, 1:1, 4:5 | 1 | name* (text); role (text); accent (color) |
| `outro-end-screen` | Outro End Screen | A YouTube-style end screen: thank-you beat, then logo, CTA, website and two 'watch next' tiles to place end-screen links on. | 16:9, 9:16, 1:1, 4:5 | 2 | thanks (text); cta* (text); handle (text); next_label (text); music (music) |
| `transition-stinger` | Transition Stinger | Overlay: a 1.2-second brand-colour wipe with a logo flash to hide a cut between two clips. Centre it on the edit point. | 16:9, 9:16, 1:1, 4:5 | 1 |  |

## motion-graphics (31)

| id | name | what it is | aspects | scenes | slots |
|---|---|---|---|---|---|
| `mg-callout-badge` | Burst Badge | Spinning starburst badge that pops on with a short word ,  NEW, LIVE, 50% OFF. | 16:9, 9:16, 1:1, 4:5 | 1 | badge* (text); accent (color) |
| `mg-callout-checklist` | Checklist | Three points that tick in one by one with accent markers. | 16:9, 9:16, 1:1, 4:5 | 1 | title (text); item_1* (text); item_2 (text); item_3 (text); accent (color) |
| `mg-callout-pointer` | Pointer Callout | A pulsing dot with a leader line and a label that sizes itself ,  point at anything on screen. | 16:9, 9:16, 1:1, 4:5 | 1 | label* (text); accent (color) |
| `mg-callout-price` | Price Tag | Tilted price tag whose price counts up, with a small label. | 16:9, 9:16, 1:1, 4:5 | 1 | label (text); price* (text); accent (color) |
| `mg-cta-button` | CTA Button | Call-to-action button that fits its text and pulses, with an optional URL beneath. | 16:9, 9:16, 1:1, 4:5 | 1 | cta* (text); url (text); accent (color) |
| `mg-cta-swipe-up` | Swipe Up | Bouncing chevrons above a short call to action ,  made for stories and reels. | 16:9, 9:16, 1:1, 4:5 | 1 | cta* (text); accent (color) |
| `mg-cta-url` | Browser URL Bar | A browser address bar where your URL types itself in, with a blinking cursor. | 16:9, 9:16, 1:1, 4:5 | 1 | url* (text); accent (color) |
| `mg-endcard` | End Card | Full-frame brand gradient end card with logo, a headline that pops in word by word, and contact line. | 16:9, 9:16, 1:1, 4:5 | 1 | headline* (text); detail (text) |
| `mg-lt-accent-line` | Accent Line Lower Third | Name revealed word by word above an accent rule; the title types in letter by letter. | 16:9, 9:16, 1:1, 4:5 | 1 | name* (text); role (text); accent (color) |
| `mg-lt-bracket` | Bracket Lower Third | Accent bar with a name that drops in letter by letter and a coloured title. | 16:9, 9:16, 1:1, 4:5 | 1 | name* (text); role (text); accent (color) |
| `mg-lt-glass` | Glass Card Lower Third | Translucent card with an accent edge; the card widens to fit the name. | 16:9, 9:16, 1:1, 4:5 | 1 | name* (text); role (text); accent (color) |
| `mg-lt-location` | Location Tag | Map-pin marker that drops in beside a place name and a detail line. | 16:9, 9:16, 1:1, 4:5 | 1 | place* (text); detail (text); accent (color) |
| `mg-lt-pill` | Pill Lower Third | Rounded pill that grows to fit the name, with the title sliding in underneath. | 16:9, 9:16, 1:1, 4:5 | 1 | name* (text); role (text); accent (color) |
| `mg-lt-social` | Social Handle Lower Third | White pill with a coloured badge and your handle, labelled with the platform. | 16:9, 9:16, 1:1, 4:5 | 1 | handle* (text); platform (text); accent (color) |
| `mg-lt-two-tone` | Two-Tone Lower Third | Stacked name and title bars that each resize to their text ,  broadcast style. | 16:9, 9:16, 1:1, 4:5 | 1 | name* (text); role (text); accent (color) |
| `mg-social-follow` | Follow Button | A button that pulses while a cursor taps it, with your handle underneath. | 16:9, 9:16, 1:1, 4:5 | 1 | cta* (text); handle (text); accent (color) |
| `mg-social-handles` | Social Handles | Three contact lines (LinkedIn, Instagram, website) sliding in one after another; empty lines hide. | 16:9, 9:16, 1:1, 4:5 | 1 | linkedin (text); instagram (text); website (text); accent (color) |
| `mg-stat-bars` | Bar Chart | Three horizontal bars that grow to their values (0-100) with counting labels. | 16:9, 9:16, 1:1, 4:5 | 1 | title (text); label_1 (text); label_2 (text); label_3 (text); value_1 (number); value_2 (number); value_3 (number); accent (color) |
| `mg-stat-counter` | Big Number | A headline number that counts up, with a label that rises in beneath an accent rule. | 16:9, 9:16, 1:1, 4:5 | 1 | value* (text); label (text); accent (color) |
| `mg-stat-kpis` | KPI Trio | Three headline metrics that count up in sequence, separated by thin dividers. | 16:9, 9:16, 1:1, 4:5 | 1 | kpi_1* (text); kpi_2 (text); kpi_3 (text); label_1 (text); label_2 (text); label_3 (text); accent (color) |
| `mg-stat-progress` | Progress Bar | A labelled bar that fills to a percentage while the number counts up. | 16:9, 9:16, 1:1, 4:5 | 1 | label (text); percent* (number); accent (color) |
| `mg-title-boxed` | Boxed Title | Bold headline on a colour block that fits the text, with a dark label tab above. | 16:9, 9:16, 1:1, 4:5 | 1 | label (text); headline* (text); accent (color) |
| `mg-title-cascade` | Cascade Title | Uppercase headline whose letters drop in from the centre out, under a spaced-out kicker. | 16:9, 9:16, 1:1, 4:5 | 1 | kicker (text); headline* (text); accent (color) |
| `mg-title-chapter` | Chapter Card | Outlined chapter number with a spaced label, a divider and the chapter title. | 16:9, 9:16, 1:1, 4:5 | 1 | number (text); title* (text); accent (color) |
| `mg-title-kinetic` | Kinetic Word Title | Headline words pop on one after another, then an accent rule and subhead; words pop off at the end. | 16:9, 9:16, 1:1, 4:5 | 1 | headline* (text); subhead (text); accent (color) |
| `mg-title-lines` | Line Reveal Title | Multi-line headline where each line slides up from behind a mask, beside an accent bar. | 16:9, 9:16, 1:1, 4:5 | 1 | headline* (text); accent (color) |
| `mg-title-quote` | Quote Card | Large serif quote that fades in word by word, with an accent quote mark and attribution. | 16:9, 9:16, 1:1, 4:5 | 1 | quote* (text); author (text); accent (color) |
| `mg-title-split` | Split Title | Two-line title: the first line slides in from the left, the accent line from the right. | 16:9, 9:16, 1:1, 4:5 | 1 | line_1* (text); line_2 (text); accent (color) |
| `mg-transition-circle` | Circle Burst | A brand-colour circle bursts out from the centre to cover the frame, then dissolves. | 16:9, 9:16, 1:1, 4:5 | 1 | accent (color) |
| `mg-transition-panels` | Panel Wipe | Two brand panels sweep across the frame ,  drop it over a cut. | 16:9, 9:16, 1:1, 4:5 | 1 | accent (color); second (color) |
| `mg-transition-stripes` | Stripe Wipe | Five staggered stripes slide across and away ,  a quick, energetic cut cover. | 16:9, 9:16, 1:1, 4:5 | 1 | accent (color) |
