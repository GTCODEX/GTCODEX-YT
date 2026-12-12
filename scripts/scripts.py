# ChannelOps Shorts scripts SH-001..SH-007. This is the single source of truth for the Docs and the video renderer.
# Each beat has: vo (voiceover line), ost (on-screen text, kept short), kind (visual template), and optional data.

SCRIPTS = [
  {
    "id": "SH-001", "title": "The Comment Section Is the Real Show Now", "idea": "ID-015",
    "angle": "Replies beat the upload", "color": ["#ff4d4d", "#2a0b12"],
    "beats": [
      {"kind": "hook", "ost": "STOP SCROLLING TO THE COMMENTS", "vo": "Be honest. How many times have you skipped the video and gone straight to the comments?"},
      {"kind": "bubbles", "ost": "THE REPLIES ARE THE CONTENT", "vo": "Because that's where the real show is now. The jokes, the corrections, the drama, the one person who somehow knows the creator's cousin.",
       "data": ["I came here for this comment", "Not the cousin showing up 💀", "Okay but who asked", "Replying so I can come back"]},
      {"kind": "text", "ost": "UPLOAD = THE PROMPT", "vo": "The upload has quietly become the prompt. The audience writes the actual episode underneath it."},
      {"kind": "bars", "ost": "COMMENTS = SIGNAL", "vo": "And platforms notice. Every reply is a signal that people are sticking around, so a busy comment section pushes the video further.",
       "data": [["Views", 0.45], ["Likes", 0.6], ["Replies", 0.95]]},
      {"kind": "text", "ost": "SMART CREATORS LEAVE GAPS", "vo": "That's why smart creators leave gaps on purpose. A tiny mistake, an open question, a hot take they know you'll argue with."},
      {"kind": "cta", "ost": "SO… WHAT'S YOUR TAKE? 👇", "vo": "So, are you here for the video, or for the comments? Tell me below. You know you're going to."},
    ],
    "yt_title": "The Comment Section Is the Real Show Now",
    "description": "The upload is the prompt. The replies are the episode. Here's why comment sections became the main event, and why creators leave gaps on purpose.",
    "tags": ["#shorts", "#internetculture", "#commentsection", "#creatoreconomy"],
    "pinned": "Be honest: video first or comments first? 👇",
  },
  {
    "id": "SH-002", "title": "Everyone Misread the Quiet Luxury Trend", "idea": "ID-001",
    "angle": "Quiet luxury is a secret handshake, not humility", "color": ["#c9a46a", "#14110c"],
    "beats": [
      {"kind": "hook", "ost": "QUIET LUXURY ISN'T HUMBLE", "vo": "Everyone thinks quiet luxury is about being humble. It's actually the opposite."},
      {"kind": "text", "ost": "NO LOGO ≠ NO FLEX", "vo": "No logos, plain colors, a beige sweater that looks like it came from anywhere. Except it didn't. And that's the point."},
      {"kind": "text", "ost": "IT'S A SECRET HANDSHAKE", "vo": "Quiet luxury is a secret handshake. The only people who can read the flex are people who already move in that world."},
      {"kind": "bars", "ost": "WHO CAN TELL?", "vo": "A loud logo talks to everyone. A perfect cashmere knit only talks to the five people in the room who know what it costs.",
       "data": [["Logo tee", 0.95], ["Plain knit", 0.12]]},
      {"kind": "text", "ost": "LESS VISIBLE. MORE EXCLUSIVE.", "vo": "So it's not less showing off. It's showing off to a smaller, richer audience, and quietly leaving everyone else out."},
      {"kind": "cta", "ost": "HUMBLE OR GATEKEEPING? 👇", "vo": "So is quiet luxury humble, or just gatekeeping with better tailoring? Comment your verdict."},
    ],
    "yt_title": "Everyone Misread the Quiet Luxury Trend",
    "description": "Quiet luxury isn't humility. It's a secret handshake. Here's what the no-logo flex is really saying.",
    "tags": ["#shorts", "#quietluxury", "#fashion", "#oldmoney"],
    "pinned": "Humble or gatekeeping? Pick one 👇",
  },
  {
    "id": "SH-003", "title": "The Algorithm Doesn't Hate You - Here's the Math", "idea": "ID-005",
    "angle": "It optimizes watch time, not spite", "color": ["#5b8cff", "#0a1024"],
    "beats": [
      {"kind": "hook", "ost": "THE ALGORITHM DOESN'T HATE YOU", "vo": "Your video flopped, and you're sure the algorithm hates you. It doesn't. It can't. Here's the math."},
      {"kind": "text", "ost": "IT'S A PREDICTION MACHINE", "vo": "The algorithm is basically a prediction machine. For every viewer, it guesses one thing: will this person watch, and keep watching?"},
      {"kind": "bars", "ost": "TEST → MEASURE → PUSH", "vo": "It shows your video to a small test group, measures how long they stay, and compares that to everything else they could be watching.",
       "data": [["Test group", 0.25], ["Retention", 0.7], ["Reach", 0.95]]},
      {"kind": "number", "ost": "STAY = SPREAD", "vo": "If people stay, it shows you to more people. If they swipe away in the first two seconds, it stops. No feelings involved.", "data": "2s"},
      {"kind": "text", "ost": "FIX THE FIRST 2 SECONDS", "vo": "So the fix isn't posting at the magic hour. It's making the first two seconds impossible to swipe past."},
      {"kind": "cta", "ost": "SAVE THIS FOR YOUR NEXT UPLOAD", "vo": "Save this for your next upload, and follow for more creator math that actually helps."},
    ],
    "yt_title": "The Algorithm Doesn't Hate You (Here's the Math)",
    "description": "The algorithm isn't out to get you. It's predicting watch time. Here's how the test-measure-push loop works and what to fix first.",
    "tags": ["#shorts", "#youtubetips", "#algorithm", "#contentcreator"],
    "pinned": "What's the first 2 seconds of your last video? Drop it and I'll rate the hook.",
  },
  {
    "id": "SH-004", "title": "The 3-Second Rule That Doubled My Watch Time", "idea": "ID-008",
    "angle": "Change something every 3 seconds", "color": ["#3ecf8e", "#06170f"],
    "beats": [
      {"kind": "hook", "ost": "THE 3-SECOND RULE", "vo": "One rule doubled my watch time, and it takes three seconds to learn."},
      {"kind": "number", "ost": "CHANGE SOMETHING EVERY 3s", "vo": "Every three seconds, something on screen has to change.", "data": "3s"},
      {"kind": "text", "ost": "ZOOM · CUT · TEXT · ANGLE", "vo": "A zoom. A cut. A new caption. A different angle. Even a sound effect. It doesn't have to be big. It just has to be new."},
      {"kind": "bars", "ost": "BRAINS CRAVE NEW", "vo": "Your brain is wired to notice change. When nothing moves, attention drifts, and your thumb takes over.",
       "data": [["Static shot", 0.3], ["Change / 3s", 0.9]]},
      {"kind": "text", "ost": "THIS VIDEO DOES IT TOO 👀", "vo": "Notice anything? This video has been doing it the whole time. You just didn't clock it. That's how it works."},
      {"kind": "cta", "ost": "TRY IT ON YOUR NEXT EDIT", "vo": "Try it on your next edit, then come back and tell me what happened to your retention."},
    ],
    "yt_title": "The 3-Second Rule That Doubled My Watch Time",
    "description": "Change something on screen every 3 seconds. That's the whole rule, and this video uses it the entire time.",
    "tags": ["#shorts", "#editingtips", "#retention", "#youtubeshorts"],
    "pinned": "Did you notice the changes before I pointed them out? 👀",
  },
  {
    "id": "SH-005", "title": "The 1 Metric That Actually Grows Channels", "idea": "ID-022",
    "angle": "Average view duration over subscribers", "color": ["#f5b84b", "#1c1406"],
    "beats": [
      {"kind": "hook", "ost": "STOP CHASING SUBSCRIBERS", "vo": "If you're obsessed with your subscriber count, you're watching the wrong number."},
      {"kind": "number", "ost": "AVD", "vo": "The metric that actually grows channels is average view duration. How long people really watch.", "data": "AVD"},
      {"kind": "text", "ost": "SUBS DON'T SEE YOUR UPLOADS", "vo": "Subscribers don't guarantee anything. Most of them won't even see your next upload unless the video earns it."},
      {"kind": "bars", "ost": "AVD DRIVES REACH", "vo": "But strong view duration tells the platform people are hooked, and that's what pushes you to brand new viewers.",
       "data": [["Subscribers", 0.4], ["AVD", 0.92]]},
      {"kind": "text", "ost": "SHORTS: AIM FOR 50%+", "vo": "For Shorts, aim for people watching more than half. For long videos, aim for forty percent or more. Hit that, and subscribers follow."},
      {"kind": "cta", "ost": "CHECK YOUR AVD TODAY", "vo": "Go check your average view duration right now, and follow for more numbers that matter."},
    ],
    "yt_title": "The 1 Metric That Actually Grows Channels",
    "description": "It's not subscribers. It's average view duration. Here's why AVD drives reach and the targets to aim for.",
    "tags": ["#shorts", "#youtubegrowth", "#analytics", "#creatortips"],
    "pinned": "What's your AVD on your last Short? No judgment 👇",
  },
  {
    "id": "SH-006", "title": "Why We Love Watching People Fail on Camera", "idea": "ID-023",
    "angle": "The science of schadenfreude", "color": ["#b36bff", "#140a22"],
    "beats": [
      {"kind": "hook", "ost": "WHY DO FAIL VIDEOS HIT?", "vo": "Why can't we stop watching people fail on camera?"},
      {"kind": "text", "ost": "SCHADENFREUDE", "vo": "There's a word for it. Schadenfreude. The little spark of joy at someone else's misfortune."},
      {"kind": "text", "ost": "RELIEF: NOT ME", "vo": "Part of it is relief. Your brain sees the fall and quietly goes, phew, that wasn't me."},
      {"kind": "bars", "ost": "SURPRISE + SAFETY = LAUGH", "vo": "Part of it is surprise. We laugh when something breaks the pattern, as long as nobody is seriously hurt.",
       "data": [["Surprise", 0.85], ["Safety", 0.8], ["Laugh", 0.95]]},
      {"kind": "text", "ost": "IT MAKES US FEEL BETTER", "vo": "And part of it is comparison. Watching someone else mess up makes our own mistakes feel a little smaller."},
      {"kind": "cta", "ost": "WORST FAIL YOU'VE SEEN? 👇", "vo": "What's the best fail video you've ever seen? Drop it below. For science."},
    ],
    "yt_title": "Why We Love Watching People Fail on Camera",
    "description": "Schadenfreude, relief, and pattern breaks. The psychology behind why fail videos are impossible to stop watching.",
    "tags": ["#shorts", "#psychology", "#failvideos", "#schadenfreude"],
    "pinned": "Best fail video of all time? Go 👇",
  },
  {
    "id": "SH-007", "title": "The Real Reason Viral Challenges Die in 3 Days", "idea": "ID-002",
    "angle": "Copycats kill the novelty curve, not time", "color": ["#ff8a3d", "#1e0d04"],
    "beats": [
      {"kind": "hook", "ost": "WHY CHALLENGES DIE IN 3 DAYS", "vo": "Every viral challenge dies in about three days. And it's not because people get bored."},
      {"kind": "bars", "ost": "DAY 1 · DAY 2 · DAY 3", "vo": "Day one, a few people try it and it feels new. Day two, everyone tries it. Day three, brands try it. And it's over.",
       "data": [["Day 1", 0.35], ["Day 2", 0.95], ["Day 3", 0.2]]},
      {"kind": "text", "ost": "COPYCATS KILL NOVELTY", "vo": "Challenges don't die from time. They die from copycats. Every repeat makes the next one a little less surprising."},
      {"kind": "text", "ost": "WHEN BRANDS JOIN, IT'S OVER", "vo": "And once a brand account does it, the coolness drains out instantly. Nobody wants to do the thing a cereal company just did."},
      {"kind": "text", "ost": "BE EARLY OR TWIST IT", "vo": "So if you want to ride a trend, be early, or add a twist nobody else has. Copying it on day three is invisible."},
      {"kind": "cta", "ost": "WHICH ONE DIED FASTEST? 👇", "vo": "Which challenge do you think died the fastest? Tell me in the comments."},
    ],
    "yt_title": "The Real Reason Viral Challenges Die in 3 Days",
    "description": "It's not boredom. It's copycats. Here's the 3-day life cycle of a viral challenge and how to actually ride one.",
    "tags": ["#shorts", "#viral", "#trends", "#internetculture"],
    "pinned": "Name the challenge that died the fastest 👇",
  },
]

