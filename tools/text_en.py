# English text for bylta.app/en/. Edit here and run: python3 tools/build.py
T = dict(
    lang="en", other_lang="sv", other_lang_name="Svenska", home="./", alt_home="../",
    canonical="https://bylta.app/en/",
    skip="Skip to content", nav_label="Main", theme="Switch light/dark theme",
    nav_try="Try it", nav_features="Features", nav_bayes="How it learns", nav_get="Coming to iPhone",
    title="Bylta: what should the kids wear today?",
    desc="Bylta tells you what your preschoolers should wear every day: winter overall or rain gear, layers, mittens and a pack list. Built on SMHI, Yr and how your own kids run warm or cold.",
    pill_b="New", pill="A Bayesian model that learns each child",
    h1='Rain gear or <span class="snow">winter</span> <span class="rain">overall?</span><br>Bylta knows.',
    lead="Bylta tells you what your preschoolers should wear, every morning. Outerwear, layers, mittens and what goes in the bag. Built for the grey zone around 0&nbsp;°C, where weather apps give up.",
    cta1="Coming to iPhone", cta1_small="Hear when it launches",
    cta2="Try the model", cta2_small="Drag the sliders below",
    hero_meta=["SMHI + Yr + Open-Meteo", "Learns your kids", "No account", "Your data stays with you"],
    shot="en", shot_alt="Bylta on iPhone: one card per child with outerwear, layers, accessories and a pack list.",
    float_a="🌧️ Slush after lunch: <b>+1&nbsp;°C</b> and 4&nbsp;mm of rain yesterday",
    float_b="🎒 Also pack: <b>winter overall</b>",
    works_label="Built on", works=["SMHI", "Yr / MET Norway", "Open-Meteo", "iCloud", "Widgets", "Live Activity"],

    story_kicker="The 07:15 problem", story_title="+1&nbsp;°C. Snow yesterday. Two sets in the hallway.",
    story_lead="Weather apps tell you the temperature. Bylta tells you what to put on your kids.",
    story=[
        ("06:45", "The forecast says “sleet, maybe”. Is it wet snow that soaks into the overall, or dry snow that just bounces off?"),
        ("07:15", "Lined rain gear or the winter overall? Pick wrong and it's a soaked overall by ten, or a shivering four-year-old at pickup."),
        ("16:30", "“How was today?” One tap. Bylta learns that your child runs cold, and chooses warmer next time."),
    ],

    try_kicker="Try it", try_title="Drag the weather and see what Bylta picks",
    try_lead="This is a simplified version of the app's real decision model, running in your browser. The bars show the probability that each outfit is the best choice, with all the uncertainty weighed in.",
    c_temp="Temperature", c_rain="Chance of precipitation", c_wind="Wind", c_calm="Calm", c_gale="Strong",
    c_child="The child", c_cold="Runs cold", c_warm="Runs warm",
    try_child="Your child today", try_posterior="Probability of being the best choice",
    try_note="In the app, Bylta also weighs the ground (slush, mud, frost), goes hour by hour through the outdoor times, and uses what it has learned about your own kids.",

    feat_kicker="Features", feat_title="Every hallway decision, settled the night before",
    features=[
        ("🧒", "One card per child", "Outerwear first, then layers, hat, mittens and boots, and finally the pack list. Two siblings can get different clothes on the same day.", "wide",
         '<div class="chips"><span class="chip">🐑 Wool base layer</span><span class="chip">🧶 Fleece</span><span class="chip">🧤 Lined mittens</span><span class="chip">👢 Lined boots</span></div>'),
        ("🔁", "Change after lunch", "Frost in the morning and slush after lunch? Bylta says: overall in the morning, rain gear in the bag for the afternoon.", "wide", ""),
        ("💬", "Why?", "Every recommendation comes with a reason: “Expect slush after lunch (+1&nbsp;°C): 4&nbsp;mm of rain in the last 24 h.”", "", ""),
        ("🎒", "The pack list", "Spare mittens, wool socks, a dry change, and “pack the other set” on days that could go either way.", "", ""),
        ("🌙", "Tomorrow", "See tomorrow in the evening and lay the clothes out before bedtime.", "", ""),
        ("📱", "Widgets and morning view", "The kids' clothes on your home and lock screen, and in the Dynamic Island from breakfast to drop-off.", "dark wide",
         '<div class="lock"><div class="row"><span class="tile rain">☂️</span><span><span class="who">Alva</span><br>Lined rain gear</span></div><div class="row"><span class="tile snow">❄️</span><span><span class="who">Ville</span><br>Winter overall</span></div></div>'),
        ("👨‍👩‍👧", "The whole family", "Invite the other parent through iCloud. Same kids, same settings, and both of you can answer “How was it?”. Teachers' and the kids' own answers count too.", "wide", ""),
        ("🌸", "All year round", "Winter overall in January, softshell in April, sun hat and sunscreen in July. Warm summer rain? Light clothes, rain gear in the bag.", "", ""),
        ("⏰", "Your outdoor times", "Set when the kids are outside, and only those hours count. The forecast can be for your location or the preschool's.", "", ""),
        ("🇸🇪", "Made for Swedish preschool", "Lined rain trousers, sandpits, outdoor time 9–11 and 14–16. In Swedish, with English as an option.", "", ""),
    ],

    sig_kicker="Smarter than a thermometer", sig_title="The hard zone around zero",
    sig_lead="+1&nbsp;°C can be snow, rain or slush. Bylta looks at what actually decides it.",
    signals=[
        ("Wet-bulb temperature", "Snow or rain is decided by the wet-bulb temperature (Stull 2011), not the thermometer. +1&nbsp;°C in dry air can still be snow."),
        ("The ground", "Frozen, snow-covered, slushy or muddy. From the last day's rain and melt, and thaw during the day."),
        ("Wind at child height", "Preschoolers are a metre tall, not ten. The wind is scaled to their height."),
        ("Only the hours that matter", "Only the hours the kids are outside count: 9–11 and 14–16 unless you change them."),
        ("Three forecasts", "SMHI, Yr and Open-Meteo are blended. The source that has been most right where you live counts most."),
        ("Your spot", "The forecast is for your exact location, and distant weather stations are weighed against a model for your point."),
    ],

    bayes_kicker="How it learns", bayes_title="Bayesian at heart",
    bayes_lead="Bylta starts from reasonable assumptions, updates them with your feedback and SMHI's measurements, and chooses clothes by weighing all the uncertainty that remains. Nothing is a black box: the app's Model screen draws every probability distribution.",
    learned=[
        ("How warm each child runs.", "Every 🥶 😊 🥵 shifts and narrows the estimate. Teachers' answers weigh most, the kids' least."),
        ("Siblings learn from each other.", "A shared family effect means a new child starts from what the others have taught the app."),
        ("The limits of each outfit.", "“Lined rain gear works down to 0&nbsp;°C” is a starting guess that feedback moves."),
        ("Getting wet.", "How often your child actually gets wet when the weather says 30&nbsp;%. The sandpit counts."),
        ("Which forecast to trust.", "Each source's error against SMHI's measurements, as a distribution that updates every day."),
    ],
    model_alt="Bylta's Model screen: probability distributions for how warm two children run, compared with the starting guess.",

    priv_kicker="Privacy", priv_title="Your kids' data stays with you",
    priv_lead="No accounts, no analytics, no tracking. The kids' names and all feedback live on your phone.",
    privacy_cards=[
        ("On your phone", "Kids, settings and feedback are stored locally in the app. Nothing is sent to us. We have no server."),
        ("Only coordinates to the weather", "To fetch the forecast, your location (rounded) goes to SMHI, MET Norway and Open-Meteo. No names, no kids."),
        ("The family via your iCloud", "If you share with the other parent, it goes through your own iCloud. Apple stores it; we can't see it."),
    ],

    get_kicker="Coming to iPhone", get_title="Want to try Bylta this winter?",
    get_lead="Bylta is for iPhone (iOS 17 and later) and on its way to the App Store. Email us and we'll let you know when you can try it.",
    get_cta="Email hej@bylta.app", mail_subject="I%27d%20like%20to%20try%20Bylta",
    help="Help", support="Support and FAQ", support_href="support.html",
    privacy="Privacy", privacy_link="Privacy policy", privacy_short="Privacy in short", privacy_href="privacy.html",
    made_by="Made in Sweden by Christoffer Mattsson Langseth.",
    weather_credit="Weather data: SMHI (CC BY 4.0), MET Norway (CC BY 4.0), Open-Meteo (CC BY 4.0).",

    privacy_page=("Privacy – Bylta", "How Bylta handles your and your children's data: everything stays on the phone, and only coordinates go to the weather services.", """
<p class="kicker">Privacy</p>
<h1>Privacy policy</h1>
<p>Bylta is built so that information about you and your children stays with you. There are no accounts, no analytics, no ads and no tracking, in the app or on this website. We (the developer) run no server that receives your data.</p>

<h2>What is stored on your phone</h2>
<p>The children's names, ages and settings, outdoor times, the preschool's location, your feedback (“too cold”, “just right” and so on, with notes) and each day's weather snapshot are stored locally in the app. The widgets and the lock-screen morning view read the same data on the phone; nothing goes through a server to show them.</p>

<h2>Location and weather</h2>
<p>To fetch the forecast, the app uses your phone's location (if you allow it) or the saved preschool location. The coordinates, rounded to four decimals, are sent to:</p>
<ul>
<li><strong>SMHI</strong> (opendata.smhi.se): forecast and weather-station observations.</li>
<li><strong>MET Norway / Yr</strong> (api.met.no): forecast. The app identifies itself as Bylta, as MET requires; nothing that identifies you is sent.</li>
<li><strong>Open-Meteo</strong> (open-meteo.com): forecast and the last day's weather at your location.</li>
</ul>
<p>No names, children or feedback are sent to the weather services, only coordinates. Like any web server, they may log requests. To show the place name (e.g. “Södermalm”), the app uses Apple's geocoding in iOS.</p>

<h2>Sharing with the other parent (optional)</h2>
<p>If you share the family, children, settings and feedback sync through your own iCloud (Apple's CloudKit), shared only with the people you invite. Apple stores the data under Apple's privacy policy; we can't read it. You can stop sharing or leave the family at any time in the app's settings.</p>

<h2>Children</h2>
<p>Bylta is used by parents. The app doesn't collect data from children and sends no information about children anywhere outside the phone and, if you choose so, your iCloud.</p>

<h2>Deleting</h2>
<p>Remove a child in the app's settings, or delete the app, and the data is gone from the phone. Shared family data is removed from iCloud when the person who owns the share stops sharing.</p>

<h2>This website</h2>
<p>bylta.app is a static website on GitHub Pages. It sets no cookies and has no analytics. Your choice of light or dark theme is stored only in your browser. As the host, GitHub may log requests like any web server.</p>

<h2>Questions</h2>
<p>Email <a href="mailto:hej@bylta.app">hej@bylta.app</a>.</p>
<p><em>Last updated: 30 November 2026.</em></p>
"""),

    support_page=("Support – Bylta", "Help with Bylta: location, weather sources, feedback, sharing with the other parent, widgets and contact.", """
<p class="kicker">Support</p>
<h1>Help and FAQ</h1>
<p>Something not right, or an idea? Email <a href="mailto:hej@bylta.app">hej@bylta.app</a>. It helps to say what the weather was and what Bylta suggested.</p>

<h2>Bylta suggested the wrong clothes</h2>
<p>Tap <strong>How was it?</strong> on the child's card after pickup and choose 🥶, 😊, 🥵 or 💧. Each answer moves the app's estimate of how warm that child runs. Teachers' and the kids' own answers count too. Under Settings → The model you can see what the app has learned.</p>

<h2>There's been snow on the ground for a week, but Bylta doesn't seem to know</h2>
<p>SMHI's measurements only go back one day. Set <strong>Snow on the ground: Yes</strong> under Settings → The yard.</p>

<h2>Which location is used?</h2>
<p>Under Settings → Location, choose <strong>My location</strong> (the phone's position, otherwise the preschool) or <strong>The preschool</strong> (always the saved place). It also shows which location is in use right now.</p>

<h2>Where does the weather come from?</h2>
<p>From SMHI, Yr (MET Norway) and Open-Meteo, blended hour by hour. Under Settings → Weather sources you can see how well each source has matched where you live.</p>

<h2>Sharing with the other parent</h2>
<p>Settings → Family → <strong>Share with another parent</strong> sends an iCloud invitation. When the other parent opens the link on their iPhone (with Bylta installed), you share children, settings and feedback. Both of you need to be signed in to iCloud.</p>

<h2>Widgets and the morning view</h2>
<p>Add the Bylta widget by long-pressing your home or lock screen and tapping <strong>+</strong>. The morning view (lock screen and Dynamic Island) starts when you open the app between 05:00 and 09:30 and disappears at drop-off. Turn it off under Settings → Widgets.</p>

<h2>Contact</h2>
<p><a href="mailto:hej@bylta.app">hej@bylta.app</a></p>
"""),
)
