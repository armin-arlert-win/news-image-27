"""Real stories for news-image edisi 27 November 2026.

Data scouted and verified on 28 Nov 2026 (WIB): 37 stories from the
27 Nov evening scout plus 13 verified late-UTC additions (Hormuz,
Pacific Archer, Bundestag, Mackenzie, Malinin, Bill 21, Norse
Atlantic, Bogor, Amazon strikes, Taiz, Hong Kong ferry, Obado,
England cricket). 49 stories in total; the layout solver shows
about 37 of them (3 leads + 10 cards + ~24 ALSO).

Every story was first reported on Friday 27 November 2026. Older
news lives in DATE_CHECK. Region names feed the masthead chips;
counts are computed by draw.py, never typed by hand.

Fields per story:
  n, region, place, headline, detail, source, lon, lat, scene,
  banner, banner_sub, caption, why (leads only), stat (6 stories),
  badge (CONFIRMED / OFFICIAL / REPORTED / CLAIM), field
"""

DAY_NAME = "Friday 27 November 2026"
DAY_SHORT = "FRI 27 NOV 2026"
DEK = ("Gaza: Hamas chief's son survives a dawn strike \u00b7 "
       "600,000+ still dark on Black Friday \u00b7 "
       "M\u00e1rquez quits at the top")