# ---- Day 2 (Wed 2026-12-02) - added 2026-11-30 ----
SCRIPTS += [
  {
    "id": "SH-008", "title": "I'm Posting 5 Shorts a Day for a Week - Here's Why", "idea": "ID-033",
    "angle": "Public challenge kick-off = built-in series", "color": ["#ffd23f", "#1a1405"],
    "beats": [
      {"kind": "hook", "ost": "5 SHORTS A DAY. ALL WEEK.", "vo": "This week, I'm posting five Shorts a day, plus one long video, every single day. Here's the experiment."},
      {"kind": "text", "ost": "THE RULE: 5 + 1 DAILY", "vo": "Here's the rule. Five Shorts and one long video, every day, Tuesday to Sunday. That's thirty Shorts and six long videos in six days."},
      {"kind": "bars", "ost": "WHAT I'M MEASURING", "vo": "I'm tracking three numbers. Views, average view duration, and subscribers. Because more videos only matters if people actually watch them.",
       "data": [["Views", 0.7], ["Avg view duration", 0.55], ["Subscribers", 0.9]]},
      {"kind": "text", "ost": "DOES VOLUME HURT QUALITY?", "vo": "The big question. Does posting this much make every video weaker, or does each one give the algorithm another shot at finding you?"},
      {"kind": "number", "ost": "MY PREDICTION", "vo": "My prediction? Double the views, and a small dip in watch time. But I've been wrong before.", "data": "2x"},
      {"kind": "cta", "ost": "FOLLOW FOR SUNDAY'S RESULTS 👀", "vo": "Follow along, and on Sunday I'll show you every number, good or bad. What's your prediction? Comment below."},
    ],
    "yt_title": "I'm Posting 5 Shorts a Day for a Week (Here's Why)",
    "description": "Five Shorts and one long video, every day, for six days. Here's the experiment, what I'm measuring, and my prediction. Results on Sunday.",
    "tags": ["#shorts", "#youtubeshorts", "#creatorjourney", "#youtubegrowth"],
    "pinned": "Predict it: will 5 Shorts a day help or hurt the channel? Numbers drop Sunday 👇",
  },
  {
    "id": "SH-009", "title": "Why 'Ends Tonight' Sales Work on You Every Time", "idea": "ID-028",
    "angle": "Countdown timers hijack loss aversion", "color": ["#ff3b5c", "#1c0509"],
    "beats": [
      {"kind": "hook", "ost": "ONLY 3 HOURS LEFT!", "vo": "You didn't need it. You bought it anyway, because a timer said three hours left."},
      {"kind": "number", "ost": "LOSS AVERSION", "vo": "That's loss aversion. Psychologists have found that losing something feels roughly twice as bad as gaining the same thing feels good.", "data": "2x"},
      {"kind": "text", "ost": "THE TIMER SELLS FEAR", "vo": "So a countdown doesn't sell you the product. It sells you the fear of missing the deal. Your brain treats a lost discount like losing money."},
      {"kind": "bars", "ost": "URGE TO BUY", "vo": "Add only two left in stock on top, and now it's scarcity plus a deadline. And sometimes that stock number isn't even real.",
       "data": [["No pressure", 0.3], ["Timer", 0.65], ["Timer + only 2 left", 0.95]]},
      {"kind": "text", "ost": "TIRED BRAINS SAY YES", "vo": "And in the holiday season you're making hundreds of tiny decisions a day. A tired brain grabs the shortcut, and the shortcut is buy now."},
      {"kind": "cta", "ost": "WHAT DID YOU PANIC-BUY? 👇", "vo": "Next time you see a countdown, ask yourself, would I want this if there was no timer? Now be honest. What did you panic-buy this year?"},
    ],
    "yt_title": "Why 'Ends Tonight' Sales Work on You Every Time",
    "description": "Countdown timers don't sell products, they sell the fear of missing out. The psychology of loss aversion and fake scarcity behind every 'ends tonight' sale.",
    "tags": ["#shorts", "#psychology", "#blackfriday", "#shopping"],
    "pinned": "Confession time: what did you panic-buy because of a countdown timer? 👇",
  },
  {
    "id": "SH-010", "title": "Why the Internet Keeps Inventing New 'Cores'", "idea": "ID-037",
    "angle": "Aesthetics as identity shortcuts", "color": ["#9b7bff", "#100a24"],
    "beats": [
      {"kind": "hook", "ost": "WHY SO MANY 'CORES'?", "vo": "Cottagecore. Goblincore. Coastal grandmother. Why does the internet keep inventing new cores?"},
      {"kind": "bubbles", "ost": "A NAME MAKES A VIBE SEARCHABLE", "vo": "Because a label turns a vague vibe into something you can search, tag, and join. Once it has a name, it becomes a community.",
       "data": ["cottagecore 🌾", "goblincore 🍄", "coastal grandmother 🐚", "clean girl ✨"]},
      {"kind": "text", "ost": "IDENTITY IN ONE WORD", "vo": "It's an identity shortcut. Instead of explaining your whole taste, you say one word, and everyone gets the picture."},
      {"kind": "text", "ost": "THEN THE BRANDS ARRIVE", "vo": "Then the brands show up. Within weeks there are shopping guides, starter kits and haul videos, all selling you the aesthetic."},
      {"kind": "bars", "ost": "EACH CORE BURNS OUT FASTER", "vo": "And because everyone is chasing the next label, each core seems to burn out faster than the last. Then a new one is born.",
       "data": [["Early cores", 0.9], ["Next wave", 0.6], ["This month's core", 0.3]]},
      {"kind": "cta", "ost": "WHICH CORE ARE YOU? 👇", "vo": "So which core are you? Drop it in the comments. And if you love dead internet trends, my full video on the weirdest forgotten ones is on the channel now."},
    ],
    "yt_title": "Why the Internet Keeps Inventing New 'Cores'",
    "description": "Cottagecore, goblincore, coastal grandmother... A name turns a vibe into an identity, brands cash in, and each core burns out faster. Here's why they keep multiplying.",
    "tags": ["#shorts", "#aesthetic", "#cottagecore", "#internetculture"],
    "pinned": "Which core are you? Wrong answers only 👇",
  },
  # ===================== Day 3 (Thu Dec 3) - "PIP EXPLAINS" series, hosted by the mascot Pip =====================
  # Extra keys: series/ep (on-screen series tag), related (Related Video long-form), publish/slot.
  # Per beat: pose (Pip pose, or list of poses split across the beat). Rules: hook spoken + on screen in <2s,
  # Pip on frame 1, ~25-40s, last line runs straight back into the hook so the Short loops.
  {
    "id": "SH-015", "title": "You're Using 'Main Character Energy' Wrong", "idea": "ID-006",
    "angle": "Healthy vs cringe main character", "color": ["#b57bff", "#150a2a"],
    "series": "PIP EXPLAINS", "ep": 1, "related": "LF-002", "publish": "2026-12-03", "slot": "07:00",
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "YOU'RE USING THIS WRONG", "vo": "You're using main character energy wrong."},
      {"kind": "text", "pose": ["present", "talk"], "ost": "IT STARTED AS A JOKE", "vo": "It blew up on TikTok around twenty twenty as a joke. Romanticise your boring life like you're the star of a film. Coffee run? Slow motion. Rainy window? Soundtrack."},
      {"kind": "vs", "pose": "point_right", "ost": "HEALTHY VS CRINGE", "vo": "The healthy version means taking your own life seriously. The cringe version means treating everyone else like extras in your movie.",
       "data": [["Healthy", "You star in your own life"], ["Cringe", "Everyone else is an extra"]]},
      {"kind": "text", "pose": ["think", "talk"], "ost": "WHY IT TOOK OFF", "vo": "It took off because lockdown made life feel tiny, and a phone plus a soundtrack made it feel cinematic again."},
      {"kind": "cta", "pose": ["point_down", "shrug"], "ost": "MAIN CHARACTER OR SIDE QUEST? 👇", "vo": "So, main character or side quest? Tell me below. And if you've ever done a slow-motion walk with your headphones on, I hate to break it to you, but"},
    ],
    "yt_title": "You're Using 'Main Character Energy' Wrong",
    "description": "Pip Explains, episode 1. Main character energy started as a joke about romanticising your life. Here's the healthy version, the cringe version, and why it took off.",
    "tags": ["#shorts", "#PipExplains", "#maincharacter", "#internetculture", "#tiktoktrends"],
    "pinned": "Main character or side quest? Be honest 👇",
  },
  {
    "id": "SH-012", "title": "Why You Know Every Word to a Song You Never Chose", "idea": "ID-012",
    "angle": "Repetition loop + 15-second hook + mere exposure", "color": ["#ffc93c", "#1f1503"],
    "series": "PIP EXPLAINS", "ep": 2, "related": "LF-002", "publish": "2026-12-03", "slot": "10:00",
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "YOU NEVER CHOSE THIS SONG", "vo": "You never chose this song. You still know every word."},
      {"kind": "bubbles", "pose": "point_right", "ost": "IT FOLLOWS YOU EVERYWHERE", "vo": "That's the repetition loop. The radio, your playlists, the shop speakers, and the same fifteen seconds under a million videos.",
       "data": ["Radio", "Playlists", "Shop speakers", "Every video's audio"]},
      {"kind": "number", "pose": ["count", "talk"], "ost": "THE 15-SECOND HOOK", "vo": "And songs are built for that clip now. The catchiest part often lands early, so it works as a sound before it works as a song.", "data": "15s"},
      {"kind": "bars", "pose": ["present", "think"], "ost": "HEARD IT MORE = LIKE IT MORE", "vo": "Then your brain finishes the job. It's called the mere exposure effect. The more you hear something, the more you tend to like it, even while you're complaining.",
       "data": [["1st listen", 0.3], ["10th listen", 0.62], ["50th listen", 0.92]]},
      {"kind": "cta", "pose": ["point_down", "excited"], "ost": "SONG YOU CAN'T ESCAPE? 👇", "vo": "What song can you not escape right now? Comment it. Because here's the scary part."},
    ],
    "yt_title": "Why You Know Every Word to a Song You Never Chose",
    "description": "Pip Explains, episode 2. The repetition loop, the 15-second hook, and the mere exposure effect: how one song ends up absolutely everywhere.",
    "tags": ["#shorts", "#PipExplains", "#music", "#psychology", "#earworm"],
    "pinned": "Which song is haunting you this month? 👇",
  },
  {
    "id": "SH-013", "title": "Mariah Carey's December Comeback Is a Business Model", "idea": "ID-027",
    "angle": "One song, a yearly payday", "color": ["#ff4058", "#22060b"],
    "series": "PIP EXPLAINS", "ep": 3, "related": "LF-001", "publish": "2026-12-03", "slot": "13:00",
    "beats": [
      {"kind": "hook", "pose": ["point_up", "surprised"], "ost": "1994 SONG. YEARLY PAYDAY.", "vo": "This song from 1994 comes back every year, on schedule. That's not luck."},
      {"kind": "text", "pose": ["present", "talk"], "ost": "THE 'IT'S TIME' LAUNCH", "vo": "Every November, Mariah posts her 'it's time' video, and the internet treats it like a product launch."},
      {"kind": "number", "pose": ["excited", "talk"], "ost": "NUMBER ONE, 25 YEARS LATER", "vo": "And it works. All I Want for Christmas Is You first hit number one on the Billboard Hot 100 in twenty nineteen, twenty five years after release.", "data": "#1"},
      {"kind": "vs", "pose": "point_right", "ost": "EVERGREEN BEATS NEW", "vo": "Most artists gamble on new hits. She owns a spot on the calendar, worth an estimated millions a year.",
       "data": [["Chasing hits", "New song, new gamble"], ["Evergreen", "Same song, every December"]]},
      {"kind": "text", "pose": "shrug", "ost": "YOU CAN'T COPY 30 YEARS", "vo": "Others have tried. But you can't manufacture thirty years of nostalgia."},
      {"kind": "cta", "pose": ["point_down", "wave"], "ost": "EARLIEST CHRISTMAS MUSIC? 👇", "vo": "So what's the earliest acceptable date for Christmas music? Comment it. And remember."},
    ],
    "yt_title": "Mariah Carey's December Comeback Is a Business Model",
    "description": "Pip Explains, episode 3. All I Want for Christmas Is You is a 1994 song that comes back every year, on schedule. Here's why the 'it's time' defrost is really a business model.",
    "tags": ["#shorts", "#PipExplains", "#mariahcarey", "#christmasmusic", "#musicbusiness"],
    "pinned": "Earliest acceptable date for Christmas music? Defend your answer 👇",
  },
  {
    "id": "SH-014", "title": "Why AI Faces Feel Wrong (Even When They Look Perfect)", "idea": "ID-018",
    "angle": "Uncanny valley + tiny tells", "color": ["#3ad6ff", "#04161f"],
    "series": "PIP EXPLAINS", "ep": 4, "related": "LF-002", "publish": "2026-12-03", "slot": "16:00",
    "beats": [
      {"kind": "hook", "pose": ["surprised", "think"], "ost": "WHY AI FACES FEEL WRONG", "vo": "AI faces can look perfect. So why do they feel wrong?"},
      {"kind": "text", "pose": ["think", "talk"], "ost": "THE UNCANNY VALLEY", "vo": "It's called the uncanny valley. The closer something gets to human, without quite making it, the creepier it feels."},
      {"kind": "bars", "pose": ["present", "point_right"], "ost": "ALMOST HUMAN = CREEPY", "vo": "A cartoon like me? Fine. A real person? Fine. Almost human? That dip is the valley.",
       "data": [["Cartoon", 0.78], ["Almost human", 0.14], ["Real human", 0.95]]},
      {"kind": "bubbles", "pose": "point_right", "ost": "THE TINY TELLS", "vo": "Your brain spots tiny tells. Eyes that don't quite focus, strange teeth, skin that's too smooth, symmetry that's too perfect.",
       "data": ["Eyes that don't focus", "Strange teeth", "Skin too smooth", "Too-perfect symmetry"]},
      {"kind": "text", "pose": ["point_up", "talk"], "ost": "YOUR BRAIN'S FACE ALARM", "vo": "We're wired to read faces fast, so when something's slightly off, the alarm goes off before you can even explain why."},
      {"kind": "cta", "pose": ["point_down", "shrug"], "ost": "CAN YOU SPOT AI FACES? 👇", "vo": "Can you spot an AI face every time? Tell me below. Then next time you see a flawless face online, ask yourself."},
    ],
    "yt_title": "Why AI Faces Feel Wrong (Even When They Look Perfect)",
    "description": "Pip Explains, episode 4. The uncanny valley, the tiny tells your brain spots, and why almost-human faces set off an alarm before you can explain why.",
    "tags": ["#shorts", "#PipExplains", "#ai", "#uncannyvalley", "#psychology"],
    "pinned": "Can you spot an AI face every time? Be honest 👇",
  },
  {
    "id": "SH-011", "title": "Why Spotify Wrapped Makes Everyone Post", "idea": "ID-026",
    "angle": "Wrapped is a free ad you volunteer for", "color": ["#1ed760", "#04140a"],
    "series": "PIP EXPLAINS", "ep": 5, "related": "LF-003", "publish": "2026-12-03", "slot": "20:00",
    "beats": [
      {"kind": "hook", "pose": ["point_up", "excited"], "ost": "THE AD YOU POST FOR FREE", "vo": "Millions of people post a free ad for Spotify every December. And love it."},
      {"kind": "text", "pose": ["present", "talk"], "ost": "YOUR STATS = YOUR PERSONALITY", "vo": "Wrapped doesn't feel like data. It feels like a personality test, and your top artist says something about you."},
      {"kind": "number", "pose": ["excited", "count"], "ost": "200M+ IN ONE DAY", "vo": "It drops once a year, so everyone opens it on the same day. Last year, it reportedly hit over two hundred million users in twenty four hours.", "data": "200M+"},
      {"kind": "bubbles", "pose": "point_right", "ost": "BUILT TO BE SHARED", "vo": "And it's built to be shared. Vertical cards sized for Stories, loud colours, and a logo on every single one.",
       "data": ["Sized for Stories", "Loud colours", "Logo on every card", "One tap to share"]},
      {"kind": "cta", "pose": ["point_down", "wave"], "ost": "YOUR #1 ARTIST? 👇", "vo": "Who was your number one artist? Comment it. The full story is linked below. Because"},
    ],
    "yt_title": "Why Spotify Wrapped Makes Everyone Post",
    "description": "Pip Explains, episode 5. Spotify Wrapped feels like a personality test, drops once a year, and is designed to be screenshotted. That's why millions of people post an ad for free. Full story in the long-form video linked below.",
    "tags": ["#shorts", "#PipExplains", "#spotifywrapped", "#wrapped", "#music"],
    "pinned": "Drop your #1 artist this year. No judgement (some judgement) 👇",
  },
  # ==================== DAY 4 (Fri 2026-12-04 - Celebrity Day, re-chained so companion SH-016 closes at 20:00) ====================
  {
    "id": "SH-020", "title": "Year-End Recap Culture Is Out of Control", "idea": "ID-029",
    "angle": "Every app now 'wraps' your year - data mining with confetti", "color": ["#ff6b35", "#1c0b05"],
    "series": "PIP EXPLAINS", "ep": 6, "related": "LF-003", "publish": "2026-12-04", "slot": "07:00",
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "EVERY APP WRAPS YOU NOW", "vo": "Your music app, your bank, even your takeaway app wants to recap your year now."},
      {"kind": "bubbles", "pose": "point_right", "ost": "THE COPYCAT FLOOD", "vo": "Spotify started a gold rush. Now fitness trackers, language apps, supermarkets and delivery apps all hand you brightly coloured stats cards.",
       "data": ["Fitness apps", "Supermarkets", "Food delivery", "Even your bank"]},
      {"kind": "vs", "pose": "point_right", "ost": "IDENTITY VS RECEIPTS", "vo": "Music works because your top artist feels like your personality. Nobody wants to flex forty seven midnight burger orders.",
       "data": [["Music recap", "Feels like identity"], ["Takeaway recap", "Feels like an intervention"]], "good": 0},
      {"kind": "text", "pose": ["think", "talk"], "ost": "SURVEILLANCE IN CONFETTI", "vo": "And here's the real trick. Every cute recap is just a company dressing up a year of tracking data in confetti so you post their logo for free."},
      {"kind": "cta", "pose": ["point_down", "shrug"], "ost": "WEIRDEST RECAP YOU GOT? 👇", "vo": "What's the most unhinged year-end recap an app sent you? Drop it below. Because honestly,"},
    ],
    "yt_title": "Year-End Recap Culture Is Out of Control",
    "description": "Pip Explains, episode 6. First it was music. Now banks, supermarkets and food delivery apps all want to 'wrap' your year. Here's why surveillance dressed in confetti went too far.",
    "tags": ["#shorts", "#PipExplains", "#spotifywrapped", "#internetculture", "#marketing"],
    "pinned": "What's the weirdest or most embarrassing app recap you got this year? 👇",
  },
  {
    "id": "SH-017", "title": "Celebs Caught Using Other People's Voices", "idea": "ID-019",
    "angle": "AI voice-clone ads and fakes - why your ears get fooled", "color": ["#a855f7", "#140624"],
    "series": "PIP EXPLAINS", "ep": 7, "related": "LF-003", "publish": "2026-12-04", "slot": "10:00",
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "THAT WASN'T THEIR VOICE", "vo": "That celebrity voice in the ad you just scrolled past? There's a good chance they never recorded it."},
      {"kind": "number", "pose": ["excited", "count"], "ost": "SECONDS OF AUDIO NEEDED", "vo": "Modern voice cloning only needs a few seconds of clean interview audio to copy someone's tone, accent, and rhythm.", "data": "3 SEC"},
      {"kind": "bubbles", "pose": "point_right", "ost": "HOW TO SPOT A CLONE", "vo": "Scam ads use it to borrow instant trust. Listen closely and you'll catch the tells: flat breaths, weirdly even pacing, and zero emotion on punchlines.",
       "data": ["No natural breaths", "Robotic pacing", "Flat punchlines", "Shady product link"]},
      {"kind": "text", "pose": ["think", "talk"], "ost": "FAMOUS VOICES ARE PUBLIC", "vo": "Celebrities get targeted most because thousands of hours of their real voice are already sitting online for free."},
      {"kind": "cta", "pose": ["point_down", "wave"], "ost": "FAKE AD FOOL YOU YET? 👇", "vo": "Have you spotted a fake celebrity ad in your feed yet? Tell me who it was below. Because next time you scroll,"},
    ],
    "yt_title": "That Celebrity Voice in Your Feed Wasn't Real",
    "description": "Pip Explains, episode 7. AI voice clones can copy a famous voice from seconds of interview audio. Here's why fake celebrity ads exploded and the 4 tells that give them away.",
    "tags": ["#shorts", "#PipExplains", "#celebrity", "#aivoice", "#internetculture"],
    "pinned": "Have you seen a fake celebrity voice ad in your feed yet? Who was it? 👇",
  },
  {
    "id": "SH-018", "title": "Celebs Who Quietly Deleted Their Worst Posts", "idea": "ID-007",
    "angle": "Deleting backfires - screenshot reflex and the Streisand effect", "color": ["#f43f5e", "#22060c"],
    "series": "PIP EXPLAINS", "ep": 8, "related": "LF-002", "publish": "2026-12-04", "slot": "13:00",
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "DELETING MAKES IT WORSE", "vo": "Celebrities delete embarrassing posts every week. And deleting is the exact thing that makes them go viral."},
      {"kind": "bars", "pose": ["present", "point_right"], "ost": "THE STREISAND MULTIPLIER", "vo": "Leave a bad take up and people scroll past. Quietly delete it at two A M and suddenly everyone wants to see what you're hiding. That's the Streisand effect.",
       "data": [["Left online", 0.22], ["Quietly deleted", 0.96]]},
      {"kind": "bubbles", "pose": "point_right", "ost": "THE 4-SECOND RECEIPT", "vo": "Fan accounts run notification bots, screen-recorders, and archive receipts before a publicist even unlocks their phone.",
       "data": ["Alert bots", "Instant screenshots", "Comment receipts", "Reposted forever"]},
      {"kind": "text", "pose": ["shrug", "talk"], "ost": "THE INTERNET HAS NO ERASER", "vo": "Once ten million people follow you, the delete button isn't an eraser. It's a highlighter."},
      {"kind": "cta", "pose": ["point_down", "excited"], "ost": "WORST DELETED POST? 👇", "vo": "What's the funniest post-and-delete moment you remember? Drop it in the comments. Because online,"},
    ],
    "yt_title": "Why Deleting a Bad Post Always Backfires on Celebrities",
    "description": "Pip Explains, episode 8. From notification bots to the Streisand effect, here's why quietly deleting an embarrassing post guarantees ten times more people see it.",
    "tags": ["#shorts", "#PipExplains", "#celebritydrama", "#popculture", "#internetculture"],
    "pinned": "What's the most iconic 'posted and immediately deleted' moment in internet history? 👇",
  },
  {
    "id": "SH-019", "title": "3 TV Tricks That Glue You to the Screen", "idea": "ID-038",
    "angle": "Cold open, 'previously on', cliffhanger - how TV hijacks your brain", "color": ["#06d6a0", "#041c15"],
    "series": "PIP EXPLAINS", "ep": 9, "related": "LF-001", "publish": "2026-12-04", "slot": "16:00",
    "beats": [
      {"kind": "hook", "pose": ["point_up", "surprised"], "ost": "TV HIJACKED YOUR BRAIN", "vo": "TV writers figured out how to hijack your attention fifty years before algorithms existed."},
      {"kind": "bubbles", "pose": "point_right", "ost": "THE 3 CLASSIC TRICKS", "vo": "They use three weapons. One: the cold open, dropping you straight into chaos before the title card. Two: previously on, one line of stakes. Three: the cliffhanger.",
       "data": ["1. Cold open chaos", "2. Instant stakes", "3. Open-loop cliffhanger"]},
      {"kind": "vs", "pose": "point_right", "ost": "THE ZEIGARNIK EFFECT", "vo": "Your brain forgets finished stories fast, but an unfinished question itches until you press next episode.",
       "data": [["Closed ending", "Brain relaxes & leaves"], ["Open cliffhanger", "Brain begs for answers"]], "good": 1},
      {"kind": "text", "pose": ["present", "talk"], "ost": "EVERY SHORT COPIES THIS", "vo": "And almost every viral video on your phone today is secretly running all three tricks in thirty seconds."},
      {"kind": "cta", "pose": ["point_down", "wave"], "ost": "SHOW YOU BINGED IN 1 DAY? 👇", "vo": "Which show trapped you into saying one more episode until three A M? Comment it below. Because"},
    ],
    "yt_title": "3 Sneaky TV Tricks That Glue You to the Screen",
    "description": "Pip Explains, episode 9. Cold opens, instant stakes, and the Zeigarnik cliffhanger effect: how TV writers engineered binge-watching decades before social media.",
    "tags": ["#shorts", "#PipExplains", "#psychology", "#tvshows", "#popculture"],
    "pinned": "What show made you say 'just one more episode' until 3 AM? 👇",
  },
  {
    "id": "SH-016", "title": "Why Every Celebrity Apology Video Looks the Same", "idea": "ID-035",
    "angle": "Grey hoodie, no makeup, plain wall - the PR crisis playbook", "color": ["#ffd166", "#1f1704"],
    "series": "PIP EXPLAINS", "ep": 10, "related": "LF-004", "publish": "2026-12-04", "slot": "20:00",
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "SAME HOODIE. SAME SIGH.", "vo": "Grey hoodie. Blank wall. Deep sigh before hitting record. Why does every celebrity apology look identical?"},
      {"kind": "bubbles", "pose": "point_right", "ost": "THE PR CRISIS COSTUME", "vo": "Because it's a PR costume. Ditch the studio lights, sit on the floor, and dress down so a millionaire suddenly looks relatable.",
       "data": ["Oversized grey hoodie", "Floor camera angle", "Zero studio lighting", "Big opening sigh"]},
      {"kind": "vs", "pose": "point_right", "ost": "OWNERSHIP VS PR DODGE", "vo": "Then comes the script. Real apologies name what they did. Bad ones hide behind passive phrases like mistakes were made.",
       "data": [["Real apology", "Names the exact mistake"], ["PR apology", "'If anyone felt hurt'"]], "good": 0},
      {"kind": "text", "pose": ["think", "talk"], "ost": "WE RANKED THE WORST ONES", "vo": "Once you learn the checklist, you can grade any apology in ten seconds flat."},
      {"kind": "cta", "pose": ["point_down", "excited"], "ost": "FULL RANKING LINKED BELOW 👇", "vo": "What's the worst celebrity apology ever filmed? Comment it, then tap the full ranking linked below. Because"},
    ],
    "yt_title": "Why Every Celebrity Apology Video Looks the Same",
    "description": "Pip Explains, episode 10. Grey hoodie, floor camera, deep sigh, 'if anyone felt hurt': inside the PR crisis playbook behind every celebrity apology video. Watch the full tier ranking linked below!",
    "tags": ["#shorts", "#PipExplains", "#celebrityapology", "#popculture", "#prcrisis"],
    "pinned": "What's the most unforgettable celebrity apology prop — ukulele, grey hoodie, or Notes app screenshot? 👇",
  },
  # ==================== DAY 5 (Sat 2026-12-05 - TV & Ads Day — UPGRADED TO 1M-VIEW SEAMLESS LOOP MODE!) ====================
  {
    "id": "SH-021", "title": "Why Holiday Ads Make You Cry on Purpose", "idea": "ID-030",
    "angle": "90-second tearjerker ad formula + logo withheld until peak oxytocin", "color": ["#ef4444", "#1f0708"],
    "series": "PIP EXPLAINS", "ep": 11, "related": "LF-001", "publish": "2026-12-05", "slot": "07:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "90-SECOND CRY FORMULA", "vo": "holiday commercials spend millions engineering your tears in ninety seconds."},
      {"kind": "bubbles", "pose": "point_right", "ost": "THE 3-STEP SCRIPT", "vo": "Every big supermarket ad runs the exact same script. Lonely character, Acoustic piano cover of an eighties hit, Silent gift reveal.",
       "data": ["1. Lonely character", "2. Slow 80s piano cover", "3. Zero-dialogue gift"]},
      {"kind": "number", "pose": ["excited", "count"], "ost": "LOGO AT SECOND 88", "vo": "Notice they hide the brand logo until second eighty eight, right when your brain floods with oxytocin so the logo absorbs the emotion.", "data": "88 SEC"},
      {"kind": "vs", "pose": "point_right", "ost": "PITCH VS TEARJERKER", "vo": "Show a price tag first and your ad-blocker brain shuts down. Make you cry first and recall jumps fourfold, which is why",
       "data": [["Price tag first", "Brain tunes out"], ["Tears then logo", "4x memory lock"]], "good": 1},
    ],
    "yt_title": "How 90-Second Holiday Ads Trick Your Brain Into Crying",
    "description": "Lonely character, slowed-down 80s piano cover, and hiding the brand logo until second 88: here is the exact neuroscience script holiday commercials use to make you cry on schedule.",
    "tags": ["#shorts", "#PipExplains", "#marketingpsychology", "#christmasads", "#popculture"],
    "pinned": "Which holiday commercial actually got you emotional — John Lewis, Coca-Cola, or Apple? 👇",
  },
  {
    "id": "SH-022", "title": "The Background Music Trick That Manipulates You", "idea": "ID-024",
    "angle": "Reality TV Frankenbiting + waterphone stingers hijack emotion", "color": ["#3b82f6", "#061226"],
    "series": "PIP EXPLAINS", "ep": 12, "related": "LF-005", "publish": "2026-12-05", "slot": "10:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "MUTE REALITY TV RIGHT NOW", "vo": "reality TV editors can turn a polite blink into a villain origin story."},
      {"kind": "vs", "pose": "point_right", "ost": "SAME FACE, TWO SCORES", "vo": "Take two seconds of someone staring at a salad. Add warm acoustic guitar and they look heartbroken. Drop a metallic waterphone screech and they look psychotic.",
       "data": [["Warm guitar", "Looks heartbroken"], ["Metallic stinger", "Instant TV villain"]], "good": 0},
      {"kind": "bubbles", "pose": "point_right", "ost": "AUDIO BEFORE BRAIN", "vo": "Your amygdala processes scary sound frequencies faster than your eyes read facial expressions, so the soundtrack hijacks your verdict first.",
       "data": ["Sound hits amygdala first", "Reaction shot pasted in", "Audience buys the feud"]},
      {"kind": "text", "pose": ["think", "excited"], "ost": "MUTE BUTTON = TRUTH", "vo": "Mute the next dramatic dinner scene you watch and the fight disappears, proving how easily"},
    ],
    "yt_title": "Mute Any Reality TV Fight and Watch the Trick Appear",
    "description": "Waterphone stingers, reaction-shot pasting, and amygdala speed: here is how TV sound editors manufacture villains out of thin air — and what happens the second you hit mute.",
    "tags": ["#shorts", "#PipExplains", "#realitytv", "#psychology", "#filmmaking"],
    "pinned": "Ever noticed that metallic 'screech' sound effect in every US reality show? Once you hear it you can't unhear it 👇",
  },
  {
    "id": "SH-023", "title": "Why You Remember Commercials But Not Movies", "idea": "ID-014",
    "angle": "Melodic chunking + unpaid mental rent of 1990s/2000s jingles vs 200M movies", "color": ["#10b981", "#041f17"],
    "series": "PIP EXPLAINS", "ep": 13, "related": "LF-002", "publish": "2026-12-05", "slot": "13:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["point_up", "surprised"], "ost": "20-YEAR JINGLE VS $200M MOVIE", "vo": "you still know every word to a twenty-year-old insurance jingle, yet forgot the movie you watched Friday."},
      {"kind": "bars", "pose": ["present", "point_right"], "ost": "MELODIC MEMORY HACK", "vo": "Movies store plot in working memory, which fades in days. Jingles hijack melodic chunking, the exact brain circuit that locks in your A B Cs.",
       "data": [["2-hr movie plot", 0.20], ["5-note ad jingle", 0.96]]},
      {"kind": "number", "pose": ["excited", "count"], "ost": "5 NOTES + SPACED REPEATS", "vo": "Pair five simple notes with a rhyme, play it forty times across a month, and it bypasses your mental delete key permanently.", "data": "5 NOTES"},
      {"kind": "text", "pose": ["shrug", "excited"], "ost": "RENT-FREE FOR DECADES", "vo": "Companies paid once in two thousand four to live in your head forever, which explains why"},
    ],
    "yt_title": "Why You Remember 20-Year-Old Jingles Better Than Movies",
    "description": "You can sing an ad jingle from 2004 word-for-word, yet blank on a $200M movie from last week. Here is the melodic-chunking brain glitch advertisers exploit.",
    "tags": ["#shorts", "#PipExplains", "#memorypsychology", "#advertising", "#nostalgia"],
    "pinned": "Drop the oldest commercial jingle still living rent-free in your head right now 👇",
  },
  {
    "id": "SH-024", "title": "Why You Rewatch the Same Comfort Show Every December", "idea": "ID-032",
    "angle": "45-min Netflix browse paralysis -> The Office / Friends cognitive offload", "color": ["#f59e0b", "#211303"],
    "series": "PIP EXPLAINS", "ep": 14, "related": "LF-001", "publish": "2026-12-05", "slot": "16:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "4,000 NEW SHOWS... REWATCH AGAIN", "vo": "you scroll past four thousand new shows for twenty minutes just to put The Office back on."},
      {"kind": "vs", "pose": "point_right", "ost": "NEW PLOT VS KNOWN ENDING", "vo": "New shows cost mental energy: learning names, rules, and suspense. Rewatching a show you already memorized drops your cortisol because zero twists can ambush you.",
       "data": [["Brand-new show", "High brain tax"], ["5th rewatch", "Instant stress drop"]], "good": 1},
      {"kind": "bubbles", "pose": "point_right", "ost": "DECISION FATIGUE SHIELD", "vo": "Psychologists call it cognitive offloading. After making thousands of choices all week, familiar characters feel like hanging out with old friends who ask nothing back.",
       "data": ["Zero plot surprises", "Parasocial safety", "Zero decision fatigue"]},
      {"kind": "text", "pose": ["present", "excited"], "ost": "IT'S STRESS REGULATION", "vo": "So rewatching isn't laziness, it's nervous-system recovery, and that's the exact reason"},
    ],
    "yt_title": "Why You Ignore 4,000 New Shows to Rewatch The Office",
    "description": "Four thousand new titles on streaming, and you still pick the sitcom you've seen six times. Here is the psychology of cognitive offloading and comfort rewatching.",
    "tags": ["#shorts", "#PipExplains", "#netflix", "#psychology", "#comfortshows"],
    "pinned": "Be honest: which show have you rewatched at least 4 times from start to finish? 👇",
  },
  {
    "id": "SH-025", "title": "Why Filler Episodes Are Secretly Genius", "idea": "ID-020",
    "angle": "Breaking Bad 'Fly' bottle episode — studio budget starvation forged TV masterpieces", "color": ["#ec4899", "#240617"],
    "series": "PIP EXPLAINS", "ep": 15, "related": "LF-005", "publish": "2026-12-05", "slot": "20:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["point_up", "surprised"], "ost": "1 ROOM. 2 ACTORS. $0 CGI.", "vo": "Breaking Bad locked two actors in one room chasing a housefly because the show ran out of money."},
      {"kind": "number", "pose": ["excited", "count"], "ost": "THE 'BOTTLE EPISODE' RULE", "vo": "In TV, it's called a bottle episode: one existing set, tiny cast, zero explosions, saving hundreds of thousands of dollars for the season finale.", "data": "1 SET"},
      {"kind": "vs", "pose": "point_right", "ost": "LAZY FILLER VS MASTERPIECE", "vo": "Fans call it filler, yet stripping away car chases forces writers to detonate pure character tension, producing classic episodes in Friends, Brooklyn Nine-Nine, and anime.",
       "data": [["Big CGI budget", "Hides weak dialogue"], ["Locked in 1 room", "Pure character gold"]], "good": 1},
      {"kind": "text", "pose": ["think", "excited"], "ost": "BROKE BUDGETS MAKE CLASSICS", "vo": "The most debated episode of Breaking Bad only happened because"},
    ],
    "yt_title": "Why Breaking Bad Filmed 47 Minutes About One Housefly",
    "description": "One room, two characters, zero explosions: how TV budget emergencies created the 'bottle episode' — and why Breaking Bad's 'Fly' is the ultimate example. Plus watch tonight's full Reality TV Exits ranking linked below!",
    "tags": ["#shorts", "#PipExplains", "#breakingbad", "#tvshows", "#screenwriting"],
    "pinned": "Was Breaking Bad's 'Fly' episode a 10/10 masterpiece or an instant skip? Fight it out below 👇",
  },
  # ========================================================================
  # DAY 6 — SUNDAY 2026-12-06 (WEEK 1 FINALE · 1M-VIEW SEAMLESS LOOP MODE)
  # ========================================================================
  {
    "id": "SH-026", "title": "Why Your Favorite Original Movie Is Secretly a Remake", "idea": "ID-004",
    "angle": "Scarface, The Departed, Dune, A Star Is Born — Hollywood hides remakes in plain sight", "color": ["#ef4444", "#220709"],
    "series": "PIP EXPLAINS", "ep": 16, "related": "LF-006", "publish": "2026-12-06", "slot": "07:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "SCARFACE WAS A REMAKE?!", "vo": "Scarface, The Departed, and A Star Is Born were all remakes of older movies almost nobody remembers."},
      {"kind": "vs", "pose": "point_right", "ost": "ORIGINAL IP VS HIDDEN REMAKE", "vo": "Studios hate betting two hundred million dollars on an untested script. Buying a forgotten foreign hit or a nineteen thirties classic gives them a pre-tested plot with zero sequel fatigue.",
       "data": [["Brand-new script", "$200M blind gamble"], ["Forgotten classic", "Pre-tested hit"]], "good": 1},
      {"kind": "bubbles", "pose": "point_right", "ost": "4 VERSIONS OF ONE MOVIE", "vo": "A Star Is Born has been filmed four separate times since nineteen thirty-seven, and every generation swore theirs was brand new.",
       "data": ["1937 original", "1954 & 1976 versions", "2018 Oscar smash"]},
      {"kind": "text", "pose": ["think", "excited"], "ost": "CHECK THE CREDITS", "vo": "Hollywood's smartest trick isn't inventing new stories, it's waiting thirty years so audiences forget"},
    ],
    "yt_title": "Scarface and The Departed Were Both Secret Remakes",
    "description": "Scarface (1932), The Departed (Infernal Affairs, 2002), and A Star Is Born (4 versions since 1937): why Hollywood's 'original' masterpieces are often stealth remakes.",
    "tags": ["#shorts", "#PipExplains", "#movies", "#hollywood", "#filmtok"],
    "pinned": "Which 'secret remake' shocked you the most when you found out — Scarface, The Departed, or The Thing? 👇",
  },
  {
    "id": "SH-027", "title": "Why Movie Trailers Spoil the Entire Plot on Purpose", "idea": "ID-011",
    "angle": "Studio data shows spoilers boost ticket sales among casual audiences", "color": ["#8b5cf6", "#160929"],
    "series": "PIP EXPLAINS", "ep": 17, "related": "LF-006", "publish": "2026-12-06", "slot": "10:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["point_up", "surprised"], "ost": "TRAILERS SPOIL MOVIES ON PURPOSE", "vo": "movie trailers give away the final boss fight on purpose, and studios have the data to prove it works."},
      {"kind": "bars", "pose": ["present", "point_right"], "ost": "MYSTERY VS CERTAINTY", "vo": "Film nerds hate spoilers, yet studio focus groups show casual ticket buyers skip mysterious trailers when tickets cost twenty dollars.",
       "data": [["Vague mystery cut", 0.38], ["Full-plot spoiler cut", 0.84]]},
      {"kind": "bubbles", "pose": "point_right", "ost": "OUTSOURCED TRAILER HOUSES", "vo": "Directors rarely cut their own trailers. Marketing teams hire specialized trailer agencies paid on one metric: opening-weekend seats.",
       "data": ["$20 ticket risk", "Casual fans want proof", "Act 3 shot = instant hype"]},
      {"kind": "text", "pose": ["shrug", "excited"], "ost": "STOP AT 60 SECONDS", "vo": "Pro tip: turn every trailer off halfway through, because"},
    ],
    "yt_title": "Why Movie Trailers Spoil the Ending on Purpose",
    "description": "Directors hate it, fans complain about it, and studios keep doing it anyway: here is the box-office psychology behind 3-minute spoiler trailers.",
    "tags": ["#shorts", "#PipExplains", "#movietrailers", "#cinema", "#marketingpsychology"],
    "pinned": "Do you watch full movie trailers anymore, or turn them off after 45 seconds? 👇",
  },
  {
    "id": "SH-028", "title": "Why Every Blockbuster Poster Is Orange and Blue", "idea": "ID-036",
    "angle": "Color wheel complementary contrast + human skin tone = teal & orange monopoly", "color": ["#0ea5e9", "#051929"],
    "series": "PIP EXPLAINS", "ep": 18, "related": "LF-006", "publish": "2026-12-06", "slot": "13:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["surprised", "point_up"], "ost": "ORANGE & BLUE EVERYWHERE", "vo": "almost every action movie poster in the last twenty years uses the exact same two colors: teal and orange."},
      {"kind": "vs", "pose": "point_right", "ost": "COLOR WHEEL HACK", "vo": "Human skin tones sit in the orange spectrum. On a color wheel, the exact opposite of orange is cyan-blue, creating maximum visual pop on tiny phone screens.",
       "data": [["Actors & explosions", "Warm orange"], ["Shadows & night sky", "Cool teal-blue"]], "good": 1},
      {"kind": "number", "pose": ["excited", "count"], "ost": "DIGITAL COLOR GRADING", "vo": "Once Hollywood switched to digital color grading in the two thousands, studios cranked teal shadows and amber skin across every franchise.", "data": "2 COLORS"},
      {"kind": "text", "pose": ["present", "excited"], "ost": "YOU CAN NEVER UNSEE IT", "vo": "Open your streaming app tonight and check the top row, where you'll notice"},
    ],
    "yt_title": "Why Every Action Movie Poster Is Orange and Blue",
    "description": "Mad Max, Transformers, Dune, Marvel, Blade Runner: once you learn the color-wheel trick behind Hollywood's teal-and-orange obsession, you can never unsee it.",
    "tags": ["#shorts", "#PipExplains", "#colorgrading", "#filmmaking", "#design"],
    "pinned": "Once you see the Teal & Orange rule, every Netflix row looks identical. Name a poster that actually broke it 👇",
  },
  {
    "id": "SH-029", "title": "Dictionaries Now Crown Memes as Word of the Year", "idea": "ID-031",
    "angle": "Oxford/Merriam-Webster crown internet slang for viral PR & linguistic speed", "color": ["#f59e0b", "#221404"],
    "series": "PIP EXPLAINS", "ep": 19, "related": "LF-002", "publish": "2026-12-06", "slot": "16:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["point_up", "surprised"], "ost": "MEMES RUN THE DICTIONARY", "vo": "serious dictionary editors spend every December crowning internet brain-rot as the official Word of the Year."},
      {"kind": "bubbles", "pose": "point_right", "ost": "SLANG AT WARP SPEED", "vo": "From selfie and goblin mode to rizz and brain rot, new slang used to take thirty years to enter print. Now TikTok mutates English in thirty days.",
       "data": ["1990s: 30-year lag", "TikTok: 30-day slang", "Editors track live feeds"]},
      {"kind": "vs", "pose": "point_right", "ost": "GRAMMAR VS VIRAL PR", "vo": "And dictionaries aren't naive: picking a chaotic Gen-Z word guarantees forty-eight hours of free global news arguments.",
       "data": [["Polite academic word", "Zero headlines"], ["Chaotic internet slang", "Global news debate"]], "good": 1},
      {"kind": "text", "pose": ["shrug", "excited"], "ost": "INTERNET WRITES ENGLISH", "vo": "That's the genius marketing loop behind why"},
    ],
    "yt_title": "Why Dictionaries Keep Crowning Memes Word of the Year",
    "description": "Goblin mode, rizz, brain rot, parasocial: why centuries-old dictionaries now crown chaotic internet slang every December — and how it gets them free global PR.",
    "tags": ["#shorts", "#PipExplains", "#wordoftheyear", "#internetSlang", "#linguistics"],
    "pinned": "What single internet word defined 2026 for you? Drop one word below 👇",
  },
  {
    "id": "SH-030", "title": "I Posted 36 Videos in 6 Days — Here's What Happened", "idea": "ID-034",
    "angle": "Week 1 finale payoff to SH-008: real @gtcodexus data (0 -> 3,378+ views, 1,100+ breakout Short, 51 subs)", "color": ["#10b981", "#042118"],
    "series": "PIP EXPLAINS", "ep": 20, "related": "LF-006", "publish": "2026-12-06", "slot": "20:00",
    "seamless_loop": True,
    "beats": [
      {"kind": "hook", "pose": ["excited", "point_up"], "ost": "36 VIDEOS IN 6 DAYS: RESULTS", "vo": "posting thirty Shorts and six deep-dive videos in six straight days taught us one brutal truth about YouTube."},
      {"kind": "bars", "pose": ["present", "point_right"], "ost": "VOLUME BEATS PERFECTION", "vo": "Three uploads sat under ten views while four surprise Shorts exploded past three thousand total views, proving you cannot predict your winners from the edit bay.",
       "data": [["Quiet uploads", 0.08], ["4 breakout Shorts", 0.94]]},
      {"kind": "bubbles", "pose": "point_right", "ost": "3 RULES THAT WORKED", "vo": "Every breakout hit shared three traits: a contrarian hook under fifty-seven characters, visual changes every two seconds, and zero wasted outro fluff.",
       "data": ["<=57-char hook title", "2-second visual shifts", "Seamless replay loop"]},
      {"kind": "text", "pose": ["think", "excited"], "ost": "WEEK 2 STARTS TOMORROW", "vo": "And watching fifty-one new subscribers join from scratch proved why"},
    ],
    "yt_title": "We Posted 36 Videos in 6 Days (Real Algorithm Results)",
    "description": "Six days, 30 Shorts, and 6 full-length video essays from zero: here are the real numbers, our 4 breakout Shorts, and the 3 retention rules we're taking into Week 2. Watch tonight's Sequels Deep Dive linked below!",
    "tags": ["#shorts", "#PipExplains", "#youtubegrowth", "#creatorjourney", "#youtubealgorithm"],
    "pinned": "Week 1 (36 videos!) is officially in the books — did you find us from a Short or a Deep Dive? 👇",
  },
]

