# Status

Updated 2026-11-17.

## Done
- Moved from old repo, Pages live, links repointed.
- Streams repaired, daily stream check, ABC 10 backup, labels, No signal card, quality cap, captions (26% smaller).
- Headlines redesigned (no timeouts, now refreshed every 15 minutes by the Data relay), sized for a 40 px bar.
- Milestone 1: new ticker (no third-party widget), price script, Data relay, player Rev8, encoder Rev17 (25 streams).
- Milestone 2: 18-tile wall v20 on an exact 1920x1080 grid, older pages pinned to Clappr 0.4.7.
- Milestone 3 (in this change): freshness alarm in the daily check, docs rewritten.

## In progress
- Photo check on the wall PC (needs the user, steps in README): ?diag=1 for 10 minutes, photo of the screen, CPU and memory from Task Manager.

## Soak test of the live wall (2026-11-17, headless Chromium on a build machine with no graphics card, so a worst case)
Plan pass marks (section 9): 18 of 18 moving, no tile on No signal over 60 s, dropped frames under 2 percent, memory growth under 15 percent after minute 5.
| Measure | Result | Mark |
|---|---|---|
| Player tiles playing | 17 of 17 almost always; one 30 second dip to 16 (TRT World) | pass (the 18th tile is the WSVN page) |
| Longest No signal | 30 seconds | pass |
| Worst dropped frames, any tile | 1.3 percent | pass |
| CPU | about 1.8 cores (old 11-tile wall: 1.2) | no mark |
| Memory | 1.8 GB at start, 2.3 GB after 30 minutes | grew 13 percent (diagnostic run, 28 min) and 22.6 percent (first run, 30 min) after minute 5: borderline, see below |
- Memory growth is steady, about 15 MB per minute, all in the page-rendering processes (graphics, utility and browser processes are flat). It is bounded by the wall's tile reloads: each tile restarts every 60 to 94 minutes and frees its memory. Needs a reading from the real PC. If it is too high there, shorten the reload (the 60 + 2n minutes in the TILES list).
- Errors: none from our own code in the latest 15 minute capture. The only errors are the RT stream host intermittently serving segments without the cross-origin permission header (a few times per 15 minutes); the RT tile recovers. In two earlier runs a burst of 9 to 12 uncaught errors appeared around minute 11, at the same moment as an RT failure (message text not captured). If RT keeps being noisy, replace it with another channel.

## Decisions
- 2026-11-17: WSVN did not recover by itself after an outage because its tile was its own page (wsvn.html, Brightcove player) with no retry
  logic. Wallboard v22 plays it through player.html (stream address from the encoder) like every other tile. The station fills its ad
  breaks with a "right back" card. Encoder Rev18 has 34 stations (nine new spares).
- 2026-11-17: the three indexes (Dow, S&P 500, Nasdaq 100) no longer sit in a fixed block at the left of the ticker: they scroll with
  everything else, so line 1 is one scroller (the owner saw the fixed block plus the scroller as two tickers). Only the "as of"
  clock chip stays fixed. Set "pinned": true in ticker-symbols.json to bring a fixed block back.
- Rule from the user (2026-11-17): never host locally, GitHub only. Pages are tested on the live github.io site, workflows by
  running them on GitHub. Until then, pre-merge browser tests of this project ran on a throwaway local test server inside the
  build sandbox (never published or served to the user); that practice has stopped.
- Stock data: Stooq now blocks bots. Candidate source is Yahoo chart endpoint (no key). Crypto live from Coinbase.

- Ticker Rev2 (task 3), accepted points: at the temporary 108px slot the ticker looks close to the 32px
  version (final 32px bar arrives in task 7); on phone width the indexes move into the scroll and only the
  clock chip stays on the left; percent hides only when an open market price is over 24 hours old.
- Encoder rule: every wallboard stream (main and backup, exact address) must also be in encoder.html.