STORIES = [
    # ---------------- 3 leads ----------------
    dict(n=1, region="MIDDLE EAST", place="GAZA CITY",
         headline="3 KILLED AS HAMAS CHIEF'S SON HIT",
         detail=("Hamas says Izzeldeen al-Hayya survived a dawn strike "
                 "in Rimal. 3 killed in Gaza City."),
         source="Al Jazeera live blog \u00b7 Reuters",
         lon=34.47, lat=31.50, scene="gaza",
         banner="HAMAS: SON SURVIVES",
         banner_sub="Dawn strike \u00b7 Rimal, Gaza City",
         caption="Al Jazeera live blog \u00b7 Reuters",
         why=("Fourth straight night of strikes under the year-old "
              "ceasefire; Katz vows to move 1m south."),
         badge="REPORTED", field="conflict"),
    dict(n=2, region="N. AMERICA", place="US EAST COAST",
         headline="600,000 STILL DARK ON BLACK FRIDAY",
         detail=("Nor'easter leaves 600,000+ in the dark Friday morning; "
                 "100th Macy's parade moves to Saturday."),
         source="AP \u00b7 NPR \u00b7 Reuters",
         lon=-74.0, lat=40.0, scene="storm",
         banner="100TH PARADE SAT 28",
         banner_sub="Nor'easter \u00b7 US East Coast",
         caption="AP \u00b7 NPR \u00b7 Reuters",
         why=("81.5m travel for the holiday; 400+ flights axed Thursday "
              "as Black Friday opens in the dark."),
         stat=("600,000+", "without power Fri morning"),
         badge="CONFIRMED", field="weather"),
    dict(n=3, region="EUROPE", place="VALENCIA, SPAIN",
         headline="M\u00c1RQUEZ QUITS AT THE TOP",
         detail=("Eight-time MotoGP champion Marc M\u00e1rquez, 33, retires "
                 "in Valencia; last race is Sunday's GP."),
         source="MotoGP.com \u00b7 Autosport \u00b7 Reuters",
         lon=-0.38, lat=39.47, scene="marquez",
         banner="8 TITLES",
         banner_sub="Final race \u00b7 Valencia, Sunday",
         caption="MotoGP.com \u00b7 Autosport \u00b7 Reuters",
         why=("The defending champion leaves at the peak, not beaten "
              "\u2014 shoulder and double-vision injuries."),
         stat=("8", "world titles, M\u00e1rquez"),
         badge="CONFIRMED", field="sport"),
    # ---------------- 10 drawn cards (4-13) ----------------
    dict(n=4, region="MIDDLE EAST", place="STRAIT OF HORMUZ",
         headline="IRGC: TANKER HITS MINE IN HORMUZ",
         detail=("IRGC says a tanker hit a mine and blew up north of "
                 "Ghanam Island."),
         source="Sepah News",
         lon=56.5, lat=26.5, scene="tanker",
         banner="IRAN CLAIMS",
         banner_sub="Unverified \u00b7 no ship named",
         caption="Sepah News \u00b7 IANS \u00b7 Fars",
         badge="CLAIM", field="energy"),
    dict(n=5, region="MIDDLE EAST", place="GULF OF OMAN",
         headline="US DISABLES BLOCKADE RUNNER",
         detail=("CENTCOM: US aircraft disabled the Pacific Archer; "
                 "crew unharmed."),
         source="CENTCOM",
         lon=58.5, lat=24.0, scene="ship",
         banner="6TH SHIP DOWN",
         banner_sub="Gulf of Oman \u00b7 Thursday",
         caption="CENTCOM \u00b7 AP \u00b7 Reuters",
         badge="OFFICIAL", field="defence"),
    dict(n=6, region="EUROPE", place="BERLIN",
         headline="GERMANY PASSES \u20ac556BN BUDGET",
         detail=("Bundestag passes record \u20ac556bn 2027 budget by "
                 "317 votes to 260."),
         source="Reuters \u00b7 dpa",
         lon=13.40, lat=52.52, scene="parliament",
         banner="\u20ac556BN",
         banner_sub="317\u2013260 \u00b7 record budget",
         caption="Reuters \u00b7 dpa",
         stat=("\u20ac556BN", "record 2027 budget"),
         badge="CONFIRMED", field="economy"),
    dict(n=7, region="AFRICA", place="MOMBASA, KENYA",
         headline="CULT LEADER GUILTY OVER 123 DEATHS",
         detail=("Mackenzie guilty over 123 followers starved to death "
                 "in Shakahola."),
         source="Reuters",
         lon=39.66, lat=-4.05, scene="scales",
         banner="123 DEAD",
         banner_sub="Shakahola \u00b7 Mombasa court",
         caption="Reuters \u00b7 BBC \u00b7 AP",
         badge="CONFIRMED", field="law"),
    dict(n=8, region="EAST ASIA", place="TOKYO",
         headline="MALININ SETS WORLD RECORD 114.81",
         detail=("Malinin's 114.81 tops Chen's short-program record "
                 "in Tokyo."),
         source="Reuters \u00b7 AP",
         lon=139.69, lat=35.68, scene="skater",
         banner="114.81",
         banner_sub="NHK Trophy \u00b7 Tokyo",
         caption="Reuters \u00b7 AP",
         badge="CONFIRMED", field="sport"),
    dict(n=9, region="N. AMERICA", place="OTTAWA",
         headline="CANADA COURT UPHOLDS BILL 21",
         detail=("Court upholds Quebec's symbols ban under the "
                 "override clause."),
         source="WSJ",
         lon=-75.70, lat=45.42, scene="court",
         banner="BILL 21 STANDS",
         banner_sub="Mostly upheld \u00b7 520-page ruling",
         caption="WSJ \u00b7 SCC \u00b7 Reuters",
         badge="CONFIRMED", field="law"),
    dict(n=10, region="EUROPE", place="OSLO",
         headline="NORSE ATLANTIC FILES BANKRUPT",
         detail=("Norse Atlantic bankrupt, cancels all flights as fuel "
                 "costs soar."),
         source="Reuters",
         lon=10.75, lat=59.91, scene="airport",
         banner="ALL FLIGHTS AXED",
         banner_sub="Norwegian unit \u00b7 Friday",
         caption="Reuters \u00b7 company statement",
         badge="OFFICIAL", field="aviation"),
    dict(n=11, region="EUROPE", place="BRUSSELS",
         headline="EU SUMMIT FAILS ON \u20ac49BN UKRAINE LOAN",
         detail=("EU fails to agree \u20ac45bn Ukraine loan; leaders retry "
                 "on 17\u201318 Dec."),
         source="AP \u00b7 Reuters",
         lon=4.35, lat=50.85, scene="flags",
         banner="$49BN",
         banner_sub="24 of 27 backed it \u00b7 3 said no",
         caption="AP \u00b7 Reuters",
         stat=("$49BN", "Ukraine loan, EU fails"),
         badge="CONFIRMED", field="politics"),
    dict(n=12, region="OCEANIA", place="WELLINGTON",
         headline="NZ ELECTION ENDS IN DEADLOCK",
         detail=("Luxon coalition takes 65 of 130 seats, one short of "
                 "a majority."),
         source="AP \u00b7 WSJ",
         lon=174.78, lat=-41.29, scene="ballot",
         banner="65 / 130",
         banner_sub="One short of a majority",
         caption="AP \u00b7 WSJ",
         stat=("65", "seats, Luxon coalition"),
         badge="CONFIRMED", field="elections"),
    dict(n=13, region="S & SE ASIA", place="HANOI",
         headline="CPTPP OPENS TALKS WITH UAE, RI, PH",
         detail=("Bloc opens accession talks with UAE, Indonesia, "
                 "Philippines."),
         source="Reuters \u00b7 gov.uk",
         lon=105.85, lat=21.03, scene="globe",
         banner="3 NEW TALKS",
         banner_sub="Hanoi \u00b7 11th commission",
         caption="Reuters \u00b7 gov.uk",
         badge="CONFIRMED", field="trade"),
    # ---------------- ALSO (14+) ----------------
    dict(n=14, region="MIDDLE EAST", place="BAGHDAD",
         headline="",
         detail=("Trump backs Iraq's PM to assert state control and halt "
                 "oil smuggling."),
         source="Reuters", lon=44.36, lat=33.31, scene=None,
         badge="REPORTED", field="politics"),
    dict(n=15, region="MIDDLE EAST", place="ANKARA",
         headline="",
         detail=("Erdogan completes ratification of the Mecca defence "
                 "pact; Islamabad hosts talks."),
         source="Reuters \u00b7 AP", lon=32.85, lat=39.93, scene=None,
         badge="CONFIRMED", field="defence"),
    dict(n=16, region="N. AMERICA", place="WASHINGTON",
         headline="",
         detail=("Hackers breach Cloud One, the US Air Force's main cloud "
                 "platform."),
         source="Reuters", lon=-77.04, lat=38.91, scene=None,
         badge="REPORTED", field="cyber"),
    dict(n=17, region="EUROPE", place="KYIV",
         headline="",
         detail=("Zelenskyy calls it \u2018odd\u2019 that Trump calls Putin "
                 "\u2018my friend\u2019."),
         source="AP \u00b7 BBC", lon=30.52, lat=50.45, scene=None,
         badge="CONFIRMED", field="diplomacy"),
    dict(n=18, region="N. AMERICA", place="NEW YORK",
         headline="",
         detail=("Adobe sees $12.9bn online today; NRF counts 183m "
                 "shoppers."),
         source="AP", lon=-74.01, lat=40.71, scene=None,
         stat=("$12.9BN", "Black Friday online sales"),
         badge="REPORTED", field="consumer"),
    dict(n=19, region="EUROPE", place="PARIS",
         headline="",
         detail=("Depardieu ordered to stand trial over rape "
                 "allegations."),
         source="AP", lon=2.35, lat=48.86, scene=None,
         badge="REPORTED", field="law"),
    dict(n=20, region="EAST ASIA", place="SEOUL",
         headline="",
         detail=("South Korea returns 6 North Korean fishermen; one "
                 "chooses to stay."),
         source="Reuters \u00b7 Al Jazeera", lon=126.98, lat=37.57,
         scene=None, badge="CONFIRMED", field="diplomacy"),
    dict(n=21, region="S & SE ASIA", place="BOGOR",
         headline="",
         detail=("Indonesia calls off the search for 14 miners missing "
                 "in a flooded Bogor gold mine."),
         source="AFP", lon=106.80, lat=-6.60, scene=None,
         badge="REPORTED", field="disaster"),
    dict(n=22, region="LATIN AMERICA", place="S\u00c3O PAULO",
         headline="",
         detail=("Amazon workers strike in 20+ countries on Black "
                 "Friday; 11 German sites out."),
         source="UNI Global Union", lon=-46.63, lat=-23.55, scene=None,
         badge="REPORTED", field="labour"),
    dict(n=23, region="MIDDLE EAST", place="TAIZ, YEMEN",
         headline="",
         detail=("Houthis say a strike in Taiz killed 11, mostly "
                 "children; Riyadh blamed, unverified."),
         source="AP \u00b7 Al Jazeera", lon=44.01, lat=13.58, scene=None,
         badge="CLAIM", field="conflict"),
    dict(n=24, region="EAST ASIA", place="HONG KONG",
         headline="",
         detail=("Hong Kong ferry hits a floating dock; 22 hurt, "
                 "4 seriously."),
         source="SCMP \u00b7 RTHK", lon=114.17, lat=22.32, scene=None,
         badge="REPORTED", field="transport"),
    dict(n=25, region="AFRICA", place="NAIROBI",
         headline="",
         detail=("Ex-Kenya governor Obado jailed 25 years over the 2018 "
                 "murder of Sharon Otieno."),
         source="BBC \u00b7 Reuters", lon=36.82, lat=-1.29, scene=None,
         badge="CONFIRMED", field="law"),
    dict(n=26, region="OCEANIA", place="BRISBANE",
         headline="",
         detail=("Overton's 5-12 bowls Australia out for 108 as England "
                 "take a 2-1 T20 lead."),
         source="Reuters \u00b7 ESPNcricinfo", lon=153.03, lat=-27.47,
         scene=None, badge="CONFIRMED", field="sport"),
    dict(n=27, region="AFRICA", place="NIAMEY, NIGER",
         headline="",
         detail=("Militants kill 13 soldiers at a National Guard post "
                 "in Sanam."),
         source="Reuters", lon=2.11, lat=13.51, scene=None,
         badge="REPORTED", field="conflict"),
    dict(n=28, region="AFRICA", place="JOS, NIGERIA",
         headline="",
         detail=("Gunmen kill 17 villagers in Tafigana, Plateau state."),
         source="Reuters", lon=8.89, lat=9.93, scene=None,
         badge="REPORTED", field="conflict"),
    dict(n=29, region="AFRICA", place="CANARY ISLANDS",
         headline="",
         detail=("8+ migrants dead as a boat carrying ~100 is rescued "
                 "near the Canary Islands."),
         source="Reuters", lon=-15.60, lat=28.30, scene=None,
         badge="REPORTED", field="migration"),
    dict(n=30, region="AFRICA", place="KHARTOUM",
         headline="",
         detail=("UN warns hunger will worsen in 16 hotspots to May; "
                 "Sudan at famine risk."),
         source="AP", lon=32.53, lat=15.60, scene=None,
         badge="REPORTED", field="humanitarian"),
    dict(n=31, region="EAST ASIA", place="BEIJING",
         headline="",
         detail=("China's industrial profits grow at the fastest pace in "
                 "five months."),
         source="Reuters", lon=116.41, lat=39.90, scene=None,
         badge="REPORTED", field="economy"),
    dict(n=32, region="SOUTH ASIA", place="DHAKA",
         headline="",
         detail=("Fashion brands shift $254m of orders from Bangladesh "
                 "to India and others."),
         source="Reuters", lon=90.41, lat=23.81, scene=None,
         badge="REPORTED", field="trade"),
    dict(n=33, region="EAST ASIA", place="NANNING",
         headline="",
         detail=("Ex-Guangxi chief Lan Tianli gets a suspended death "
                 "sentence for bribes."),
         source="Xinhua \u00b7 Reuters", lon=108.33, lat=22.84,
         scene=None, badge="REPORTED", field="law"),
    dict(n=34, region="N. AMERICA", place="PUGET SOUND",
         headline="",
         detail=("Drones and a scat-sniffing dog check the health of 76 "
                 "endangered orcas."),
         source="AP", lon=-122.33, lat=47.60, scene=None,
         badge="REPORTED", field="science"),
    dict(n=35, region="N. AMERICA", place="LOS ANGELES",
         headline="",
         detail=("Google threatens to cut school search access; LA blocks "
                 "AI features."),
         source="AP", lon=-118.24, lat=34.05, scene=None,
         badge="REPORTED", field="tech"),
    dict(n=36, region="EUROPE", place="LONDON",
         headline="",
         detail=("UK's DWP takes benefits services offline after a cyber "
                 "incident."),
         source="DWP", lon=-0.13, lat=51.51, scene=None,
         badge="REPORTED", field="cyber"),
    dict(n=37, region="MIDDLE EAST", place="LONDON",
         headline="",
         detail=("Brent rises to $97.30 as Gulf supply fears grow after "
                 "the Hormuz attacks."),
         source="Reuters", lon=-0.13, lat=51.51, scene=None,
         badge="REPORTED", field="energy"),
    dict(n=38, region="EUROPE", place="MADRID",
         headline="",
         detail=("Spain's snap election on Sunday: the issues driving a "
                 "vote that matters for Europe."),
         source="AP", lon=-3.70, lat=40.42, scene=None,
         badge="REPORTED", field="elections"),
    dict(n=39, region="MIDDLE EAST", place="DOHA",
         headline="",
         detail=("Ferrari tension and Verstappen\u2013Russell rivalry "
                 "colour F1's Qatar return."),
         source="AP", lon=51.53, lat=25.29, scene=None,
         badge="REPORTED", field="sport"),
    dict(n=40, region="N. AMERICA", place="WASHINGTON",
         headline="",
         detail=("Strobe Talbott, Clinton-era diplomat, dies aged 80."),
         source="Washington Post", lon=-77.04, lat=38.91, scene=None,
         badge="REPORTED", field="culture"),
    dict(n=41, region="N. AMERICA", place="WASHINGTON",
         headline="",
         detail=("Republicans rethink tariffs, opening a lane for "
                 "Democrats to challenge Trump."),
         source="AP", lon=-77.04, lat=38.91, scene=None,
         badge="REPORTED", field="politics"),
    dict(n=42, region="OCEANIA", place="CANBERRA",
         headline="",
         detail=("Australia's Wong admits sanctions enforcement must "
                 "improve after audit."),
         source="AAP \u00b7 SMH", lon=149.13, lat=-35.28, scene=None,
         badge="REPORTED", field="politics"),
    dict(n=43, region="N. AMERICA", place="SANTA FE",
         headline="",
         detail=("Pregnant inmate escapes in New Mexico by stealing a "
                 "prison transport van."),
         source="AP", lon=-105.94, lat=35.69, scene=None,
         badge="REPORTED", field="law"),
    dict(n=44, region="N. AMERICA", place="DES MOINES",
         headline="",
         detail=("Iowa blast test results expected from Friday, EPA "
                 "says."),
         source="AP", lon=-93.62, lat=41.59, scene=None,
         badge="REPORTED", field="environment"),
    dict(n=45, region="EAST ASIA", place="TOKYO",
         headline="",
         detail=("Asian shares mostly rise ahead of Wall Street's "
                 "reopening."),
         source="AP", lon=139.69, lat=35.68, scene=None,
         badge="REPORTED", field="markets"),
    dict(n=46, region="N. AMERICA", place="NEW YORK",
         headline="",
         detail=("Wall Street futures jump in a half-day Black Friday "
                 "session."),
         source="Reuters", lon=-74.01, lat=40.71, scene=None,
         badge="REPORTED", field="markets"),
    dict(n=47, region="EAST ASIA", place="SHANGHAI",
         headline="",
         detail=("China stocks post their biggest daily rise in about "
                 "two years."),
         source="Reuters", lon=121.47, lat=31.23, scene=None,
         badge="REPORTED", field="markets"),
    dict(n=48, region="N. AMERICA", place="BOSTON",
         headline="",
         detail=("Hawks visit Celtics in an NBA Cup group game on "
                 "Friday."),
         source="AP", lon=-71.06, lat=42.36, scene=None,
         badge="REPORTED", field="sport"),
    dict(n=49, region="N. AMERICA", place="SAN FRANCISCO",
         headline="",
         detail=("King Tides batter the Bay Area with powerful surf."),
         source="NPR", lon=-122.42, lat=37.77, scene=None,
         badge="REPORTED", field="weather"),
]