def vo_text(s):
    return " ".join(b["vo"] for b in s["beats"])

SCRIPTS.extend([
    {
        "id": "SH-036",
        "series": "ALGORITHM MATH",
        "ep": 36,
        "title": "The 3-Second Algorithm Test You Fail Every Morning",
        "idea": "Algorithm Math",
        "angle": "3-second retention hook",
        "color": [
            "#FF3B30",
            "#1A0808"
        ],
        "yt_title": "The 3-Second Algorithm Test You Fail Every Morning",
        "description": "You think you choose what to watch, but the algorithm already tested you in 3 seconds.\n\n#shorts #youtubealgorithm #psychology #internetculture",
        "tags": [
            "youtube algorithm",
            "3 second rule",
            "attention economy",
            "psychology",
            "shorts"
        ],
        "pinned": "Which video kept you scrolling today?",
        "beats": [
            {
                "kind": "hook",
                "ost": "THE 3-SECOND TEST",
                "vo": "You think you choose what to watch, but the algorithm grades your attention in the first three seconds."
            },
            {
                "kind": "body",
                "ost": "STOPPED SCROLLING?",
                "vo": "The moment your thumb pauses, it logs a micro-signal and immediately queues three more just like it."
            },
            {
                "kind": "body",
                "ost": "THE LOOP",
                "vo": "That is why you open an app for one quick video and look up forty minutes later."
            },
            {
                "kind": "outro",
                "ost": "THE SIGNAL",
                "vo": "Every pause is a vote for what shows up next."
            }
        ]
    },
    {
        "id": "SH-037",
        "series": "POP-CULTURE ECON",
        "ep": 37,
        "title": "The $19 \"Artisanal\" Economics Trick Coffee Shops Use",
        "idea": "Pop-Culture Economics",
        "angle": "Luxury pricing psychology",
        "color": [
            "#FF9500",
            "#1A1005"
        ],
        "yt_title": "The $19 \"Artisanal\" Economics Trick Coffee Shops Use",
        "description": "Why one word on a menu changes how much people are willing to pay.\n\n#shorts #economics #coffee #marketing #psychology",
        "tags": [
            "artisanal coffee",
            "pricing psychology",
            "marketing tricks",
            "economics",
            "shorts"
        ],
        "pinned": "Would you pay $19 for a coffee?",
        "beats": [
            {
                "kind": "hook",
                "ost": "$19 COFFEE",
                "vo": "How does a single cup of iced coffee sell for nineteen dollars? It comes down to one word: artisanal."
            },
            {
                "kind": "body",
                "ost": "PERCEIVED VALUE",
                "vo": "When a menu frames a simple drink as small-batch and handcrafted, your brain stops comparing it to regular coffee."
            },
            {
                "kind": "body",
                "ost": "THE ANCHOR",
                "vo": "Put a nineteen-dollar drink at the top of the board, and suddenly an eight-dollar latte feels like a bargain."
            },
            {
                "kind": "outro",
                "ost": "PRICE ANCHORING",
                "vo": "That is price anchoring\u2014and it works every time."
            }
        ]
    },
    {
        "id": "SH-038",
        "series": "POP-CULTURE ECON",
        "ep": 38,
        "title": "Why Every Tech Keynote Waits Until Minute 56 for \"One More Thing\"",
        "idea": "Platform Economics",
        "angle": "Keynote hype engineering",
        "color": [
            "#007AFF",
            "#06101E"
        ],
        "yt_title": "Why Every Tech Keynote Waits Until Minute 56 for \"One More Thing\"",
        "description": "Why tech companies save their biggest reveal for the final minutes.\n\n#shorts #tech #keynote #marketing #economics",
        "tags": [
            "tech keynote",
            "one more thing",
            "marketing",
            "apple",
            "economics",
            "shorts"
        ],
        "pinned": "What was the best keynote reveal ever?",
        "beats": [
            {
                "kind": "hook",
                "ost": "ONE MORE THING...",
                "vo": "Every major tech keynote uses the exact same ending: they wrap up, pause, and say, one more thing."
            },
            {
                "kind": "body",
                "ost": "PEAK-END RULE",
                "vo": "It is based on the peak-end rule\u2014people judge an entire event by its most intense moment and its ending."
            },
            {
                "kind": "body",
                "ost": "THE PAYOFF",
                "vo": "By holding the biggest reveal until minute fifty-six, every headline focuses on the finale instead of the filler."
            },
            {
                "kind": "outro",
                "ost": "TIMING IS EVERYTHING",
                "vo": "It is never an afterthought\u2014it is the whole strategy."
            }
        ]
    },
    {
        "id": "SH-039",
        "series": "POP-CULTURE ECON",
        "ep": 39,
        "title": "How Movie Studios Turn 2-Star Reviews Into \"5-Star\" Posters",
        "idea": "Pop-Culture Economics",
        "angle": "Quote-mining marketing",
        "color": [
            "#AF52DE",
            "#14091C"
        ],
        "yt_title": "How Movie Studios Turn 2-Star Reviews Into \"5-Star\" Posters",
        "description": "How studios turn mixed reviews into glowing poster quotes.\n\n#shorts #movies #marketing #cinema #hollywood",
        "tags": [
            "movie posters",
            "film marketing",
            "bad reviews",
            "hollywood",
            "shorts"
        ],
        "pinned": "Have you ever been tricked by a movie poster?",
        "beats": [
            {
                "kind": "hook",
                "ost": "\"A TRIUMPH!\"",
                "vo": "If a movie poster features a two-word rave quote from a site you have never heard of, look closer."
            },
            {
                "kind": "body",
                "ost": "QUOTE MINING",
                "vo": "Studios routinely pull three glowing words out of a much harsher review."
            },
            {
                "kind": "body",
                "ost": "THE FULL LINE",
                "vo": "A critic might write: a triumph of marketing over actual storytelling. The poster simply prints: a triumph!"
            },
            {
                "kind": "outro",
                "ost": "READ THE FULL REVIEW",
                "vo": "Context is everything\u2014especially in quotation marks."
            }
        ]
    },
    {
        "id": "SH-040",
        "series": "ALGORITHM MATH",
        "ep": 40,
        "title": "The 15-Second Hook That Traps You in \"Watch Later\" Forever",
        "idea": "15-Second Rule",
        "angle": "Digital hoarding psychology",
        "color": [
            "#5856D6",
            "#0B0B1E"
        ],
        "yt_title": "The 15-Second Hook That Traps You in \"Watch Later\" Forever",
        "description": "Why your Watch Later playlist keeps growing.\n\n#shorts #youtube #psychology #internetculture #productivity",
        "tags": [
            "watch later",
            "youtube psychology",
            "procrastination",
            "internet culture",
            "shorts"
        ],
        "pinned": "How many videos are in your Watch Later right now?",
        "beats": [
            {
                "kind": "hook",
                "ost": "4,892 VIDEOS",
                "vo": "Most people have hundreds of videos in their Watch Later playlist\u2014and rarely watch any of them."
            },
            {
                "kind": "body",
                "ost": "ASPIRATIONAL SAVING",
                "vo": "Psychologists call it aspirational saving: you save a long documentary because you like the idea of watching it."
            },
            {
                "kind": "body",
                "ost": "THE REWARD",
                "vo": "Just hitting save gives your brain a small hit of accomplishment, without doing the work."
            },
            {
                "kind": "outro",
                "ost": "BE HONEST",
                "vo": "And then you go right back to scrolling Shorts."
            }
        ]
    },
    {
        "id": "SH-041",
        "series": "POP-CULTURE ECON",
        "ep": 41,
        "title": "The $20/Month Economics of Every \"AI Startup\" Wrapper",
        "idea": "Platform Economics",
        "angle": "AI wrapper business model",
        "color": [
            "#00C7BE",
            "#041A18"
        ],
        "yt_title": "The $20/Month Economics of Every \"AI Startup\" Wrapper",
        "description": "How AI wrapper startups price a $20/month subscription.\n\n#shorts #ai #startups #tech #economics",
        "tags": [
            "ai startups",
            "tech economics",
            "saas",
            "artificial intelligence",
            "shorts"
        ],
        "pinned": "How many AI subscriptions do you use?",
        "beats": [
            {
                "kind": "hook",
                "ost": "$20/MO WRAPPER",
                "vo": "Many new AI apps are built as thin interfaces sitting on top of the exact same underlying models."
            },
            {
                "kind": "body",
                "ost": "THE ECONOMICS",
                "vo": "They pay pennies per request to an API, then bundle it into a clean twenty-dollar monthly subscription."
            },
            {
                "kind": "body",
                "ost": "THE MOAT",
                "vo": "The real product is not the AI\u2014it is the workflow and convenience that keeps you from switching."
            },
            {
                "kind": "outro",
                "ost": "SIMPLE MATH",
                "vo": "In software, packaging often beats invention."
            }
        ]
    },
    {
        "id": "SH-042",
        "series": "POP-CULTURE ECON",
        "ep": 42,
        "title": "Why Fast Food Apps Lose Money on Fries to Sell Your Data",
        "idea": "Pop-Culture Economics",
        "angle": "App data harvesting",
        "color": [
            "#FF2D55",
            "#1C060D"
        ],
        "yt_title": "Why Fast Food Apps Lose Money on Fries to Sell Your Data",
        "description": "Why fast food chains push app-only deals so hard.\n\n#shorts #fastfood #data #economics #marketing",
        "tags": [
            "fast food apps",
            "data privacy",
            "marketing",
            "economics",
            "shorts"
        ],
        "pinned": "Do you order through fast food apps?",
        "beats": [
            {
                "kind": "hook",
                "ost": "FREE FRIES?",
                "vo": "Ever notice how fast food chains offer their best deals exclusively inside their mobile apps?"
            },
            {
                "kind": "body",
                "ost": "FIRST-PARTY DATA",
                "vo": "Those free fries are a customer acquisition cost\u2014they want your order history, location, and push-notification access."
            },
            {
                "kind": "body",
                "ost": "HABIT LOOP",
                "vo": "Once you are in the app, a single well-timed notification at dinner drives repeat visits all year."
            },
            {
                "kind": "outro",
                "ost": "THE REAL VALUE",
                "vo": "The fries cost pennies. The habit is worth millions."
            }
        ]
    },
    {
        "id": "SH-043",
        "series": "ALGORITHM MATH",
        "ep": 43,
        "title": "The 8-Second Reality TV Edit That Doubles Ad Revenue",
        "idea": "Algorithm/Editing Math",
        "angle": "Cliffhanger editing math",
        "color": [
            "#FF375F",
            "#1C060E"
        ],
        "yt_title": "The 8-Second Reality TV Edit That Doubles Ad Revenue",
        "description": "Why reality TV always cuts to commercial right before the answer.\n\n#shorts #realitytv #editing #television #psychology",
        "tags": [
            "reality tv",
            "video editing",
            "tv tricks",
            "ad revenue",
            "shorts"
        ],
        "pinned": "Which show does this the most?",
        "beats": [
            {
                "kind": "hook",
                "ost": "CUT TO AD",
                "vo": "Reality TV editors rely on one classic trick: cutting to commercial right before the big reveal."
            },
            {
                "kind": "body",
                "ost": "OPEN LOOP",
                "vo": "It creates an open loop in your brain\u2014you physically hate leaving a question unanswered."
            },
            {
                "kind": "body",
                "ost": "THE REPLAY",
                "vo": "So you sit through three minutes of ads, only for the show to replay the exact same sentence."
            },
            {
                "kind": "outro",
                "ost": "RETENTION MATH",
                "vo": "That eight-second pause is worth millions in ad retention."
            }
        ]
    },
    {
        "id": "SH-044",
        "series": "POP-CULTURE ECON",
        "ep": 44,
        "title": "The $35 \"Free Shipping\" Math That Always Beats Your Brain",
        "idea": "Consumer Economics",
        "angle": "Free shipping threshold",
        "color": [
            "#34C759",
            "#061A0B"
        ],
        "yt_title": "The $35 \"Free Shipping\" Math That Always Beats Your Brain",
        "description": "Why shoppers spend $50 just to avoid a $6 shipping fee.\n\n#shorts #shopping #economics #psychology #ecommerce",
        "tags": [
            "free shipping",
            "consumer psychology",
            "ecommerce",
            "economics",
            "shorts"
        ],
        "pinned": "Have you ever added an extra item just for free shipping?",
        "beats": [
            {
                "kind": "hook",
                "ost": "FREE SHIPPING",
                "vo": "Why do shoppers happily spend fifty dollars just to avoid paying a six-dollar shipping fee?"
            },
            {
                "kind": "body",
                "ost": "ZERO PRICE EFFECT",
                "vo": "Behavioral economists call it the zero-price effect\u2014our brains treat \"free\" as disproportionately valuable."
            },
            {
                "kind": "body",
                "ost": "CART VALUE",
                "vo": "Stores set the free-shipping threshold just above their average order, knowing you will add one more item."
            },
            {
                "kind": "outro",
                "ost": "SMART MATH",
                "vo": "You feel like you saved six dollars, and they doubled the sale."
            }
        ]
    },
    {
        "id": "SH-045",
        "series": "POP-CULTURE ECON",
        "ep": 45,
        "title": "Why Every \"Year-End Trend\" List Is Actually Written in October",
        "idea": "Pop-Culture Economics",
        "angle": "Media publishing calendar",
        "color": [
            "#FF9F0A",
            "#1A1104"
        ],
        "yt_title": "Why Every \"Year-End Trend\" List Is Actually Written in October",
        "description": "Why December trend roundups miss everything that happens in November.\n\n#shorts #trends #media #internetculture #popculture",
        "tags": [
            "year end trends",
            "media",
            "internet culture",
            "pop culture",
            "shorts"
        ],
        "pinned": "What was your favorite trend this year?",
        "beats": [
            {
                "kind": "hook",
                "ost": "WRITTEN IN OCT",
                "vo": "Every December, the internet fills up with Best Trends of the Year lists\u2014and most were written in October."
            },
            {
                "kind": "body",
                "ost": "LEAD TIME",
                "vo": "Major publications lock their year-end roundups months early to hit print and holiday schedules."
            },
            {
                "kind": "body",
                "ost": "BLIND SPOT",
                "vo": "That means if a massive meme or trend blows up in November, it often gets left off completely."
            },
            {
                "kind": "outro",
                "ost": "CALENDAR TRICK",
                "vo": "Your year-in-review is really just January through October."
            }
        ]
    }
])