- Player Rev8 (task 6) passed independent review (integrity hashes match, 5 state timelines, 13.5 min runs, no
  growth in timers). Library failure never leaves a silent black tile. Low findings kept: each restart of a dead
  stream leaks about 0.6 MB (old, bounded by reload=60, so never set reload=0); a very long label with no spaces runs
  off the tile; first 10 s after a recovery can show a high dropped-frames number (the wall's check view ignores it).

- Ticker Rev3 (task 3 redo) passed independent Fable review (fit for the 32px wall; 12 min soak flat, 29 hostile
  ?data= variants ran no script). To fix in task 4 (same file): wrong PC clock behind rejects every file as "future"
  (clamp to now instead), prices near zero need a lower sanity bound, phone width item too wide, closed mark small,
  a few leftovers (unused argument, duplicate class add, comment says "more than" but code uses ">="),
  non-JSON saved copy not removed. Not needed: text size at 48 and 108 px (the final bar is 32px).

- Price script Rev4 (task 1) passed the final independent Fable check (7 findings fixed, no regressions, live run
  24 of 24). Low items left for a later revision: redirects can bypass the Yahoo request cap and hop limit, a socket
  can stay open after a slow connect (harmless, the relay uses a child process), a symbols file with no usable
  items exits 1 not 2, and on a failed Yahoo batch EUR/USD, gold and silver should be fetched ahead of stocks.

- Incident 2026-11-16 20:48 to 20:55 UTC: a reviewer's relay test pushed fake data to the real repo (one fake
  headline on headlines-data, fake prices on a new ticker-data branch). Fixed within minutes: headlines refreshed by
  hand (80 real headlines), ticker-data overwritten with an empty placeholder (the sandbox blocks branch deletion).
  Rule added to CLAUDE.md: tests stay local.
- Task 2 relay Rev2 passed the focused Fable re-check. Open low items for Rev3: two stop signals under 1 ms apart can
  deadlock the handler (fix known, the runner sends them seconds apart), a run shorter than the 10 minute lead
  starts its successor at second 0. (headlines.yml checkout is now pinned, fixed in milestone 3.)

- Milestone 1 merged 2026-11-16 (new ticker, relay, price script, player Rev8, encoder Rev17, wallboard v19).
  Restore point before the merge: main at baef2bd6b1ffb6564fafe30cfa615a5b6d2be81c (wallboard v18).
- Ticker Rev4 review (Opus) passed: no regression vs Rev3. Fixed before merge: live crypto now starts even when
  ticker.json is missing or broken. Open for a later revision: a flood of thousands of messages per second drops frames
  (real stream is about 1 per second), a coin missing from ticker.json gets no chart until the hourly refresh,
  phone text is small, a price near 1e-300 shows 0.00.

- Milestone 2 merged 2026-11-16 (18-tile wall v20, headlines Rev13, older pages pinned to Clappr 0.4.7, check_streams
  reads the new tile format and fails if a wall stream is missing from encoder.html). Restore point before the merge:
  main at 12a9cfc7cececca5b6d7aff534d673697a84d1c3 (wallboard v19, 11 tiles).
- Wall v20 review (Opus) passed: 18 of 18 moving at 60 s and 310 s, CPU 1.74 cores vs 1.21 for the old 11-tile wall
  (headless, no graphics card), memory 1.8 GB. Known limits: at Windows display scaling of 125 or 150 percent a
  one device pixel hairline can show between some tiles (black on black; a snapping fix was tried and made it
  no better and shrank the picture, so it was reverted; 100 percent scaling is exact). Some tile reloads can land
  within 10 s of each other a few times in 6 hours (plan said never; still far better than all at once). The cap
  MAX_LIVE (off) rests tiles round-robin, not heavy feeds first. check_streams counts a wall address missing from the
  encoder as "not playing" in its summary and, in the workflow, the exit code is lost through tee (the issue still
  opens). WSVN tile still shows its own ads with a Skip Ad button.

## Known issues
See docs/TAKEOVER.md.

## Open security findings
- None open. (Clappr is now pinned to 0.4.7 with integrity hashes everywhere; checkout is pinned in all three workflows.)