# Timeline markers (time, label <=16 chars), reaching the evening.
TIMELINE = [
    ("01:00", "NZ FINAL COUNT"),
    ("~01:30", "GAZA: 3 KILLED"),
    ("06:09", "EU SPLIT"),
    ("09:25", "CPTPP TALKS OPEN"),
    ("11:22", "ZELENSKYY TO BBC"),
    ("12:55", "M\u00c1RQUEZ RETIRES"),
    ("13:30", "600,000+ DARK"),
    ("~16:00", "HORMUZ CLAIM"),
    ("18:15", "SHIP DISABLED"),
]

# Items left out because they are other days' news (item, date).
DATE_CHECK = [
    ("Gaza: 19 killed in 48h; total 74,772", "26 Nov"),
    ("Kuwait: drone kills 2 Italians; Iran denies", "26 Nov"),
    ("Kyiv: 113 drones + missiles, 7 hurt", "26 Nov"),
    ("Odesa: 2 grain ships hit", "26 Nov"),
    ("Jazan: Houthis hit Aramco refinery", "26 Nov"),
    ("Nvidia halts AI server shipments", "26 Nov"),
    ("UK net migration 77,000", "26 Nov"),
    ("Ebola: 12,021 cases", "26 Nov"),
    ("NFL Thanksgiving games", "26 Nov"),
    ("Kim vows bigger arsenal (KCNA)", "26 Nov"),
    ("Guinea-Bissau vote delayed to 2028", "26 Nov"),
    ("Serbia sets vote for 27 Dec", "26 Nov"),
    ("ICE arrests Boston winner", "24\u201325 Nov"),
    ("FCC approves 1m SpaceX satellites", "25 Nov"),
    ("US approves $622m F-16 sale", "25 Nov"),
    ("Musk pledges $18bn SpaceX shares", "25 Nov"),
    ("Mariana Trench study published", "22 Nov"),
    ("US tariffs on 14 partners", "25 Nov"),
    ("Gaza: strike on Hamas security chief", "25 Nov"),
    ("Ras Tanura refinery claim", "25 Nov"),
    ("Democrats lock House, 259 seats", "24 Nov"),
    ("CIA systems breached", "24 Nov"),
    ("Smolensk: Ukraine hits space site", "21 Nov"),
    ("Libya: sea drone hits corvette", "22 Nov"),
]

NOT_YET = [
    "Macy's parade (Sat 28 Nov)",
    "Spain vote (Sun 29 Nov)",
    "Qatar GP (weekend)",
    "Valencia GP (Sun 30 Nov)",
    "Next EU summit (17\u201318 Dec)",
]