SCRIPTS.extend([
    {
        "id": "SH-046",
        "series": "POP-CULTURE ECON",
        "ep": 46,
        "title": "Why GTA 6 Has More Hype Than Any Game in History",
        "idea": "GTA 6 Hype",
        "angle": "Scarcity marketing + seamless loop",
        "color": [
            "#FF2D55",
            "#1C060D"
        ],
        "yt_title": "Why GTA 6 Has More Hype Than Any Game in History",
        "description": "Rockstar spent a decade saying almost nothing\u2014and that silence is worth billions.\n\n#shorts #gta6 #gaming #marketing #popculture",
        "tags": [
            "gta 6",
            "rockstar games",
            "gaming hype",
            "marketing",
            "shorts"
        ],
        "pinned": "Are you playing GTA 6 on day one?",
        "beats": [
            {
                "kind": "hook",
                "ost": "10 YEARS OF SILENCE",
                "vo": "...which is why Rockstar spent over a decade saying almost nothing about GTA 6."
            },
            {
                "kind": "body",
                "ost": "SCARCITY EFFECT",
                "vo": "When every other studio drops weekly teasers, disappearing makes a single trailer feel like a global event."
            },
            {
                "kind": "body",
                "ost": "GENERATIONAL GAP",
                "vo": "Plus, kids who played GTA 5 are now adults with jobs\u2014so two generations are waiting for the same game."
            },
            {
                "kind": "outro",
                "ost": "SILENCE = BILLIONS",
                "vo": "In attention economics, silence is the loudest marketing tool..."
            }
        ]
    },
    {
        "id": "SH-047",
        "series": "TECH EXPLAINED",
        "ep": 47,
        "title": "iPhone vs. Samsung: Which One Is Actually Better in 2026?",
        "idea": "iPhone vs. Samsung",
        "angle": "Ecosystem vs Hardware + seamless loop",
        "color": [
            "#007AFF",
            "#06101E"
        ],
        "yt_title": "iPhone vs. Samsung: Which One Is Actually Better in 2026?",
        "description": "People argue about cameras and specs, but the real winner comes down to one thing.\n\n#shorts #iphone #samsung #tech #smartphones",
        "tags": [
            "iphone vs samsung",
            "apple",
            "samsung",
            "smartphones",
            "tech",
            "shorts"
        ],
        "pinned": "Team iPhone or Team Samsung?",
        "beats": [
            {
                "kind": "hook",
                "ost": "IPHONE VS SAMSUNG",
                "vo": "...and that is why the iPhone versus Samsung debate comes down to one simple trade-off."
            },
            {
                "kind": "body",
                "ost": "HARDWARE FREEDOM",
                "vo": "Samsung wins on raw hardware\u2014better zoom, faster charging, and total freedom to customize."
            },
            {
                "kind": "body",
                "ost": "THE ECOSYSTEM",
                "vo": "iPhone wins on consistency\u2014longer software support, higher resale value, and an ecosystem that locks you in."
            },
            {
                "kind": "outro",
                "ost": "THE REAL ANSWER",
                "vo": "Buy Samsung for the phone, buy iPhone for everything around it..."
            }
        ]
    },
    {
        "id": "SH-048",
        "series": "HISTORY & POWER",
        "ep": 48,
        "title": "Why the US Military Is Considered So Formidable",
        "idea": "US Military Strength",
        "angle": "Global logistics + seamless loop",
        "color": [
            "#34C759",
            "#061A0B"
        ],
        "yt_title": "Why the US Military Is Considered So Formidable",
        "description": "It is not just the budget\u2014it is the ability to move an entire force anywhere on Earth in 24 hours.\n\n#shorts #military #logistics #history #geopolitics",
        "tags": [
            "us military",
            "logistics",
            "geopolitics",
            "defense",
            "shorts"
        ],
        "pinned": "Did you know logistics wins wars?",
        "beats": [
            {
                "kind": "hook",
                "ost": "BEYOND THE BUDGET",
                "vo": "...because everyone talks about the US military budget, but the real secret is logistics."
            },
            {
                "kind": "body",
                "ost": "ANYWHERE IN 24 HRS",
                "vo": "With eleven nuclear aircraft carriers and hundreds of global bases, it can project power anywhere in hours."
            },
            {
                "kind": "body",
                "ost": "SUPPLY CHAINS",
                "vo": "Other countries can defend their borders\u2014almost none can sustain a full supply chain across two oceans."
            },
            {
                "kind": "outro",
                "ost": "LOGISTICS WINS",
                "vo": "Weapons win battles, but logistics wins wars..."
            }
        ]
    },
    {
        "id": "SH-049",
        "series": "EVERYDAY HISTORY",
        "ep": 49,
        "title": "Why Humans Still Use Fireworks for Every Celebration",
        "idea": "Fireworks for Celebrations",
        "angle": "Cultural origin + seamless loop",
        "color": [
            "#FF9500",
            "#1A1005"
        ],
        "yt_title": "Why Humans Still Use Fireworks for Every Celebration",
        "description": "We have been blowing up the sky for over a thousand years\u2014and it started as a warning.\n\n#shorts #history #fireworks #culture #facts",
        "tags": [
            "fireworks",
            "history facts",
            "celebrations",
            "culture",
            "shorts"
        ],
        "pinned": "What is the best fireworks show you have seen?",
        "beats": [
            {
                "kind": "hook",
                "ost": "1,000 YEARS AGO",
                "vo": "...which is why we have been blowing up the sky for over a thousand years."
            },
            {
                "kind": "body",
                "ost": "SCARING SPIRITS",
                "vo": "In ancient China, people tossed bamboo into fires to create loud bangs that scared away evil spirits."
            },
            {
                "kind": "body",
                "ost": "ROYAL FLEX",
                "vo": "Once gunpowder arrived, kings used fireworks to show off wealth and celebrate military victories."
            },
            {
                "kind": "outro",
                "ost": "SAME INSTINCT",
                "vo": "Centuries later, nothing says celebration like controlled explosions..."
            }
        ]
    },
    {
        "id": "SH-050",
        "series": "INTERNET CULTURE",
        "ep": 50,
        "title": "Why IShowSpeed Is Obsessed With Cristiano Ronaldo",
        "idea": "IShowSpeed & Cristiano Ronaldo",
        "angle": "Creator brand loop + seamless loop",
        "color": [
            "#FF3B30",
            "#1A0808"
        ],
        "yt_title": "Why IShowSpeed Is Obsessed With Cristiano Ronaldo",
        "description": "It started as a meme and turned into one of the smartest personal-brand loops on the internet.\n\n#shorts #ishowspeed #ronaldo #internetculture #youtube",
        "tags": [
            "ishowspeed",
            "cristiano ronaldo",
            "internet culture",
            "youtube",
            "shorts"
        ],
        "pinned": "Have you seen Speed meet Ronaldo?",
        "beats": [
            {
                "kind": "hook",
                "ost": "THE ULTIMATE FAN",
                "vo": "...and that is how IShowSpeed turned a Ronaldo meme into a genius brand move."
            },
            {
                "kind": "body",
                "ost": "GLOBAL CROSSOVER",
                "vo": "By tying his energy to the most followed athlete on Earth, Speed tapped into a massive global football audience."
            },
            {
                "kind": "body",
                "ost": "THE PAYOFF",
                "vo": "Every reaction, jersey, and bark turned into a running storyline that peaked when they actually met."
            },
            {
                "kind": "outro",
                "ost": "BRAND LOOP",
                "vo": "In creator culture, consistency turns a joke into a movement..."
            }
        ]
    },
    {
        "id": "SH-051",
        "series": "ALGORITHM MATH",
        "ep": 51,
        "title": "Why YouTube Pays 10x Less in Some Countries",
        "idea": "Why RPM Is Low in Other Countries",
        "angle": "Ad market economics + seamless loop",
        "color": [
            "#5856D6",
            "#0B0B1E"
        ],
        "yt_title": "Why YouTube Pays 10x Less in Some Countries",
        "description": "Same million views, completely different paycheck\u2014here is how advertiser math works.\n\n#shorts #youtube #rpm #creatoreconomy #economics",
        "tags": [
            "youtube rpm",
            "youtube monetization",
            "creator economy",
            "adsense",
            "shorts"
        ],
        "pinned": "Where are most of your viewers from?",
        "beats": [
            {
                "kind": "hook",
                "ost": "10X PAY GAP",
                "vo": "...which is why two creators can get the exact same million views and earn ten times less."
            },
            {
                "kind": "body",
                "ost": "ADVERTISER BIDDING",
                "vo": "YouTube does not set your pay\u2014advertisers do, by bidding for viewers in countries with high spending power."
            },
            {
                "kind": "body",
                "ost": "THE MATH",
                "vo": "A US or UK viewer might bring ten dollars per thousand views, while other regions bring under one dollar."
            },
            {
                "kind": "outro",
                "ost": "AUDIENCE MATTERS",
                "vo": "On YouTube, who watches matters just as much as how many watch..."
            }
        ]
    },
    {
        "id": "SH-052",
        "series": "POP-CULTURE ECON",
        "ep": 52,
        "title": "Why DC Animation Didn't Drop a Major Movie in 2026",
        "idea": "DC Animation in 2026",
        "angle": "Studio reboot strategy + seamless loop",
        "color": [
            "#AF52DE",
            "#14091C"
        ],
        "yt_title": "Why DC Animation Didn't Drop a Major Movie in 2026",
        "description": "DC used to dominate animated movies every year\u2014then 2026 went quiet. Here is why.\n\n#shorts #dc #animation #movies #hollywood",
        "tags": [
            "dc animation",
            "dc studios",
            "animated movies",
            "hollywood",
            "shorts"
        ],
        "pinned": "What is your favorite DC animated movie?",
        "beats": [
            {
                "kind": "hook",
                "ost": "WHERE IS DC?",
                "vo": "...and that is why DC Animation went noticeably quiet in 2026."
            },
            {
                "kind": "body",
                "ost": "THE REBOOT",
                "vo": "With DC Studios restructuring under one unified universe, standalone animated slates were paused or scaled back."
            },
            {
                "kind": "body",
                "ost": "NEW FOCUS",
                "vo": "Instead of direct-to-video releases, the studio shifted focus toward big theatrical bets and canon series."
            },
            {
                "kind": "outro",
                "ost": "WAITING GAME",
                "vo": "The animated era is not dead, it is just being rebuilt..."
            }
        ]
    }
])

