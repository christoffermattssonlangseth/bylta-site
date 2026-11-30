# Svensk text för bylta.app. Ändra här och kör: python3 tools/build.py
T = dict(
    lang="sv", other_lang="en", other_lang_name="English", home="./", alt_home="en/",
    canonical="https://bylta.app/",
    skip="Hoppa till innehållet", nav_label="Huvudmeny", theme="Byt ljust/mörkt tema",
    nav_try="Testa", nav_features="Funktioner", nav_bayes="Så lär den sig", nav_get="Snart på iPhone",
    title="Bylta: vad ska barnen ha på sig idag?",
    desc="Bylta säger vad förskolebarnen ska ha på sig varje dag: vinteroverall eller galonkläder, lager, vantar och packlista. Byggd på SMHI, Yr och hur just dina barn brukar frysa.",
    pill_b="Nytt", pill="Bayesiansk modell som lär känna varje barn",
    h1='Galonbyxor eller <span class="snow">vinter</span><span class="rain">overall?</span><br>Bylta vet.',
    lead="Bylta säger vad förskolebarnen ska ha på sig, varje morgon. Ytterkläder, lager, vantar och vad som ska ligga i väskan. Byggd för gråzonen runt noll grader, där väderappar ger upp.",
    cta1="Snart på iPhone", cta1_small="Få besked när den släpps",
    cta2="Testa modellen", cta2_small="Dra i reglagen här nedanför",
    hero_meta=["SMHI + Yr + Open-Meteo", "Lär känna dina barn", "Ingen inloggning", "Data stannar hos dig"],
    shot="sv", shot_alt="Bylta på iPhone: ett kort per barn med ytterkläder, lager, tillbehör och packlista.",
    float_a="🌧️ Slask efter lunch: <b>+1&nbsp;°C</b> och 4&nbsp;mm regn i går",
    float_b="🎒 Packa även: <b>vinteroverall</b>",
    works_label="Bygger på", works=["SMHI", "Yr / MET Norway", "Open-Meteo", "iCloud", "Widgets", "Live Activity"],

    story_kicker="07:15-problemet", story_title="Plus en grad. Snö i går. Byxor i hallen.",
    story_lead="Väderappar säger hur många grader det är. Bylta säger vad barnen ska ha på sig.",
    story=[
        ("06:45", "Prognosen säger ”snöblandat, kanske”. Är det blötsnö som smälter in i overallen, eller torr snö som bara studsar av?"),
        ("07:15", "Fodrade galonbyxor eller vinteroverall? Ett fel val betyder blöt overall vid tio, eller en frusen fyraåring vid hämtning."),
        ("16:30", "”Hur var dagen?” Ett tryck. Bylta lär sig att just ditt barn fryser lätt, och väljer varmare nästa gång."),
    ],

    try_kicker="Testa", try_title="Dra i vädret och se vad Bylta väljer",
    try_lead="Det här är en förenklad version av appens riktiga beslutsmodell, direkt i webbläsaren. Staplarna visar sannolikheten att varje plagg är det bästa valet, med all osäkerhet invägd.",
    c_temp="Temperatur", c_rain="Risk för nederbörd", c_wind="Vind", c_calm="Stilla", c_gale="Hårt",
    c_child="Barnet", c_cold="Fryser lätt", c_warm="Går varmt",
    try_child="Ditt barn idag", try_posterior="Sannolikhet att vara bästa valet",
    try_note="I appen räknar Bylta dessutom med markläget (slask, lera, frost), timme för timme under utetiderna, och vad den har lärt sig om just dina barn.",

    feat_kicker="Funktioner", feat_title="Allt som avgörs i hallen, avgjort kvällen innan",
    features=[
        ("🧒", "Ett kort per barn", "Ytterkläder överst, sedan lager, mössa, vantar och skor, och sist packlistan. Två syskon kan få olika kläder samma dag.", "wide",
         '<div class="chips"><span class="chip">🐑 Underställ i ull</span><span class="chip">🧶 Fleece</span><span class="chip">🧤 Fodrade vantar</span><span class="chip">👢 Fodrade stövlar</span></div>'),
        ("🔁", "Byt efter lunch", "Frost på morgonen och slask efter lunch? Bylta säger: overall på förmiddagen, galonkläder i väskan till eftermiddagen.", "wide", ""),
        ("💬", "Varför?", "Varje rekommendation har en förklaring: ”Räkna med slask efter lunch (+1&nbsp;°C): 4&nbsp;mm regn senaste dygnet.”", "", ""),
        ("🎒", "Packlistan", "Extra vantar, ullstrumpor, torrt ombyte, och ”packa det andra setet” de dagar vädret kan gå åt båda hållen.", "", ""),
        ("🌙", "Imorgon", "Se morgondagen på kvällen och lägg fram kläderna innan läggdags.", "", ""),
        ("📱", "Widgets och morgonvy", "Barnens kläder på hem- och låsskärmen, och i Dynamic Island från frukost till lämning.", "dark wide",
         '<div class="lock"><div class="row"><span class="tile rain">☂️</span><span><span class="who">Alva</span><br>Fodrade galonkläder</span></div><div class="row"><span class="tile snow">❄️</span><span><span class="who">Ville</span><br>Vinteroverall</span></div></div>'),
        ("👨‍👩‍👧", "Hela familjen", "Bjud in den andra föräldern via iCloud. Samma barn, samma inställningar, och båda kan svara på ”Hur blev det?”. Pedagogernas och barnens svar räknas också.", "wide", ""),
        ("🌸", "Året runt", "Vinteroverall i januari, skaljacka i april, solhatt och solkräm i juli. Varmt sommarregn? Lätta kläder, galon i väskan.", "", ""),
        ("⏰", "Era utetider", "Ändra när barnen är ute, så räknas bara de timmarna. Prognosen kan gälla din plats eller förskolans.", "", ""),
        ("🇸🇪", "Byggd för svensk förskola", "Fodrade galonbyxor, sandlådor, utevistelse 9–11 och 14–16. På svenska, med engelska som alternativ.", "", ""),
    ],

    sig_kicker="Smartare än en termometer", sig_title="Den svåra zonen runt noll",
    sig_lead="Plus en grad kan vara snö, regn eller slask. Bylta tittar på det som faktiskt avgör.",
    signals=[
        ("Våttemperatur", "Snö eller regn avgörs av våttemperaturen (Stull 2011), inte av termometern. +1&nbsp;°C i torr luft kan fortfarande vara snö."),
        ("Markläget", "Frusen, snötäckt, slaskig eller lerig. Från senaste dygnets regn och smältning, och tö under dagen."),
        ("Vind i barnhöjd", "Förskolebarn är en meter långa, inte tio. Vinden räknas om till deras höjd."),
        ("Bara utetiderna", "Bara timmarna barnen är ute räknas: 9–11 och 14–16 om du inte ändrar."),
        ("Tre prognoser", "SMHI, Yr och Open-Meteo vägs ihop. Källan som stämt bäst där du bor väger tyngst."),
        ("Er plats", "Prognosen gäller er exakta plats, och mätstationer långt bort vägs ned mot en modell för just er punkt."),
    ],

    bayes_kicker="Så lär den sig", bayes_title="Bayesiansk i grunden",
    bayes_lead="Bylta börjar med rimliga antaganden, uppdaterar dem med er feedback och SMHI:s mätningar, och väljer kläder genom att väga in all osäkerhet som finns kvar. Inget är en svart låda: appens Modell-skärm ritar varje sannolikhetsfördelning.",
    learned=[
        ("Hur varmt varje barn går.", "Varje 🥶 😊 🥵 flyttar och smalnar av uppskattningen. Pedagogers svar väger mest, barnens minst."),
        ("Syskon lär av varandra.", "En gemensam familjeeffekt gör att ett nytt barn börjar med det de andra har lärt appen."),
        ("Klädernas gränser.", "”Fodrade galon räcker till 0&nbsp;°C” är en startgissning som feedback flyttar."),
        ("Att bli blöt.", "Hur ofta just ditt barn blir blött när vädret säger 30&nbsp;%. Sandlådan räknas."),
        ("Vilken prognos att lita på.", "Varje källas fel mot SMHI:s mätningar, som en fördelning som uppdateras varje dag."),
    ],
    model_alt="Modell-skärmen i Bylta: sannolikhetsfördelningar för hur varmt två barn går, jämförda med startgissningen.",

    priv_kicker="Integritet", priv_title="Dina barns data stannar hos dig",
    priv_lead="Inga konton, ingen analys, ingen spårning. Barnens namn och all feedback finns på din telefon.",
    privacy_cards=[
        ("På telefonen", "Barn, inställningar och feedback sparas lokalt i appen. Inget skickas till oss. Vi har ingen server."),
        ("Bara koordinater till vädret", "För att hämta prognosen skickas er position (avrundad) till SMHI, MET Norway och Open-Meteo. Inga namn, inga barn."),
        ("Familjen via din iCloud", "Delar du med den andra föräldern går det via din egen iCloud. Apple lagrar det; vi kan inte se det."),
    ],

    get_kicker="Snart på iPhone", get_title="Vill du testa Bylta i vinter?",
    get_lead="Bylta finns för iPhone (iOS 17 och senare) och är på väg till App Store. Mejla så hör vi av oss när du kan testa.",
    get_cta="Mejla hej@bylta.app", mail_subject="Jag%20vill%20testa%20Bylta",
    help="Hjälp", support="Support och vanliga frågor", support_href="support.html",
    privacy="Integritet", privacy_link="Integritetspolicy", privacy_short="Kort om integritet", privacy_href="integritet.html",
    made_by="Gjord i Sverige av Christoffer Mattsson Langseth.",
    weather_credit="Väderdata: SMHI (CC BY 4.0), MET Norway (CC BY 4.0), Open-Meteo (CC BY 4.0).",

    privacy_page=("Integritet – Bylta", "Hur Bylta hanterar dina och dina barns uppgifter: allt stannar på telefonen, och bara koordinater skickas till vädertjänsterna.", """
<p class="kicker">Integritet</p>
<h1>Integritetspolicy</h1>
<p>Bylta är byggd så att uppgifter om dig och dina barn stannar hos dig. Det finns inga konton, ingen analys, ingen reklam och ingen spårning, varken i appen eller på den här webbplatsen. Vi (utvecklaren) har ingen server som tar emot dina uppgifter.</p>

<h2>Det som sparas på telefonen</h2>
<p>Barnens namn, ålder och inställningar, utetiderna, förskolans plats, er feedback (”för kallt”, ”lagom” osv., med anteckningar) och dagens väderunderlag sparas lokalt i appen. Widgetarna och morgonvyn på låsskärmen läser samma data på telefonen; inget skickas via någon server för att visa dem.</p>

<h2>Plats och väder</h2>
<p>För att hämta prognosen använder appen telefonens position (om du tillåter det) eller förskolans sparade plats. Koordinaterna, avrundade till fyra decimaler, skickas till:</p>
<ul>
<li><strong>SMHI</strong> (opendata.smhi.se): prognos och mätstationernas observationer.</li>
<li><strong>MET Norway / Yr</strong> (api.met.no): prognos. Appen identifierar sig som Bylta, som MET kräver; inget som identifierar dig skickas.</li>
<li><strong>Open-Meteo</strong> (open-meteo.com): prognos och senaste dygnets väder för er plats.</li>
</ul>
<p>Inga namn, barn eller feedback skickas till vädertjänsterna, bara koordinater. Vädertjänsterna kan som alla webbservrar logga förfrågningar. För att visa ortnamnet (t.ex. ”Södermalm”) används Apples geokodning i iOS.</p>

<h2>Dela med den andra föräldern (valfritt)</h2>
<p>Om du delar familjen synkas barn, inställningar och feedback via din egen iCloud (Apples CloudKit), och delas bara med de personer du bjuder in. Apple lagrar uppgifterna enligt Apples integritetspolicy; vi kan inte läsa dem. Du kan sluta dela eller lämna familjen när som helst i appens inställningar.</p>

<h2>Barn</h2>
<p>Bylta används av föräldrar. Appen samlar inte in uppgifter från barn och skickar inga uppgifter om barn någonstans utanför telefonen och, om du väljer det, din iCloud.</p>

<h2>Radera</h2>
<p>Ta bort ett barn i appens inställningar, eller radera appen, så försvinner uppgifterna från telefonen. Delad familjedata tas bort från iCloud när den som äger delningen slutar dela.</p>

<h2>Den här webbplatsen</h2>
<p>bylta.app är en statisk webbplats på GitHub Pages. Den sätter inga kakor och har ingen analys. Ditt val av ljust eller mörkt tema sparas bara i din webbläsare. GitHub kan som värd logga förfrågningar som vilken webbserver som helst.</p>

<h2>Frågor</h2>
<p>Mejla <a href="mailto:hej@bylta.app">hej@bylta.app</a>.</p>
<p><em>Senast uppdaterad: 30 november 2026.</em></p>
"""),

    support_page=("Support – Bylta", "Hjälp med Bylta: plats, väderkällor, feedback, att dela med den andra föräldern, widgets och kontakt.", """
<p class="kicker">Support</p>
<h1>Hjälp och vanliga frågor</h1>
<p>Något som inte stämmer, eller en idé? Mejla <a href="mailto:hej@bylta.app">hej@bylta.app</a>. Berätta gärna vilket väder det var och vad Bylta föreslog.</p>

<h2>Bylta föreslog fel kläder</h2>
<p>Tryck på <strong>Hur blev det?</strong> på barnets kort efter hämtning och välj 🥶, 😊, 🥵 eller 💧. Varje svar flyttar appens uppskattning av hur varmt just det barnet går. Pedagogernas och barnens egna svar räknas också. Under Inställningar → Modellen ser du vad appen har lärt sig.</p>

<h2>Det ligger snö sedan en vecka, men Bylta verkar inte veta det</h2>
<p>SMHI:s mätningar räcker bara ett dygn bakåt. Ställ in <strong>Snö på marken: Ja</strong> under Inställningar → Gården.</p>

<h2>Vilken plats används?</h2>
<p>Under Inställningar → Plats väljer du <strong>Min plats</strong> (telefonens position, annars förskolan) eller <strong>Förskolan</strong> (alltid den sparade platsen). Där ser du också vilken plats som används just nu.</p>

<h2>Varifrån kommer vädret?</h2>
<p>Från SMHI, Yr (MET Norway) och Open-Meteo, som vägs ihop timme för timme. Under Inställningar → Väderkällor ser du hur väl varje källa har stämt där du bor.</p>

<h2>Dela med den andra föräldern</h2>
<p>Inställningar → Familj → <strong>Dela med en annan förälder</strong> skickar en iCloud-inbjudan. När den andra föräldern öppnar länken på sin iPhone (med Bylta installerad) delar ni barn, inställningar och feedback. Båda behöver vara inloggade på iCloud.</p>

<h2>Widgets och morgonvyn</h2>
<p>Lägg till Bylta-widgeten genom att hålla in hem- eller låsskärmen och trycka på <strong>+</strong>. Morgonvyn (låsskärm och Dynamic Island) startar när du öppnar appen mellan 05:00 och 09:30 och försvinner vid lämning. Den kan stängas av under Inställningar → Widgets.</p>

<h2>Kontakt</h2>
<p><a href="mailto:hej@bylta.app">hej@bylta.app</a></p>
"""),
)