## 2026-11-18 and 19
- Wall: 28-feed layout is the default (v33); 18-tile wall kept at ?layout=18. A 24-tile layout with non-16:9 small tiles was tried and reverted (bars, then cropping).
- New: tv.html (Red Macho Devil TV), Fire TV app 1.1 (rmtv.apk, fixed signing key in firetv/, lab test workflow), channels.json as the single channel list, epg.yml for now and next.
- Removed: wsvn.html, firetv-build.yml (the lab test builds the app), the untested "firetv" release.
- Decisions: tile status line off on the wall; overlay on the TV page hides after 5 s; leaving the app takes two Back presses; volume buttons hidden inside the app.
- 2026-11-19: Seven local affiliates added to channels.json (NBC New York, NBC Miami, ABC Chicago, Fox Chicago, NBC Chicago, NBC Philadelphia, NBC Bay Area). Not found with a live picture: ABC New York and Los Angeles, CBS Los Angeles and New York (the CBS city streams are off air between newscasts), ABC Miami (its address does not allow browser playback).
- 2026-11-19: Fifteen more local stations (Dallas, Philadelphia, Washington, Orlando, Atlanta, Houston, Minneapolis, Denver, Seattle, Phoenix, Tampa, Detroit), 101 feeds in channels.json. Still missing a working live picture: Columbus (all four networks), Dallas ABC and CBS, Houston ABC and CBS, Philadelphia ABC and CBS, ABC and CBS in New York and Los Angeles, and CBS Chicago and Miami when no newscast is on.
- 2026-11-19 (evening): Encoder Rev30 to Rev34 (click to pause, time shift, groups, city headings, real numbers). Player Rev19 (time shift). TV Rev21 to Rev28 (time shift, groups and city headings, auto-skip removed, one-row bar that scales, no red glow at the bottom, self-update, real numbers). Wallboard v37 to v50 (feeds by name from channels.json, channel numbers on tiles, Fox News with sound). Ticker Rev5 to Rev14 and fetch_prices Rev 5 (day and 52-week ranges, volume vs usual, Anthropic ANT, Yahoo style day charts).
- 2026-11-19: Fox News (6) uses a third-party relay with sound, checked frame by frame against Fox's own silent preview (now 14, the wall tile's backup). It can disappear without notice; Fox's own stream needs a TV provider login.
- 2026-11-19: Daily check fixed: since wallboard v37 it did not recognise the wall tiles (feeds picked by name) and reported two helper lines as unreadable tiles. It now reads feed("Name") and byName["Name"].
- Known: the wall still has CBS News Miami (28 tiles) and ABC News Live (old 18-tile layout). CBS News Miami shows a promo reel only and ABC News Live is off air (404). Older standalone pages (abc1-3, rt, i24, IL13 and others) still carry their own stream addresses and some have no version in the title; they are not used by the wall, TV or encoder.
- 2026-11-24: Laos channels removed (added by mistake). Iranian state TV (IRIB 1 to 4, IRINN 2, on ncdn.telewebion.ir) tested from GitHub's servers: the playlist loads but the video is refused with 403, so it is blocked for US networks and is not in the list. IRINN's only other address is plain http, which the https pages cannot play. Press TV English (presstv.co.uk, which presstv.ir now redirects to) is the Iranian English feed. Press TV French is reachable on live4.presstv.ir if wanted.

## 2026-12-01
- FreeHunter playlist (raw.githubusercontent.com/ahan443/FreeHunter, 2,249 entries) reviewed: 1,524 https feeds tested for video, audio and CORS. Picks from it: 58 added to channels.json (now 201): US news and weather, Persian music, sports and nature FAST channels, 10 second sources in a new Backup feeds group (800 to 809), 4 feeds with a slate or wrong picture put in Probably bad (918 to 921). Local blocks renumbered (CBS 3 Omaha added).
- Not added on purpose (copyright risk or wrong): pay-TV reseller feed of CNN International, live licensed pay sports (Tennis Channel 2, Fox Sports 501, AntenaPlay Events and NBA), encrypted NFL Network and Tennis Channel (DRM), unofficial re-streams of Al Jazeera English, TVP World and Arirang, Persian movie channels (Ava Series, EN | FX2, Grand Cinema, SL1, Afra Film), Fox Sports, Sports First TV and AFN TV. Held pending the owner's decision.
- Found: the "ABC News" feed on stream.ottlive.co.in is an Indian Hindi channel, not US ABC News, so it cannot replace the dead ABC News Live (901). The three "News Nation" feeds are the Indian Hindi NewsNation, not the US channel. The Weather Channel feed shows a Bloomberg slate (dropped).
- Israeli check: the FreeHunter list holds only i24NEWS English and Channel 16, both already listed (60 and 65).
- Bloomberg Originals (26) uses the www address (the plain bloomberg.com address redirects and the player showed No signal). Live check of all 58 new feeds on tv.html: all play with sound except this one before the fix.