SCRIPTS.extend([
    {
        "id": "SH-053",
        "series": "QUICK GUIDE",
        "ep": 53,
        "title": "How to View Your Spotify Wrapped 2026 in 15 Seconds",
        "idea": "How to view Spotify Wrapped",
        "angle": "Fast step-by-step guide",
        "color": [
            "#1DB954",
            "#061A0D"
        ],
        "yt_title": "How to View Your Spotify Wrapped 2026 in 15 Seconds",
        "description": "Can't find your Spotify Wrapped 2026? Here is the fastest way to open it in 15 seconds.\n\n#shorts #spotifywrapped #spotify #wrapped2026 #howto",
        "tags": [
            "spotify wrapped",
            "spotify wrapped 2026",
            "how to view spotify wrapped",
            "spotify",
            "shorts"
        ],
        "pinned": "Who was your #1 artist this year?",
        "beats": [
            {
                "kind": "hook",
                "ost": "FIND WRAPPED FAST",
                "vo": "...and that is how you find your Spotify Wrapped in ten seconds."
            },
            {
                "kind": "body",
                "ost": "1. UPDATE THE APP",
                "vo": "First, update the Spotify app in the App Store or Google Play\u2014if it is outdated, Wrapped will not show up."
            },
            {
                "kind": "body",
                "ost": "2. TAP WRAPPED TAB",
                "vo": "Next, open the app, tap the Wrapped tab at the top of your Home screen, or type spotify colon wrapped in search."
            },
            {
                "kind": "outro",
                "ost": "YOU ARE IN",
                "vo": "Tap your story, and you are in..."
            }
        ]
    }
])

SCRIPTS.extend([
    {
        "id": "SH-054",
        "series": "TECH ECONOMICS",
        "ep": 54,
        "title": "Why ChatGPT Pro Costs $200/Month (The Real Math)",
        "idea": "chatgpt pro",
        "angle": "Compute economics + seamless loop",
        "color": [
            "#10A37F",
            "#041C16"
        ],
        "yt_title": "Why ChatGPT Pro Costs $200/Month (The Real Math)",
        "description": "Why does ChatGPT Pro cost $200/month\u201410x more than ChatGPT Plus? Here is the real compute math.\n\n#shorts #chatgptpro #chatgpt #openai #ai #economics",
        "tags": [
            "chatgpt pro",
            "chatgpt",
            "openai",
            "ai economics",
            "pip explains",
            "tech",
            "shorts"
        ],
        "pinned": "Would you ever pay $200/month for AI?",
        "beats": [
            {
                "kind": "hook",
                "ost": "$200/MONTH?!",
                "vo": "...which is why ChatGPT Pro costs two hundred dollars a month\u2014ten times more than Plus."
            },
            {
                "kind": "body",
                "ost": "THE REAL COST",
                "vo": "Most people think they are paying for a smarter model, but the real cost is compute."
            },
            {
                "kind": "body",
                "ost": "HEAVY GPU BURN",
                "vo": "Every deep reasoning prompt burns massive GPU power, meaning heavy users actually cost OpenAI money on the twenty-dollar plan."
            },
            {
                "kind": "outro",
                "ost": "UNLIMITED COMPUTE",
                "vo": "So two hundred bucks is not for casual chatting\u2014it is an unlimited compute pass for power users..."
            }
        ]
    }
])