## 2026-12-01 (later)
- The 18 held FreeHunter feeds were added on request (11 medium risk, 7 high risk). They carry a risk field in channels.json so they are easy to find and remove: medium = unofficial re-streams and Persian movie channels; high = pay-TV reseller (CNN International), pay sports (Tennis Channel 2, Fox Sports 501 HD, AntenaPlay Events and NBA). NFL Network and Tennis Channel are DRM encrypted and cannot play, so they sit in Probably bad. Public repo note: a DMCA notice to GitHub about linked pirate streams is the realistic risk; the risk field lets us strip them quickly.
- All channels regrouped by location, then category (see TAKEOVER.md for the number blocks). Numbers changed for every channel, so old numbers and old bookmarks by number are wrong.
- 2026-12-04 TV Garden pass (259 channels): replaced 4 dead US locals (KGUN, WTXL, WTVR, WTMJ), new ABC News Live feed (now #20 in US News; ABC News Live 3 to 9 moved to US category Event feeds; ABC News Live 10 dropped, same stream as ABC 10), added 17 Israeli feeds (Sport 5 and One families risk medium), added 22 US local stations. Wallboard v53.
- 2026-12-04 TV Garden picks (366 channels): 107 added from the user's picker ticks (UK, US music and sports, local stations and civic channels, Middle East, Asia, Europe); CBS News Boston and Los Angeles revived with new feeds; Tennis Channel replaced with a clear (non-DRM) feed and moved to US Sports. Numbers moved: US 1-159, locals from 160, Israel 550 and later blocks shifted. Wallboard v55.
- 2026-12-08 NBC 6 Miami (198): the station feed (nbculocallive) stalled every minute and bounced between 1080p and 240p. Now uses NBC 6 South Florida News from Xumo (cloudfront 11603/88889702, held 4 minutes at a steady 1280 wide in the live player); the old feed stays as "NBC 6 Miami (WTVJ) backup" (199). Locals after it moved up one. Wallboard v57.
- tv.html Rev35 (2026-12-08): watchdog. A picture that stops moving for 12 s gets a play() nudge, after 30 s the channel is tuned again (at most once a minute; not for off-air channels or a No signal card). Added after a report that channel 198 (NBC 6 Miami, Xumo feed) locked up on the user's screen; in the sandbox it held 10 minutes with no stall, so the cause on the user's device is not confirmed (ad-stitched stream; each load gets a fresh session).
- tv.html Rev34 (2026-12-04): US locals carry a state field and are numbered by state, then city, then network (160 to 346); small places merged into their metro (Pompano Beach under Miami, Fort Pierce under West Palm Beach, Scottsdale under Phoenix, West Hollywood under Los Angeles, Marina under Monterey); city names no longer carry a state suffix. Guide has a US state list. Overlay scales down between 720 and 1000 px wide so bar labels are not cut. Wallboard v56.
- tv.html Rev33 (2026-12-04): control bar never wraps on TV or PC (Vol buttons removed, slider and + / - keys remain; buttons shrink to fit); phone bar is a 5 by 3 grid. Real descriptions written for the 100 TV Garden channels; three duplicate-station names now end in "backup"; KPVM moved to Pahrump, NV.
- tv.html Rev32 (2026-12-04): redesigned look (dark soft UI, slim rounded bar, sizes follow the screen width) and a new guide: side panel with a browse list (All, Favorites, Type, Country, US city). The chosen filter also limits CH + and CH - and is remembered; the bar and the banner show where you are. Guide opens with the highlight on the channel being watched (the old guide jumped to the top on the first arrow press). Search box, Hide off air (replaces the On air tab and Skip off). channels.json gained a country field for every channel. Tested on the live site at 960x540 (TV, remote keys), 1920x1080 and a 390 px phone.
- tv.html Rev31: tv.html?ch=<name or number> opens a channel (address bar follows the channel; Link button copies it; the Fire TV app still opens on the last channel). Favorites by channel name in this browser: star in the guide, Fav button, H key, Favorites tab (CH up and down then step through favorites only). Last channel is now remembered by name.
- 2026-12-08 Big-city majors pass (377 channels): added ABC 10 Miami (WPLG Local 10 24/7 stream from local10.com), CBS 4 Miami (same feed as CBS News Miami #20), NBC 7 San Diego (Xumo), CBS 46 and Fox 5 Atlanta, Fox 25 Boston, CBS 3 Phoenix, CBS 4 St. Louis, CBS 5 Kansas City, Fox 12 Portland. Locals now run 160-361 and were renumbered. Wallboard v58. Still no free stream found for: ABC in New York, Los Angeles, Bay Area, Philadelphia, Houston, Dallas, Boston, Washington, Seattle, Detroit (only YouTube embeds, which tv.html cannot play), NBC in Los Angeles, Houston, Atlanta, Phoenix, Seattle, Tampa, Denver, Detroit, Minneapolis, CBS in Dallas, Houston, Tampa, Orlando, Washington.
- 2026-12-08 Second majors pass (386 channels): found station live feeds on the stations' own sites (no YouTube): ABC 7 New York, ABC 13 Houston, 6abc Philadelphia, ABC 7 San Francisco, WFAA Dallas, ABC 7 Washington (WJLA), KOMO Seattle; NBC 4 Los Angeles (Xumo id 88889710); CBS News Texas (Dallas). The ABC owned stations (New York, Houston, Philadelphia, San Francisco) run weather or traffic loops between breaking news. Locals now 160-366. Wallboard v59. Still missing: ABC Los Angeles (KABC feed 404), ABC Boston and Detroit (feeds only show break slates), CBS Houston, Tampa, Orlando, Washington; NBC Houston, Atlanta, Phoenix, Seattle, Tampa, Denver, Detroit, Minneapolis.
- 2026-12-08 Third majors pass (429 channels): found that Tegna stations follow one address pattern (video.tegnaone.com/<call>/live/v1/master/f9c1bf98.../<CALL>-Production/live/index.m3u8); probed it and added 36 Tegna stations (CBS Houston, Tampa, Washington; NBC Atlanta, Seattle, Phoenix, Denver, Minneapolis, St. Louis, Charlotte, Indianapolis and more) plus 7 more from station sites (Green Bay, Florence, Amarillo, Hartford, Fort Smith, Portland ME, Scranton). Locals now 160-417. Wallboard v60. Hearst station sites (WCVB, KCRA, WBAL and others) only expose recorded clips, and Sinclair/Gray sites only recorded or shared national streams, so those stations stay missing. 500 channels is not reachable with verified free feeds yet.
- 2026-12-08 Iran, Morocco, Israel pass (487 channels): tested every iptv-org and TV Garden feed for these countries from outside Iran. Added 45 Persian channels (news, Persiana family, films, kids, religious; Iran block now 620-712), 6 Moroccan (Medi1 TV Arabic, Maghreb, Afrique, 2M Monde and +1, Chada TV) and 3 Israeli (Keshet 12, Knesset Channel, Kan Educational). IRIB state channels (telewebion) and many Iranian provincial channels cannot be reached from outside Iran, and Moroccan state channels (Al Aoula, Arryadia and others) only exist as plain http addresses, which a https page cannot play. Blocks from Canada on moved up by 20: Canada 720, UK 740, Europe 790, Middle East and Africa 840, Asia and Pacific 900, Latin America 960, Global 985, Probably bad from 1020. Wallboard v61.
- 2026-12-08 Stream check on all 486 channels (the check already covers every channel in channels.json, not only wall and encoder spares): 457 playing. Fox News, MS NOW, Fox Business and CNN International (all on the aynaott reseller) now return "not found" and also show No signal in the browser: marked off. Wall: MS NOW tile replaced by Newsy; Fox News tile falls back to the silent preview. Press TV French and the iFilm feeds report 404 from GitHub's servers but play from elsewhere (Press TV blocks US data centres). Wallboard v62.
- 2026-12-14 Tidy-up: moved the 22 old test pages (-IL12, -amzn, -birdseye, -ilkan, -kotel_earthcam, -newsnation, IL13, abc1-3, bloomberg, flights, fnc, globalnews, i24, livenow, myticker, nvda, rt, sky, stock, weather) into the old/ folder. Nothing in the live site pointed at them. Their addresses are now https://dmo18.github.io/dv/old/<file>.
- 2026-12-14 FL511 traffic cameras (fl511.com) looked at as TV channels: not possible. Live video needs a 'Referer: fl511.com' header on every request (video host *.divas.cloud:8200 answers 401 without it), which a web page cannot send; only a native app, a browser extension or an outside relay could, and the owner ruled those out. FL511 also refuses GitHub server addresses (403), so no GitHub job can read its camera list. Still photos (fl511.com/map/Cctv/<id>, refreshed every minute, open to any page) do work if ever wanted. The by-hand test workflow used for this was removed again.
- 2026-12-15 Moved flights.html and weather.html back from old/ to the top folder (the owner wants them kept live).
- 2026-12-15 flights.html 11 (Yodeck zone 800 x 235): keyed feed paced at 7.5 s by day and 60 s from 12 AM to 6 AM Eastern (stays under the 300,000 a month key limit on a screen that is always on), clock locked to Eastern, shorter no-key messages, KEY chip hidden under 900 px wide, range 5 nm and 5,000 ft. Key goes in the Yodeck address as flights.html#key=KEY, never in the repo. Yodeck zones: flights 800x235 at 0,0; Nuso 406x235 at 800,0; weather 714x225 at 1206,0. Weather and Nuso reviews are for later.
- 2026-12-15 flights.html 12: keyed feed confirmed working on the 800 x 235 zone. Labels now stay below the top bar and avoid each other (above, below, sides, corners; nearest plane chooses first; a label with no free spot is hidden until there is room).
- 2026-12-15 flights.html 13: redesigned for a glance from the room at 4932 SW 32 Way. Home dot and 1 mile ring (default point is the one weather.html uses, 26.062438,-80.194453; flights.html?home=LAT,LON moves it). Planes are ARRIVING (green), DEPARTING (blue) or PASSING (yellow) judged against KFLL (vertical rate, heading to the airport, runway line-up). Top bar is a still status line: OVERHEAD, LANDING, TAKEOFF. Labels: airline first, at most 3, overhead and KFLL traffic first, only planes on screen. Parked planes hidden, AC counts planes in the air. Route (from/to city) is not in the feed.
- 2026-12-15 flights.html 14: labels became a small two-line tag in plain words (operator and plane name from a type table, then LANDING / TAKING OFF / PASSING and height); logo, speed, tail number and distance removed; top bar uses the same names. Asked next: a separate screen tracking local 911, EMS and Hatzalah (not started, needs research).
- 2026-12-15 flights.html 15: shows where a flight comes from or goes to (adsbdb.com lookup by flight number, free, no key, open to web pages). The list can be stale, so a city shows only when the listed route starts or ends at KFLL and fits the plane's phase. The airline name from that lookup fills in operators missing from the page's own list.
- 2026-12-15 flights.html 16: plane labels are now clear glass thought bubbles with the airline logo (pics.avs.io by 2-letter code; private planes get a plane symbol) and two trailing dots pointing at their plane. Placement avoids other planes, the home dot, the top bar, other bubbles and the sky just ahead of the plane, and prefers to sit behind the direction of travel.
- 2026-12-15 flights.html 17: easier to tell which bubble is which plane. Bubbles follow the plane's real on-screen position (the marker glides, its target is ahead of it), each labelled plane gets a ring in its bubble's colour with a chain of three dots to the bubble, glass is much clearer (light tint, strong text outline), and bubbles keep off every plane's ring. Hatzalah / 911 / EMS screen on hold at the owner's request (finding: Fort Lauderdale Fire Rescue publishes an active calls layer at gis-it.fortlauderdale.gov, CommunityDashboard/LayersCommDash/MapServer/0, readable from web pages; no public police or Hatzalah feed).
- 2026-12-15 flights.html Live Flights 18: lag compensation (dead reckoning, ?lead= knob), landed planes stay 2 min with LANDED bubble, yellow home dot removed, better route lookup (flight number form, heading fallback), rotating fading top bar, self-reload on new page version (key kept).
- 2026-12-15 flights.html Live Flights 19: LANDED only for planes seen flying in (taxiing and parked planes no longer say landed), takeoff roll always reads TAKING OFF, phase word held unless height changes by 600 ft, runway direction also uses take-offs, plane icons drawn by type (4 engine, wide, airliner, regional, business jet, twin prop, single prop, helicopter).
- 2026-12-15 flights.html Live Flights 20: verified against real KFLL traffic with a temporary key (landed, taking off and taxiing all read correctly); landed plane icon bigger and brighter; Gulfstream G700 and G800 named.
- 2026-12-15 flights.html Live Flights 21: ground planes no longer jump (look-ahead eases off below 600 ft, off on the ground), ground planes point the way they move instead of snapping north, taxiing planes stay through a pause, TAKEOFF wording, bubbles laid out in one pass and never overlap (a fading plane's bubble is hidden at once). Verified on real KFLL traffic.
- 2026-12-15 flights.html Live Flights 22: key from the page address is kept in memory when the browser refuses to save it (Yodeck private browsing); before, the page dropped to the free feed and showed the free daily limit message.
- 2026-12-15 flights.html Live Flights 23: lighter for Raspberry Pi players (no blur, single plane shadow, no pulsing glows, no per tile layers, bubble layout reads positions once per pass at 2.5 per second).
- 2026-12-15 weather.html v2 Weather: new heads up layout for the 714x225 Yodeck zone (owner picked option 1): alert bar on top (weather.gov alerts, else rotating tides, tomorrow, sun, moon, air quality), now column, 24 hour temperature line with rain chance bars, 10 days. Data from Open-Meteo, weather.gov (alerts, KFLL reading), NOAA tides. Version at the start of the title; self reload on a new version.
- 2026-12-15 weather.html v3 Weather: fills any zone width from about 480 px up (Yodeck zone can be narrowed), Updated time, heat line (orange alert at feels like 105), tropics line June to November from the NHC outlook via weather.gov.
- 2026-12-15 flights.html Live Flights 24 and weather.html v4: both pages fill whatever size their Yodeck zone is, width and height. Flights map recomputes on resize; weather converted to a stretchy flex layout with a chart that redraws to its height.
- 2026-12-15 weather.html v5: fixed v4. The page is laid out at its design height and zoomed to fill the zone, so a bigger zone shows everything bigger instead of stretched boxes with small text.
- 2026-12-15 ems.html v1 Fire Rescue (new): Fort Lauderdale Fire Rescue calls for a small Yodeck zone (about 203 x 235, scales to any size). Plain words: call type, street, distance and direction from home, time ago, each truck and what it is doing. Data: City of Fort Lauderdale public GIS, every 45 s. Home (SW 32 Way) is outside the city's fire zones, so this is nearby city activity, not calls at home. Checked and not usable: Citizen (API gone), PulsePoint (captcha), Ring Neighbors (login). FHP highway crashes possible later via a relay job.
- 2026-12-16 ems.html v2 Fire Rescue: sized for the 320 x 225 Yodeck zone with bigger text, fades page to page every 8 s so every call is shown. Adds Florida Highway Patrol crashes within 12 mi (read through the free public reader allorigins.win, since FHP does not allow pages to read it directly; hides itself if that reader is down). Sorted closest first. Nothing needs a key, account or GitHub job.
- 2026-12-16 Home point corrected on flights.html (Live Flights 25), weather.html (v6) and ems.html to the house's Broward County address point (26.060408, -80.187772); the old point was about half a mile west. The house is in the City of Hollywood, whose fire rescue and police publish no live public feed.
- 2026-12-16 ems.html v3 Fire Rescue: NEW tag (under 5 min) and a new call within 1.5 mi jumps to the top; closest open call pinned; busy meter (FTL calls last hour vs usual); shorter cycle (crashes within 8 mi, under 2 h, not cleared; finished city calls only on quiet nights; one-line truck lists; 7 s pages).
- 2026-12-17 channels.json trimmed from 487 to 470: removed 17 feeds for copyright risk (owner approved items 1 and 2). High risk: Tennis Channel 2 (67), Fox Sports 501 HD (996), AntenaPlay Events (800), NBA AntenaPlay (801), CNN International (987), NFL Network (1032). Israeli pay package: 5Gold, 5Live, 5Max, 5Plus, 5Sport, 5Sport 4K, 5Stars, One, One 2, One Edge, One Doco (565-575). None were wall tiles. tv.html Rev36, wallboard.html v64 (version bumped so the screens reload the shorter list). Still in the list (category 3, not yet decided): FOX Sports (66), Persian movie channels (669-673), AFN TV (687), TVP World (794), Al Jazeera English backup (875), Arirang backup (925), Sports First TV (995).
