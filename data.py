# Appellation Winery of the Month: all site content lives here.
# Edit this file, then run `python3 build.py` to regenerate every page.
#
# Status values: "confirmed", "pending", "tbd".
# Text may contain HTML entities (&amp;, &middot;). Never use em dashes.
# Yappy chip classes: "yes", "maybe", "pending".
# "slug" ties a month to its row in Supabase public.winery_contacts.

CONFIRMED, PENDING, TBD = "confirmed", "pending", "tbd"


def link(label, url):
    return {"label": label, "url": url}


def prog(title, text, status=CONFIRMED):
    return {"title": title, "status": status, "text": text}


# ---------------------------------------------------------------- HEALDSBURG

HB_NN = prog("Neighbor Night", "Wednesdays, weekly")


def hb_month(month, quarter, winery, slug, yappy, *extra, status=CONFIRMED, website=None, note=None, details=None):
    programs = [prog("Yappy Hour", yappy, PENDING if PENDING_YAPPY_HOST in yappy else CONFIRMED), HB_NN, *extra]
    if note:
        programs.append(prog("Note", note, TBD))
    return {
        "month": month, "quarter": quarter, "winery": winery, "slug": slug,
        "status": status, "programs": programs,
        "details": {"website": website or [], **(details or {})},
    }


PENDING_YAPPY_HOST = "<span class=\"tbd-text\">host pending confirmation</span>"


HB_2027 = [
    hb_month("January", "Q1", "Innumero Wines", "innumero", "January 7",
             prog("Quarterly Wine Dinner", "Q1 Innumero &middot; Thursday, January 28 &middot; Locked"),
             website=[link("innumerowines.com", "https://www.innumerowines.com")],
             note="Smaller production",
             details={
                 "social": "@innumerowines (Instagram)",
                 "friday_wine": "2024 Little Boot Vineyard Pinot Noir &middot; 4 cases, drop-off by 12/30",
                 "btg": "2022 Norstar Pinot Noir &middot; 3 cases at $20/bottle, invoiced separately",
                 "dinner": "Thursday, January 28 &middot; Locked &middot; Four courses:<br>1. 2024 Sauvignon Blanc<br>2. 2024 Bootlegger's Hill and 2025 Lancel Creek Chardonnays, side by side<br>3. 2023 Little Boot and 2024 Bootlegger's Hill Pinot Noirs, side by side<br>4. 2025 Lancel Creek Pinot Noir",
                 "logo": [link("Logo Assets", "https://drive.google.com/drive/folders/1yuIVGTj4ilxUy97SNZmYaiRWcjNOD6PV")],
                 "photos": [link("Marketing Photos", "https://drive.google.com/drive/folders/15RsVfg8DFXzE0R2h1IHSixLWO4hPqECz")],
                 "offer": "Complimentary private tastings onsite at Appellation Healdsburg with proprietors Brian and Sheree Thornsberry. Limited to 8 guests; fees may apply for larger parties. Current releases alongside select library Chardonnay and Pinot Noir from the Russian River Valley, paired with local artisan cheeses, charcuterie and seasonal bites.",
                 "yappy": ("yes", "Yappy Hour: Yes, participating"),
                 "bio": "First fueled by their passion as grand consumers, Brian and Sheree began Innumero Wines on the premise that exceptional wines are made with minimal intervention and as true expressions of the vineyards and varietals they source. Prior to Innumero, Sheree and Brian followed the familiar rhythms of family and corporate life in St. Louis. In 2020 Innumero Wines became a vessel for something deeper: a refocus on reinvention, risk taking, and building. They partnered with winemaker Ashley Herzberg, whose artistry mirrored their own reverence for authenticity, and together began crafting wines that honor the nuances of place, vintage, varietal, and clonal selection. Operating without a traditional estate, Brian and Sheree prefer intimacy over grandeur. They host tastings in homes, know their Allocation List Members by name, and treat every bottle as a bridge between people. They believe that lean can be luminous, and that passion, when poured into the right vessel, becomes irresistible. Under their guidance, Innumero has developed a portfolio of single-vineyard, single-clone, critically acclaimed wines. Their greatest joy as owners is being able to grace the tables of Innumero&rsquo;s Allocation List Members with special bottles that reflect a sense of place, and their passion for quality. Brian and Sheree reside in Santa Rosa, California and have four children: Jack, Madison, Aubrey, and Wilson. Bella, their Golden Retriever, rounds out the family.",
             }),
    hb_month("February", "Q1", "The Setting Wines", "the-setting", "February 4",
             prog("Wine Dinner", "Wednesday, February 10 &middot; Atelier &middot; Locked"),
             website=[link("thesettingwines.com", "https://www.thesettingwines.com")],
             details={
                 "social": "@thesettingwines",
                 "logo": [link("Logo and Photos (Dropbox)", "https://www.dropbox.com/t/KPqRaj87Mz6cp94x")],
                 "photos": [link("Logo and Photos (Dropbox)", "https://www.dropbox.com/t/KPqRaj87Mz6cp94x")],
                 "offer": "Private wine cellar tasting at Folia Kitchen + Bar: five member-exclusive Single Vineyard Designate wines from Napa Valley and Sonoma by winemaker Jesse Katz, paired with seasonal, locally sourced cheese and charcuterie. $125 per person, waived with a 6-bottle purchase or on joining their Society membership.",
                 "yappy": ("yes", "Yappy Hour: Yes, participating"),
                 "bio": "Most wineries begin in a vineyard. This one began in the back of a ballroom.</p><p>Jeff Cova and Noah McMahon met in 2001 in the fundraising business. Jeff went on to build Winspire, a company whose entire purpose is helping nonprofits raise more: trips to Napa, wine experiences, hundreds of other things people will raise a paddle for. Between them they have spent decades at the back of ballrooms, learning what moves a crowd, and why the number keeps climbing long after the bidding stops being about the item.</p><p>People sometimes forget the name on the bottle. They never forget the setting. The music that was playing. The light going down over the hills. Who was sitting across from them. A wedding, a first date, a long table in the middle of a vineyard. That is where the name came from.</p><p>By 2014, they wanted to make a wine worthy of those rooms. At Pigs &amp; Pinot in Healdsburg, the benefit founded by Charlie Palmer, one winemaker walked off with nearly every award at the event. He was in his twenties. They found him afterward. Jesse Katz said yes.</p><p>Jesse learned the world&rsquo;s vineyards from the passenger seat, traveling with his father, the photographer Andy Katz, through Bordeaux, Burgundy and Mendoza. He trained at Petrus, Screaming Eagle and Vina Cobos, and at twenty-six became the youngest head winemaker in the United States. He has since made more than thirty-five 100-point wines rated by five different critics. In 2025, Wine Enthusiast named him Winemaker of the Year.</p><p>The first wine was a 2015 Cabernet from SJ Ranch, an old-vine site at the top of Chalk Hill Road, next door to Verite, on chalky volcanic soil in the coldest corner of Alexander Valley. A drought year: tiny berries, extreme concentration. &ldquo;My job,&rdquo; Jesse says, &ldquo;was to tame the beast.&rdquo; It tied the highest score Wine Spectator had given an Alexander Valley Cabernet since 1982.</p><p>Noah gave a bottle to his friend Shep Gordon, who put it into Emeril Lagasse&rsquo;s Carnivale du Vin in New Orleans. It sold for $350,000: the most expensive bottle of wine ever sold at auction, from a brand three years old.</p><p>Four years later, a single six-liter of 2019 Glass Slipper Vineyard Cabernet from Coombsville sold at the same event for $1 million. The first bottle of wine in history to bring seven figures, and more than a quarter of everything the Foundation raised that weekend.</p><p>Two world records in four years, both inside the first decade. There are estates that have been making wine for four hundred years and never set one.</p><p>Today the three of us bring three different things to the same table. Jesse makes the wine. Jeff built Winspire, which has helped nonprofits raise more than $110 million across 120,000 events. Noah runs Anonymous Philanthropy, which designs the giving of some of the country&rsquo;s most significant families and foundations. Every year a portion of every vintage goes back into rooms like the one where this started. Our wines have raised millions of dollars, and the bottlings we build for causes that need a moment have carried the Los Angeles Lakers, the Navy SEAL Foundation, Tony Hawk, Ellen DeGeneres and dozens of names we will never mention.</p><p>The records get the headlines. What we are proud of is quieter: the causes funded, the programs kept open, the lives those nights changed. You may not always remember the name on the bottle, but you&rsquo;ll always remember the Setting.",
                 "welcome": "2025 Sauvignon Blanc &middot; $28 wholesale &middot; Drop-off by 1/23 <span class=\"tbd-text\">(TBC)</span>",
                 "btg": "Nick proposed the Alexander Valley Cabernet &middot; $60 wholesale <span class=\"tbd-text\">(TBC)</span>",
                 "dinner": "Wednesday, February 10 &middot; Locked<br>In the Atelier, intimate and ticketed.<br>$225 to $250 per guest discussed; final price <span class=\"tbd-text\">TBC (decision 2)</span>.<br>Wines <span class=\"tbd-text\">TBC</span>.",
             }),
    hb_month("March", "Q1", "Marine Layer Wines", "marine-layer", "March 4 &middot; " + PENDING_YAPPY_HOST,
             note="Pigs and Pinot",
             website=[link("marinelayerwines.com", "https://www.marinelayerwines.com")],
             details={
                 "social": "@marinelayerwines",
                 "logo": [link("Logo and Photos", "https://www.dropbox.com/scl/fo/5e34yg0xou295pcrbemi9/AGxwKPd4S9t8AdjoecXiFug?rlkey=to86wreh4dw5a0qkntphxwwqt&st=1q4llftf&dl=0")],
                 "photos": [link("Logo and Photos", "https://www.dropbox.com/scl/fo/5e34yg0xou295pcrbemi9/AGxwKPd4S9t8AdjoecXiFug?rlkey=to86wreh4dw5a0qkntphxwwqt&st=1q4llftf&dl=0")],
                 "wines": "2024 ARIES Chardonnay &middot; 2024 LYRA Pinot Noir <span class=\"tbd-text\">(placement TBC)</span>",
                 "yappy": ("maybe", "Yappy Hour: Maybe another time"),
                 "bio": "Marine Layer Wines is a longtime dream of visionary Baron Ziegler. Through years of working with friend and winemaker Rob Fischer at Banshee Wines, Baron knew that Rob would be the perfect guy to help make his dream a reality. Together, their vision of creating a Sonoma Coast-focused brand, exclusively sourced from only the best vineyards in the region, came to life.</p><p>We are driven by discovery, precision and creativity. With an artisanal approach to winemaking, we craft wines that are both elegant and approachable. Sustainable farming, heritage clones, hand-harvesting, and an obsession for quality guide our path.</p><p>The distinctive name, &ldquo;Marine Layer,&rdquo; pays homage to the thick blanket of fog that pours in from the Pacific along the Sonoma Coast. Known for cooler temperatures and extreme conditions, growing grapes in this region is undoubtedly challenging, yet the most rewarding. Longer hang-time for the grapes results in nuanced flavors, bright acidity, and balance.",
             }),
    hb_month("April", "Q2", "CIRQ | CHEV", "michael-browne", "April 1",
             prog("Quarterly Wine Dinner", "Q2 CIRQ | CHEV &middot; <span class=\"tbd-text\">date pending</span>"),
             website=[link("cirq.com", "https://cirq.com"), link("chevwines.com", "https://chevwines.com")],
             details={
                 "social": "@cirqestate &middot; @chev_wines",
                 "logo": [link("Logo Assets", "https://drive.google.com/drive/folders/1owou_RFwIf0UKWmfSRtQzbKIdI9vx51k?usp=sharing")],
                 "photos": [link("Marketing Photos", "https://drive.google.com/drive/folders/15SUElfVo-wvY3KhLVoPEzO--ls9ZzQ40?usp=sharing")],
                 "offer": "Complimentary Private Estate Experience: a 90-minute guided tour and seated tasting at CIRQ | CHEV Estate, featuring CIRQ and CHEV wines and a special library pour. One complimentary tasting for parties of up to four guests, two for parties of six to eight. Advance reservations are required.",
                 "yappy": ("yes", "Yappy Hour: Yes, participating"),
                 "bio": "Perched atop a private hilltop in the Russian River Valley, CIRQ | CHEV Estate by Sarah and Michael Browne brings together exceptional wines, genuine hospitality, and meaningful moments. Guests are welcomed by appointment for intimate tasting experiences that celebrate craftsmanship, storytelling, and a true sense of place.</p><p>Renowned vintner and Kosta Browne co-founder Michael Browne launched CIRQ in 2009, drawing inspiration from his childhood as a circus performer, where discipline, balance, and artistry became lifelong influences. CHEV followed as a tribute to timeless craftsmanship, reflecting Michael&rsquo;s admiration for artisans who transform the raw into something extraordinary through patience, precision, and skill.</p><p>Together, Sarah and Michael, along with their dedicated team, have created a destination where every detail is intentional, from the wines in the glass to the warmth of the hospitality. Every visit is designed to foster authentic connections and create meaningful moments that guests will remember.",
             }),
    hb_month("May", "Q2", "Brandon Gregory Estate", "brandon-gregory", "May 6",
             website=[link("brandongregorywines.com", "https://www.brandongregorywines.com")],
             details={
                 "social": "@brandongregorywines (Instagram, Facebook)",
                 "welcome": "2023 Cabernet Sauvignon &middot; Drop-off by 4/23 &middot; Quantity <span class=\"tbd-text\">TBC</span>",
                 "btg": "2023 Merlot ($95 retail) at $20/bottle <span class=\"tbd-text\">&middot; Open question: Brandon asked what we'd charge by the glass and how many cases</span>",
                 "friday_notes": "5/7 and 5/14 with Brandon or Gregory &middot; 5/21 and 5/28 with Dax Cargill",
                 "logo": "Coming by email",
                 "photos": "Coming by email",
                 "offer": "One tasting fee waived with each one purchased. Each paid tasting fee is waived with each 3-bottle purchase of red wines. The tasting takes place on the Brookshire Vineyard estate in Knights Valley with charcuterie. Allow 90 minutes, by appointment only.",
                 "yappy": ("yes", "Yappy Hour: Yes, participating"),
                 "bio": "Brandon Gregory Estate is a family-owned winery founded in 2019 by Brandon Muller and Gregory Roberts. Rooted in the distinctive wine-growing regions of Knights Valley and St. Helena, the estate is dedicated to producing small-lot, estate-driven wines that express the character and individuality of their vineyards. Working alongside acclaimed winemaker Julien Fayard, Brandon and Gregory combine a deep appreciation for the land with a thoughtful approach to winemaking, crafting wines defined by elegance, balance, and a true sense of place.",
             }),
    hb_month("June", "Q2", "Hartford Court", "hartford-court", "June 3",
             website=[link("hartfordwines.com", "https://www.hartfordwines.com")],
             details={
                 "social": "@hartfordfamilywinery (Instagram)",
                 "logo": [link("Logo Assets (WeTransfer)", "https://we.tl/t-WYTp5bD232aDgJaz")],
                 "photos": [link("Instagram", "https://www.instagram.com/hartfordfamilywinery/")],
                 "wines": "Russian River Valley Ros&eacute; &middot; Land&rsquo;s Edge Pinot Noir <span class=\"tbd-text\">(placement TBC)</span>",
                 "yappy": ("yes", "Yappy Hour: Yes, participating"),
                 "bio": "Hartford Family Winery was founded in 1994 by Don and Jennifer Hartford, a reflection of their admiration for the wines, the people, and the exceptional vineyards near their Russian River Valley home. Led by acclaimed winemaker Jeff Stewart, our team has a singular focus: craft delicious still and sparkling wines with loads of personality. Often, this means choosing vineyards in the most difficult locations (steep slopes, windy bluffs or foggy valleys) where yields are low but the fruit is intensely flavored. We take the risk that, in some vintages, the adversity the vines face will be so extreme that we may not be able to make a wine from that site, but the reward of a more complex, exciting, and dynamic wine in the years we can is too good to pass up. You see, &ldquo;character through adversity&rdquo; doesn&rsquo;t just apply to people; challenging growing conditions stress the vines to deliver high-personality wines.",
             }),
    hb_month("July", "Q3", "Silver Oak", "silver-oak", "July 1",
             website=[link("silveroak.com", "https://silveroak.com")]),
    hb_month("August", "Q3", "Bricoleur Vineyards", "bricoleur", "August 5",
             prog("Quarterly Wine Dinner", "Q3 Bricoleur &middot; <span class=\"tbd-text\">pending confirmation</span>", PENDING),
             website=[link("bricoleurvineyards.com", "https://bricoleurvineyards.com")],
             details={
                 "social": "@bricoleurvineyards",
                 "logo": [link("Logo Assets", "https://drive.google.com/drive/folders/1QMPJ92WrNMOj12Z5qYSsULfxHIf1bEpm?usp=drive_link")],
                 "photos": [link("Marketing Photos", "https://drive.google.com/drive/folders/1QMPJ92WrNMOj12Z5qYSsULfxHIf1bEpm?usp=drive_link")],
                 "offer": "Bricoleur Vineyards x Appellation partner discount: 25% off Bricoleur Vineyards tastings",
                 "yappy": ("yes", "Yappy Hour: Yes, participating"),
                 "bio": "Rooted in Sonoma County, Bricoleur Vineyards is a family-owned, multigenerational estate where exceptional wine, farm to table cuisine, and genuine hospitality meet. Since opening in Windsor in 2020, the estate has earned national recognition, including a feature on the TODAY Show and a spot on USA Today's list of the 10 Best New Wineries in the country. Bricoleur is made for gathering. Whether you're settling in for a picnic on the lawn or sitting down to a chef's table dinner, every experience is designed to feel unhurried and genuinely welcoming. Culinary classes, wine paired dinners, garden tours, and a full calendar of seasonal events mean there is always a reason to come back.",
             }),
    hb_month("September", "Q3", "Mauritson Wines", "mauritson", "September 2",
             note="Project Zin",
             website=[link("mauritsonwines.com", "https://www.mauritsonwines.com")],
             details={
                 "social": "@mauritsonwines (Instagram) &middot; MauritsonFamilyWinery (Facebook)",
                 "logo": "TBD from winery",
                 "photos": [link("Marketing Photos", "https://www.dropbox.com/scl/fo/fy92es0s08bb3kwc1d6qq/ADqdhBi5M3eYSP3zHoNwMf8?rlkey=0zqo2m0l3r9mbtpce3bsczxwl&st=shzrl6ns&dl=0")],
                 "offer": "<span class=\"tbd-text\">TBD from winery</span>",
                 "yappy": ("yes", "Yappy Hour: Yes, participating"),
                 "bio": "Since 1868, the Mauritson family has been growing grapes in the Dry Creek Valley. Our great-great-great grandfather S.P. Hallengren, a grape growing pioneer in the Rockpile region, first planted vines in 1884, shipping every ounce of his wine back to Sweden. Our family's Rockpile homestead and ranch grew to 4,000 acres by the early 1960s when all but 700 ridgetop acres was acquired by the Army Corps of Engineers in order to develop Lake Sonoma. The vineyards shown in many of our historical family photos are now under water! For the next 30 years, the Rockpile property would serve mostly for sheep grazing.</p><p>Our family farming operation moved first to Alexander Valley, then expanded into the benchland of Dry Creek Valley, where we delivered superior fruit for regional winemakers to work with year after year. Still do! Our family currently manages 310 vineyard acres spread across Dry Creek Valley, Alexander Valley and Rockpile Appellations.</p><p>In the mid 1990s, Clay Mauritson returned from college with an unexpected longing to get back in the vineyards. This time, though, along with pruning and picking, Clay was determined to add winemaking to the family operation. Honing his winemaking skills and knowledge of winery operations at Kenwood, Taft Street and Dry Creek Vineyards, Clay was ready in 1998 to release the inaugural Mauritson Dry Creek Valley Zinfandel. Clay's wife Carrie soon joined him, leading our marketing and operations support.</p><p>Soon after that inaugural release, we took a fresh look at the potential for superior grape growing in the Rockpile region and planted 34 acres to vineyards in eight distinct blocks. The combination of low air moisture, poor soils and moderate temperatures was starting to turn heads. Our family farming operation had come full circle, and then some!</p><p>Six generations and 150 years later, we are earning a reputation for outstanding winemaking along with our sought-after harvests. Opened in April 2004, our winemaking facility and tasting room is located at 2859 Dry Creek Road, on the corner of Dry Creek and Lytton Springs roads in Healdsburg.",
             }),
    hb_month("October", "Q4", "Knights Bridge Winery", "knights-bridge", "October 7",
             website=[link("knightsbridgewinery.com", "https://knightsbridgewinery.com")],
             details={  # from the 2026 ClickUp submission (86bb2w9fn)
                 "social": "@knightsbridgewinery",
                 "logo": [link("Logo Assets", "https://knightsbridgewinery.com/trade-media/knights-bridge/")],
                 "photos": [link("Marketing Photos", "https://knightsbridgewinery.com/trade-media/knights-bridge/")],
                 "nn_wine": "2024 Knights Bridge Pont de Chevalier Sauvignon Blanc &middot; $17/bottle <span class=\"tbd-text\">(2026 selection, confirm vintage for 2027)</span>",
                 "friday_wine": "2021 Knights Bridge Pont de Chevalier Chardonnay <span class=\"tbd-text\">(2026 selection, confirm vintage for 2027)</span>",
                 "yappy": ("pending", "Yappy Hour: Pending response"),
                 "offer": "Private vineyard and winery tour with a dedicated estate host, then a seated tasting of seven current releases plus two library wines, with small bites, cheese and charcuterie, custom Fleur Sauvage chocolates and an estate gift. $150 per guest (regularly $200). <span class=\"tbd-text\">(2026 offer, confirm for 2027)</span>",
                 "bio": "Knights Bridge Winery was founded with a singular purpose: to produce exceptional wines from an extraordinary place. Inspired by the wild beauty of Knights Valley and the grandeur of Mt. St. Helena, Jim and Kelley Bailey envisioned a winery with a sense of permanence, one that would steward the land and express its character for generations. Their focus in both vineyard and cellar is to craft wines that transcend vintage and give voice to the estate.</p><p>Knights Bridge is a family-owned winery dedicated to 100% estate-grown wines. The organically farmed vineyard spans 80 planted acres rising from 450 to 950 feet on the rocky western slopes of the Mayacamas Mountains. Its ancient soils were formed by a volcanic eruption 3.79 million years ago, and cooling influences from San Pablo Bay, the Russian River, and the Pacific Ocean shape a restrained, elegant wine style. The vineyard&rsquo;s diverse exposures, elevations, and soils are expressed through 43 distinct blocks planted to carefully selected varieties, clones, and rootstocks.</p><p>Designed by architect Howard Backen and completed in 2021, the winery was built almost entirely underground to support precise, small-lot winemaking. The facility features optical sorting, custom-sized fermentation tanks for individual blocks, concrete and stainless-steel vessels, and dedicated climate-controlled spaces for vinification and aging.</p><p>Sustainability is central to the Knights Bridge philosophy. The vineyard was certified organic by CCOF beginning with the 2024 vintage, and regenerative farming practices help sequester approximately 6,000 tons of CO&#8322; annually while reducing water use through precise irrigation and cover cropping.</p><p>Winemaker Derek Baljeu joined Knights Bridge in 2019 and became winemaker in 2021. A UC Davis graduate with both BS and MS degrees in Viticulture and Enology, Derek focuses on revealing the vineyard&rsquo;s truest expression, crafting wines that are balanced, refined, and built to age.",
             }),
    hb_month("November", "Q4", "Rochioli Winery", "rochioli", "November 4",
             website=[link("rochioliwinery.com", "https://www.rochioliwinery.com")],
             details={
                 "social": "@rochioliwinery (Instagram) &middot; Rochioli Vineyards and Winery (Facebook)",
                 "logo": [link("Logo and Photos", "https://www.dropbox.com/scl/fo/2wdgq215j5c7p4ev70ded/APW1HRQ7pgcaGzChS89ez1w?rlkey=jcfwer5a0qorlfj89jl2dzh6x&st=90wommih&dl=0")],
                 "photos": [link("Logo and Photos", "https://www.dropbox.com/scl/fo/2wdgq215j5c7p4ev70ded/APW1HRQ7pgcaGzChS89ez1w?rlkey=jcfwer5a0qorlfj89jl2dzh6x&st=90wommih&dl=0")],
                 "offer": "Complimentary tastings for Appellation guests",
                 "yappy": ("yes", "Yappy Hour: Yes, participating"),
                 "bio": "With four generations of dedication to the land, Rochioli Vineyards &amp; Winery has earned a reputation as one of Sonoma County's finest wineries. Rooted in the heart of the Russian River Valley since 1938, our family crafts renowned, terroir-driven wines built on a foundation of superb fruit and a deep respect for the land. We specialize in Pinot Noir, Chardonnay, and Sauvignon Blanc, with each wine reflecting the distinctive character of our estate vineyards. Our commitment to quality is unwavering and remains our promise to everyone who uncorks a bottle of our wine.",
             }),
    hb_month("December", "Q4", "Grail by Dan Kosta", "kosta", "December 2",
             prog("Quarterly Wine Dinner", "Q4 Grail by Dan Kosta &middot; <span class=\"tbd-text\">pending confirmation</span>", PENDING),
             website=[link("grailbydankosta.com", "https://www.grailbydankosta.com")],
             details={
                 "social": "@dankostawines",
                 "logo": [link("Logo Assets", "https://www.dropbox.com/scl/fi/a0k1rywtpcum9rg0amkts/GRAIL-BY-DAN-KOSTA-transparentbg.png?rlkey=7iocolu6h09t6o3vir0l2r239&st=gumw9f2s&dl=0")],
                 "photos": [link("Marketing Photos", "https://www.dropbox.com/scl/fo/e5d9f8ctgo2n724trw5jq/AE6au3zDJWoym2cCLQsvYHI?rlkey=5335ryt3w3jbrk2tqcc8v8vzl&st=5ksnqq7i&dl=0")],
                 "offer": "2-for-1 Grail wine tasting at Dan Kosta Wines in Healdsburg",
                 "yappy": ("yes", "Yappy Hour: Yes, participating"),
                 "bio": "Grail by Dan Kosta is a quest for exceptional Pinot Noir and Chardonnay, guided by Dan's reputation for producing world-class quality. Success has not happened overnight, but rather through many seasons of working with the elusive grape, understanding the nuances of terroir, and cultivating relationships that lead us to the pinnacle enjoyment of not only the wine, but also the people and the process. After many years of preparation, we are ready to share these timeless bottles with you.",
             }),
]

HB_2027_DINNERS = [
    {"q": "Q1", "winery": "Innumero Wines", "status": CONFIRMED, "label": "Thursday, January 28"},
    {"q": "Q2", "winery": "CIRQ | CHEV", "status": CONFIRMED, "label": "April"},
    {"q": "Q3", "winery": "Bricoleur Vineyards", "status": PENDING, "label": "August &middot; Pending"},
    {"q": "Q4", "winery": "Grail by Dan Kosta", "status": PENDING, "label": "December &middot; Pending"},
]


HB_2026 = [
    {
        "month": "August", "quarter": "Q3", "winery": "Kosta", "slug": "kosta", "status": CONFIRMED,
        "programs": [prog("Yappy Hour", "August 6 &middot; " + PENDING_YAPPY_HOST, PENDING)],
        "details": {
            "website": [link("grailbydankosta.com", "https://grailbydankosta.com")],
            "social": "@dankostawines",
            "logo": [link("Logo Assets", "https://netorg10522870.sharepoint.com/:f:/s/CompanyPortal/IgAmNSa7BtVWSJcu5cLfiIsLAVSjhKC5Tyx4B-SHlar6gEI?e=KeIgIn")],
            "photos": [link("Marketing Photos", "https://netorg10522870.sharepoint.com/:f:/s/CompanyPortal/IgCbUFT6grbeT5QcvdxjX_WqAQgCOFh2jMY2xNiv8VlT4W8?e=M0TyKY")],
            "nn_wine": "<span class=\"tbd-text\">(Need Guidance Please)</span>",
            "friday_wine": "Grail by Dan Kosta Campbell Ranch Pinot Noir, 2022",
            "yappy": ("pending", "Yappy Hour: Pending response"),
            "bio": "Grail by Dan Kosta is a quest for exceptional Pinot Noir and Chardonnay, guided by Dan's reputation for producing world-class quality. Success has not happened overnight, but rather through many seasons of working with the elusive grape, understanding the nuances of terroir, and cultivating relationships that lead us to the pinnacle enjoyment of not only the wine, but also the people and the process. After many years of preparation, we are ready to share these timeless bottles with you.",
        },
    },
    {
        "month": "September", "quarter": "Q3", "winery": "Knights Bridge", "slug": "knights-bridge", "status": CONFIRMED,
        "programs": [
            prog("Yappy Hour", "September 3 &middot; " + PENDING_YAPPY_HOST, PENDING),
            prog("Quarterly Wine Dinner", "Knights Bridge &middot; <span class=\"tbd-text\">date pending confirmation</span>", PENDING),
        ],
        "details": {
            "website": [link("knightsbridgewinery.com", "https://knightsbridgewinery.com")],
            "social": "@knightsbridgewinery",
            "logo": [link("Logo Assets", "https://knightsbridgewinery.com/trade-media/knights-bridge/")],
            "photos": [link("Marketing Photos", "https://knightsbridgewinery.com/trade-media/knights-bridge/")],
            "nn_wine": "2024 Knights Bridge Pont de Chevalier Sauvignon Blanc &middot; $17/bottle",
            "friday_wine": "2021 Knights Bridge Pont de Chevalier Chardonnay",
            "yappy": ("pending", "Yappy Hour: Pending response"),
            "bio": "Knights Bridge Winery was founded with a singular purpose: to produce exceptional wines from an extraordinary place, inspired by the wild beauty of Knights Valley and the grandeur of Mt. St. Helena. The organically farmed, 100% estate-grown vineyard spans 80 planted acres on the rocky western slopes of the Mayacamas Mountains. Winemaker Derek Baljeu, a UC Davis graduate in Viticulture and Enology, crafts wines that are balanced, refined, and built to age.",
        },
    },
    {
        "month": "October", "quarter": "Q4", "winery": "Michael Browne", "slug": "michael-browne", "status": CONFIRMED,
        "programs": [prog("Yappy Hour", "October 1 &middot; Michael Browne")],
        "details": {
            "website": [link("cirq.com", "https://cirq.com"), link("chevwines.com", "https://chevwines.com")],
            "social": "@cirqestate &middot; @chev_wines",
            "logo": [link("Logo Assets", "https://drive.google.com/drive/folders/1owou_RFwIf0UKWmfSRtQzbKIdI9vx51k?usp=drive_link")],
            "photos": [link("Marketing Photos", "https://drive.google.com/drive/folders/15SUElfVo-wvY3KhLVoPEzO--ls9ZzQ40?usp=sharing")],
            "nn_wine": "2022 CHEV Chardonnay, Russian River Valley &middot; $20/bottle",
            "friday_wine": "2023 CHEV Pinot Noir, Russian River Valley",
            "yappy": ("yes", "Yappy Hour: Yes, participating"),
            "bio": "Perched atop a private hilltop in the Russian River Valley, CIRQ | CHEV Estate by Sarah and Michael Browne brings together exceptional wines, genuine hospitality, and meaningful moments. Renowned vintner and Kosta Browne co-founder Michael Browne launched CIRQ in 2009, focused on crafting extraordinary Pinot Noir from the Russian River Valley's finest vineyard sites. CHEV followed as a tribute to timeless craftsmanship.",
        },
    },
    {
        "month": "November", "quarter": "Q4", "winery": "Rochioli", "slug": "rochioli", "status": CONFIRMED,
        "programs": [
            prog("Yappy Hour", "November 5 &middot; Rochioli"),
            prog("Quarterly Wine Dinner", "Rochioli &middot; <span class=\"tbd-text\">date pending confirmation</span>", PENDING),
        ],
        "details": {
            "website": [link("rochioliwinery.com", "https://rochioliwinery.com")],
            "social": "@rochioliwinery",
            "logo": [link("Logo Assets", "https://www.dropbox.com/scl/fo/2wdgq215j5c7p4ev70ded/APW1HRQ7pgcaGzChS89ez1w?rlkey=jcfwer5a0qorlfj89jl2dzh6x&st=cbew3ili&dl=0")],
            "photos": [link("Marketing Photos", "https://www.dropbox.com/scl/fo/2wdgq215j5c7p4ev70ded/APW1HRQ7pgcaGzChS89ez1w?rlkey=jcfwer5a0qorlfj89jl2dzh6x&st=cbew3ili&dl=0")],
            "nn_wine": "2024 Estate Chardonnay / 2024 Estate Pinot Noir &middot; $20/bottle",
            "friday_wine": "2024 Estate Chardonnay / 2024 Estate Pinot Noir",
            "yappy": ("maybe", "Yappy Hour: Maybe another time"),
            "bio": "With four generations of dedication to the land, Rochioli Vineyards & Winery has earned a reputation as one of Sonoma County's finest wineries. Our family crafts renowned, terroir-driven wines built on a foundation of superb fruit, with a focus on Pinot Noir, Chardonnay, and Sauvignon Blanc. This commitment to quality is unwavering and is our promise to everyone who uncorks a bottle of our wine.",
        },
    },
    {
        "month": "December", "quarter": "Q4", "winery": "Stonestreet", "slug": "stonestreet", "status": CONFIRMED,
        "programs": [prog("Yappy Hour", "December 3 &middot; Jackson Family Wines")],
        "details": {
            "website": [link("stonestreetwines.com", "https://www.stonestreetwines.com")],
            "logo": [link("Logo Assets", "https://jfw.widen.net/s/wtw8fjmd5j/sts-logo---blue")],
            "photos": [
                link("Marketing Photos 1", "https://jfw.widen.net/s/ttgzpmdg6j/ewp2019_stonestreet_rockfall-7221_extended-cmyk"),
                link("Marketing Photos 2", "https://jfw.widen.net/s/b9dh927jnq/st_winemaker_25_mbattey_9-2025"),
                link("Marketing Photos 3", "https://jfw.widen.net/s/5ft6hjqxpt/ewp2019_stonestreet-2250"),
                link("Marketing Photos 4", "https://jfw.widen.net/s/8fpnmlkq5s/stonestreet-may2024-226"),
            ],
            "nn_wine": "2017 Bear Point Vineyard Cabernet Sauvignon &middot; $20/bottle",
            "friday_wine": "2022 Estate Chardonnay",
            "yappy": ("yes", "Yappy Hour: Yes, participating"),
            "bio": "Stonestreet Estate Vineyards is the story of a family's vision to defy the limits of California winegrowing. Jess Stonestreet Jackson and Barbara Banke established the estate in 1995, and their son Christopher Jackson and his wife Ariel continue the legacy. Stonestreet is one of the most expansive and multi-faceted mountain vineyards in the world, producing a distinctive collection of single vineyard wines focused on powerful Cabernet Sauvignon and soulful Chardonnay.",
        },
    },
]

HB_2026_DINNERS = [
    {"q": "Q3", "winery": "Knights Bridge", "status": PENDING, "label": "September &middot; Date pending"},
    {"q": "Q4", "winery": "Rochioli", "status": PENDING, "label": "November &middot; Date pending"},
]

# ---------------------------------------------------------------- LODI

LO_NN = prog("Neighbor Nights", "Sundays and Mondays")
LO_FRI = prog("Friday Wine Reception", "Fridays, 4 to 5 pm")


def lo_month(month, quarter, winery, slug, *extra, status=CONFIRMED, season=None, note=None, details=None):
    programs = [LO_NN, LO_FRI, *extra]
    if note:
        programs.append(prog("Note", note, TBD))
    return {
        "month": month, "quarter": quarter, "season": season, "winery": winery, "slug": slug,
        "status": status if winery else TBD, "programs": programs, "details": details or {},
    }


# Lodi winery details come from the ClickUp "Winery of the Month Lodi" intake form
# (list 901421059398). Contact name, email and phone go to Supabase, never here.
LO_2027 = [
    lo_month("January", "Q1", "Mikami Vineyards", "mikami", season="Slow Season", details={
        "website": [link("mikamivineyards.com", "https://www.mikamivineyards.com")],
        "social": "@mikamivineyards (Instagram, Facebook)",
        "logo": [link("Logo Assets", "https://drive.google.com/drive/folders/1DaDVUCWKejhj5ZpRA7olzbzV4caUwJ2C?usp=drive_link")],
        "photos": [link("Marketing Photos", "https://drive.google.com/drive/folders/1DaDVUCWKejhj5ZpRA7olzbzV4caUwJ2C?usp=drive_link")],
        "nn_wine": "2024 Zinfandel &middot; 2024 GSM Red Blend (Grenache, Syrah, Mourv&egrave;dre)",
        "friday_wine": "2024 Petite Sirah",
        "friday_notes": "Confirmed for Friday the 15th and Friday the 29th. Will arrive early and bring wine on arrival. Pouring Zinfandel and Ros&eacute;",
        "offer": "20% off all purchases (no tasting room)",
        "bio": "In 1895 my grandfather journeyed to America, settling in Lodi where he developed a passion for grape growing. Now in our second century and 3rd generation of farming, Mikami Vineyards produces single vineyard, handcrafted wines from the premier blocks of the family vineyard estate. This wine is a tribute to my father who for over 40 years managed our 15-acre vineyard by hand, but never saw the release of these wines. Mikami Vineyards is committed to sustainable farming practices and producing a refined, balanced style of wine. Thank you for supporting our family winery.",
    }),
    lo_month("February", "Q1", "Block 21 Winery", "block-21", details={
        "website": [link("block21winery.com", "https://block21winery.com")],
        "social": "@block21winery (Instagram) &middot; Block 21 Winery (Facebook)",
        "logo": [link("ClickUp Files (9)", "https://app.clickup.com/t/86bcztdcm")],
        "photos": [link("ClickUp Files (9)", "https://app.clickup.com/t/86bcztdcm")],
        "nn_wine": "2025 Ros&eacute; &middot; Laurema Sparkling &middot; Cabernet Sauvignon",
        "nn_notes": "A Block 21 representative pours tastes of the by-the-glass wines Sunday and Monday nights",
        "friday_wine": "2023 Zinfandel",
        "friday_notes": "Confirmed for Fridays 2/5, 2/12, 2/19 and 2/26",
        "offer": "Two-for-one tasting",
        "bio": "We are sixth generation farmers on this 21 thousand block of Davis Road. We are passionate about growing premium wine grapes and crafting delicious wines.",
    }),
    lo_month("March", "Q1", "LangeTwins", "langetwins", details={
        "website": [link("langetwins.com", "https://www.langetwins.com")],
        "social": "@langetwins (Instagram)",
        "logo": [link("Logo and Photos", "https://www.dropbox.com/scl/fo/us7yyhql2tl03kscz1xgx/AHHjPG0cHa3xnz9zGAWbKSs?rlkey=87kvxrkr5ubpx6gdghrchd7c7&st=mq0htgjm&dl=0")],
        "photos": [link("Logo and Photos", "https://www.dropbox.com/scl/fo/us7yyhql2tl03kscz1xgx/AHHjPG0cHa3xnz9zGAWbKSs?rlkey=87kvxrkr5ubpx6gdghrchd7c7&st=mq0htgjm&dl=0"), link("ClickUp Files (2)", "https://app.clickup.com/t/1k5t0e20zwf")],
        "nn_wine": "2022 Barbera, Macotera 09 Vineyard &middot; 2025 Gr&uuml;ner Veltliner, North River Vineyard &middot; 2020 Cabernet Sauvignon, Railroad Vineyard",
        "nn_notes": "A LangeTwins representative pours tastes every Sunday and Monday, with 25% off LangeTwins wines on Neighbor Nights",
        "friday_wine": "2020 Cabernet Sauvignon, Railroad Vineyard",
        "friday_notes": "Fridays 3/5, 3/12, 3/19 and 3/26",
        "offer": "Complimentary tasting for two at the LangeTwins Tasting Room, Friday and Saturday, 12 to 4 pm ($20 per person value)",
        "bio": "LangeTwins is a fifth-generation, family-owned and operated company located in Lodi, California. Named after identical twins, Brad and Randall, LangeTwins is committed to cultivating a lasting impact by ensuring our farm, our communities, and the agricultural way of life thrive. We craft our own high-quality, estate-grown, and certified sustainable wines that are authentic representations of the vineyards we&rsquo;ve worked so hard to preserve for generations to come.",
    }),
    lo_month("April", "Q2", "Intercoastal Vineyards", "intercoastal",
             prog("Quarterly Wine Dinner", "Q2 Terre Rouge &middot; Wednesday, April 14"),
             details={
        "website": [link("intercoastalwine.com", "https://www.intercoastalwine.com")],
        "social": "@intercoastalvineyards &middot; @inlovewines",
        "logo": "See intercoastalwine.com",
        "photos": [link("ClickUp Files (4)", "https://app.clickup.com/t/86bcu4x29")],
        "nn_wine": "2022 Proprietary Red Blend &middot; 2025 Pinot Grigio",
        "nn_notes": "An Intercoastal representative pours tastes of the three by-the-glass wines Sunday and Monday nights",
        "friday_wine": "in love 2025 Blanc de Blancs",
        "friday_notes": "Fridays 4/2, 4/9, 4/16, 4/23 and 4/30",
        "offer": "Two-for-one tasting",
        "bio": "As farmers, our passion begins in the field farming the land. We are dedicated to the production of amazing wine produced from the highest quality of hand-picked fruit and sustainably certified through Lodi Rules. Producing premium, award winning wines from Napa Valley, Lodi and Clarksburg, we are Ambassadors of California's finest. The curves of the waterways along our vineyards inspired the design of our signature \"S\" logo and artistically represents our family name, Spaletta. Inspired to capture the experience and significance of each moment in time, our trade-marked slogan \"Embrace Every Moment\" is printed on each bottle and exemplifies our passion for life.",
    }),
    lo_month("May", "Q2", "Markus Wine Co.", "markus", season="Summer", note="American Fare", details={
        "website": [link("markuswine.com", "https://www.markuswine.com")],
        "logo": None,
        "photos": [link("ClickUp Files (7)", "https://app.clickup.com/t/86bd2ugk2")],
        "nn_wine": "2026 Vermentino &middot; 2026 Nativo (100% Kerner)",
        "nn_notes": "Markus or the winemaker pours tastes and talks with guests Sunday and Monday nights",
        "friday_wine": "2024 Rous Ancient Vine Zinfandel",
        "offer": "Sampling of the featured wines; older vintages to taste on request",
        "bio": "Small boutique winery focusing on Old &amp; Ancient Vine vineyards and interesting white wines. Quality grapes is the success story for these wonderful wines. Markus Wine Co is not open to the public, but for the month of May, you can buy our featured wines in the restaurant at a very attractive price!",
    }),
    lo_month("June", "Q2", "Harney Lane Winery", "harney-lane", details={
        "website": [link("harneylane.com", "https://www.harneylane.com")],
        "social": "@harneylane",
        "logo": [link("ClickUp Files (4)", "https://app.clickup.com/t/86bd1gmk1")],
        "photos": [link("ClickUp Files (4)", "https://app.clickup.com/t/86bd1gmk1")],
        "nn_wine": "2025 Chardonnay, Henry Ranch &middot; 2026 Albari&ntilde;o, Henry Ranch",
        "friday_wine": "2023 Cabernet Sauvignon, Henry Ranch",
        "offer": "Open to a tasting offer; asked who receives it and how it will be presented",
        "bio": "As sixth-generation farmers, we've learned that high-quality, handcrafted wine requires an immense amount of heart and hard work. Nothing can replicate the years we've sown into the land and our family's legacy. Since 1900, with focus and fortitude, we've learned that excellence takes endurance, distinction takes determination, and grace takes grit. That's why we've taken matters into our own hands. We pour our heart into every step of the process, from soil to shelf; we're committed to making the best possible beverage for our customers and the planet. Our 100% estate-grown wines are produced from sustainably farmed vineyards and meticulously made with no unnecessary additives and an unwavering commitment to quality. The result is a classic collection of naturally smooth, fruit-driven wines, perfect for enjoying in everyday life. With over a century on Henry Ranch in the heart of Lodi Wine Country, our philosophy has been and will always be: to honestly make wine that is beautifully balanced and consciously crafted with grace and grit.",
    }),
    lo_month("July", "Q3", "Acquiesce Winery", "acquiesce", details={
        "website": [link("acquiescevineyards.com", "https://www.acquiescevineyards.com")],
        "logo": [link("Logo Assets", "https://www.dropbox.com/scl/fi/houg3nno0jh17enxvaq52/acquiesce-web-logo-1-01-2.png?rlkey=igu15sz7sw10nxgs0dl65gu0s&st=iucfpojd&dl=0")],
        "photos": [link("Marketing Photos", "https://www.dropbox.com/scl/fo/f229ku0zl7fc8v0eyqs1a/AKYHOHlaQ3T4H8wXPQwrnpA?rlkey=gjk2t85ku33hwkqxhsb7odyc0&st=rl1sa008&dl=0"), link("ClickUp Files (6)", "https://app.clickup.com/t/86bd1t56g")],
        "nn_wine": "2025 Belle Blanc (Roussanne, Grenache Blanc, Bourboulenc) &middot; 2025 Grenache Ros&eacute; &middot; 2025 Sparkling Picpoul Blanc",
        "nn_notes": "An Acquiesce representative pours tastes of the three wines Sunday and Monday nights",
        "friday_wine": "2025 Grenache Ros&eacute;",
        "offer": "Two-for-one tasting",
        "bio": "Acquiesce Winery is California's only estate dedicated exclusively to Rh&ocirc;ne-style white and ros&eacute; wines. Founded by award-winning winemaker Sue Tipton, honored as Best Woman Winemaker 2022, our small-lot, estate-grown wines have earned accolades such as Double Gold, Best of Class, and Best of California.",
    }),
    lo_month("August", "Q3", "Perlegos Family Wine Co.", "perlegos",
             prog("Quarterly Wine Dinner", "Q3 Perlegos &middot; August 19"),
             season="Harvest", details={
        "website": [link("perlegoswine.com", "https://www.perlegoswine.com")],
        "social": "@perlegos_wine (Instagram) &middot; @perlegoswine (Facebook)",
        "logo": [link("ClickUp Files (11)", "https://app.clickup.com/t/86bcueh1r")],
        "photos": [link("ClickUp Files (11)", "https://app.clickup.com/t/86bcueh1r")],
        "nn_wine": "2024 Stampede Vineyard Zinfandel &middot; 2025 Assyrtiko &middot; 2024 Cinsault",
        "nn_notes": "Jeff or John Perlegos joins every Sunday and Monday to talk with guests and offer complimentary tastes",
        "friday_wine": "2024 Cinsault",
        "friday_notes": "Fridays 8/13 and 8/20",
        "offer": "Complimentary tasting, by appointment",
        "bio": "Growing up in the central valley of California, we've inherited a sense of pride from our Greek parents and have continued to farm vineyards and make wine, incorporating the Mediterranean lifestyle and culture into our everyday lives. We don't make wines that are made to have an instant and powerful impact like tasting room wines; our wines are wines of finesse and elegance, and are made to be enjoyed with friends, family, and food.",
    }),
    lo_month("September", "Q3", "Oak Farm Vineyards", "oak-farm", details={
        "website": [link("oakfarmvineyards.com", "https://www.oakfarmvineyards.com")],
        "social": "@oakfarmvineyards",
        "logo": [link("Logo", "https://www.tastings.com/images-Company/C-37803-logoo.png")],
        "photos": [link("Photo Gallery", "https://www.oakfarmvineyards.com/gallery/"), link("ClickUp Files (7)", "https://app.clickup.com/t/86bd5rc18")],
        "nn_wine": "2025 Estate Albari&ntilde;o &middot; 2024 Estate Cabernet Sauvignon &middot; The Corset (Rh&ocirc;ne Blend)",
        "nn_notes": "An Oak Farm representative attends Neighbor Nights to talk with guests and offer tastes",
        "friday_wine": "The Corset (GSM Southern Rh&ocirc;ne Blend)",
        "offer": "Complimentary tasting at the winery",
        "bio": "Oak Farm Vineyards is a family-owned estate winery in the heart of the Lodi appellation. We grow our wines on our own land, farm every acre sustainably, and share them with wine buyers, restaurants and retailers across the United States and in 12 countries abroad. Our home is a 70-acre property of lush vines and century-old oaks, with 60 acres planted to vineyard. We host many special events including concerts, car shows and a Christmas Stroll. We offer brunch and lunch seven days per week, and dinner with live music two nights per week through our Food Experience.",
    }),
    lo_month("October", "Q4", "Anaya Vineyards", "anaya", details={
        "website": [link("anayavineyards.com", "https://www.anayavineyards.com")],
        "social": "@anayawines (Instagram)",
        "logo": [link("ClickUp Files (6)", "https://app.clickup.com/t/86bd477j8")],
        "photos": [link("ClickUp Files (6)", "https://app.clickup.com/t/86bd477j8")],
        "nn_wine": "2019 Nebbiolo &middot; 2025 Albari&ntilde;o &middot; 2019 Cabernet Sauvignon",
        "nn_notes": "An Anaya representative attends Neighbor Nights to offer tastes and talk with dining guests",
        "friday_wine": "2019 Cabernet Sauvignon",
        "offer": "Complimentary tasting at the tasting room, opening to the public soon",
        "bio": "Anaya Vineyards is the story of a third-generation farming family rooted in Lodi, California. Our family vineyards in the Clements Hills AVA represent generations of hard work, agricultural heritage, and a deep connection to the land. Founded by winemaker Gerardo Espinosa, Anaya Vineyards brings that legacy to life through small-production, low-intervention wines that stay true to the vineyard, the varietal, and the vintage. From fresh, vibrant Carbonic Tempranillo to classic European-style Cabernet Sauvignon, our wines bridge tradition and innovation. Above all, we create authentic, food-friendly wines meant to bring people together.",
    }),
    lo_month("November", "Q4", "Heleje Wine Co.", "heleje", season="Holidays", details={
        "website": [link("heleje.com", "https://heleje.com")],
        "social": "@helejewineco",
        "logo": [link("Logo Assets", "https://photos.app.goo.gl/h5WK8CHdrTqSFeqVA")],
        "photos": [link("Marketing Photos", "https://photos.app.goo.gl/mDG2nTGfmX1XhBs39")],
        "nn_wine": "2025 White Blend (70% Clairette Blanche, 30% Orange Muscat) &middot; 2026 Grenache Ros&eacute;",
        "friday_wine": "2025 Counoise",
        "offer": "20% off discount code for the Heleje web store",
        "bio": "We are a small family run winery, working with grapes from our estate vineyards. We work with Mediterranean varieties, and practice minimal intervention winemaking using ambient yeasts.",
    }),
    lo_month("December", "Q4", "Maley Brothers Vineyards", "maley-brothers",
             prog("Quarterly Wine Dinner", "Q4 Harney Lane &middot; Wednesday, December 8")),
]

LO_2027_DINNERS = [
    {"q": "Q1", "winery": None, "status": TBD, "label": "To be scheduled"},
    {"q": "Q2", "winery": "Terre Rouge", "status": CONFIRMED, "label": "April"},
    {"q": "Q3", "winery": "Perlegos Family Wine Co.", "status": CONFIRMED, "label": "August"},
    {"q": "Q4", "winery": "Harney Lane Winery", "status": CONFIRMED, "label": "December"},
]

# ---------------------------------------------------------------- PROPERTIES

PROPERTIES = {
    "healdsburg": {
        "name": "Appellation Healdsburg",
        "eyebrow": "Appellation Healdsburg &nbsp;&middot;&nbsp; Sonoma County",
        "footer": "Appellation Healdsburg",
        "detail_labels": {"nn_wine": "Neighbor Night Wines", "friday_wine": "Friday Pour Wine"},
        "recurring": ["Neighbor Night &middot; Wednesdays", "Friday Lobby Pours &middot; Weekly", "Yappy Hour &middot; First Thursday"],
        "form_url": "https://forms.clickup.com/9014048227/f/8cmexf3-4694/T38F7WBXB4CP6O7K2R",
        "schedule_path": "healdsburg/schedule",
        "schedules": [
            {"year": 2027, "path": "healdsburg/schedule-2027", "range": "January&ndash;December 2027",
             "months": HB_2027, "dinners": HB_2027_DINNERS,
             "blurb": "Twelve months of featured wineries, Yappy Hour dates, and quarterly wine dinners."},
            {"year": 2026, "path": "healdsburg/schedule-2026", "range": "August&ndash;December 2026",
             "months": HB_2026, "dinners": HB_2026_DINNERS,
             "blurb": "August through December. Assets, featured wines, and winery bios as submitted."},
        ],
        "partnership": {
            "path": "healdsburg/partnership",
            "sub": "Featured Winery Partnership",
            "intro": "Appellation Healdsburg is rooted in relationships with the legendary and emerging producers who define Sonoma County's character. As Winery of the Month, your story is woven into the guest experience for a full month, across our restaurant, our lobby, and our community. What follows is what the partnership provides, and what we ask of your winery in return.",
            "provides_title": "Appellation Provides",
            "provides": [
                ("Prominent Exposure", [
                    "Featured Winery of the Month page on the Folia wine list",
                    "Dedicated landing page on the Appellation Healdsburg website as the month's featured winery partner",
                    "Inclusion in Appellation Healdsburg email marketing campaigns throughout the month",
                    "One collaborative social post or reel, produced by the Appellation team and shared from both accounts",
                ]),
                ("Immersive Guest Experiences", [
                    "Exclusive Welcome Pour Experience served to every arriving hotel guest throughout the month, paired with a signature Sonoma Taste bite",
                    "Opportunity to provide branded winery materials for an immersive Front Desk Welcome Experience throughout the partnership",
                ]),
                ("Programming &amp; Events", [
                    "Exclusive winery partner for Neighbor Night, held every Tuesday of the month, with a by-the-glass and by-the-bottle offering at a featured promotional price",
                    "Friday Lobby Wine Pours hosted weekly by your winery throughout the month, with preference for a winemaker or principal to be present",
                    {"addon": "Yappy Hour: option and preference for your winery to take part, held the first Thursday of every month."},
                    {"addon": "Featured Winery Dinner: an intimate monthly dinner for 12 to 14 guests in Atelier Alyse, ticketed and marketed by both your winery and Appellation Healdsburg."},
                ]),
            ],
            "commits": [
                ("Wine Support", [
                    "Provide 6&ndash;8 cases of wine throughout the partnership (final quantity based on projected hotel occupancy)",
                    "Offer two featured SKUs at preferred pricing (less than $20/bottle) to support by-the-glass pours at Neighbor Night (every Tuesday). No winery representative is needed to pour",
                ]),
                ("Guest Experience", [
                    "Provide decor and materials that reflect your winery's story to outfit the Front Desk experience; our team will help finalize the plan",
                    "Provide an exclusive tasting experience for Appellation guests (e.g., two-for-one tasting, complimentary tasting upgrade, library tasting)",
                ]),
                ("Marketing Commitments", [
                    "One dedicated in-feed social post or reel from your winery's channels",
                    "One dedicated email campaign at the start of the month, featuring the wine and the month's programming (wine dinners, Yappy Hour, and similar)",
                    {"addon": "One additional dedicated email campaign tied to a specific program, such as a wine dinner."},
                ]),
                ("Winery Participation", [
                    "Friday Lobby Wine Pours are hosted weekly by your winery, with preference for a winemaker or principal to be present",
                    "Collaborate with the Appellation team by providing marketing assets, photography, brand information, and event details to support promotional efforts",
                    "Market involvement with Appellation Healdsburg: being a featured winery of the month, participating in Yappy Hour and Neighbor Night, and similar programming",
                    {"addon": "Yappy Hour: if your winery chooses to take part, you will be responsible for donating two cases (two SKUs) of wine and having someone on hand to pour."},
                ]),
            ],
            "contact": {"name": "Tess Housholder", "title": "Sommelier, Appellation Healdsburg", "email": "tess.housholder@appellationhotels.com"},
            "submit_text": "Use the form below to share marketing assets, photography, brand information, and event details for your Appellation Healdsburg Winery of the Month partnership.",
        },
    },
    "lodi": {
        "name": "Appellation Lodi",
        "eyebrow": "Appellation Lodi &nbsp;&middot;&nbsp; Wine &amp; Roses",
        "footer": "Appellation Lodi &nbsp;&middot;&nbsp; Wine &amp; Roses",
        "detail_labels": {"nn_wine": "By the Glass Wines", "friday_wine": "Friday Reception Wine"},
        "recurring": ["Neighbor Nights &middot; Sundays and Mondays", "Friday Wine Reception &middot; 4 to 5 pm", "Three wines by the glass per partner", "American Fare &middot; May 2027"],
        "form_url": "https://forms.clickup.com/9014048227/f/8cmexf3-4974/FULVFIN59G0BM1XJEO",
        "schedule_path": "lodi/schedule",
        "schedules": [
            {"year": 2027, "path": "lodi/schedule-2027", "range": "January&ndash;December 2027",
             "months": LO_2027, "dinners": LO_2027_DINNERS,
             "blurb": "Twelve months of featured wineries, season notes, and quarterly wine dinners."},
        ],
        "partnership": {
            "path": "lodi/partnership",
            "sub": "Featured Winery Partnership &nbsp;&middot;&nbsp; 2027 Program",
            "intro": "Appellation Lodi is rooted in relationships with the multi-generational growers and independent producers who give the Lodi appellation its character. As Winery of the Month, your story is woven into the guest experience for a full month, across Americana House and beyond.",
            "provides_title": "Appellation Lodi Provides",
            "provides": [
                ("Prominent Exposure", [
                    "Featured Winery of the Month page on the Americana House wine list",
                    "Dedicated landing page on the Appellation Lodi website as the month's featured winery partner",
                    "Inclusion in Appellation Lodi email marketing campaigns throughout the month",
                    "One collaborative social post or reel, produced by the Appellation team and shared from both accounts",
                ]),
                ("Programming &amp; Events", [
                    "Exclusive winery partner for Neighbor Nights, held Sundays and Mondays, with three by-the-glass offerings",
                    "Friday Wine Reception pours, hosted weekly from 4 to 5 pm",
                ]),
            ],
            "commits": [
                ("Wine Support", [
                    "Offer three wines to be poured by the glass",
                    "Provide the wine for the weekly Friday Wine Reception pours, 4 to 5 pm, complimentary",
                ]),
                ("Guest Experience", [
                    "Provide an exclusive tasting experience for Appellation guests (e.g., two-for-one tasting, complimentary tasting upgrade, library tasting)",
                ]),
                ("Marketing Commitments", [
                    "One dedicated in-feed social post or reel from your winery's channels",
                    "One dedicated email campaign at the start of the month, featuring the wine and the month's programming",
                ]),
                ("Winery Participation", [
                    "Friday Reception Wine Pours are hosted weekly by your winery from 4 to 5 pm, with wine provided complimentary and preference for a winemaker or principal to be present",
                    "Collaborate with the Appellation team by providing marketing assets, photography, brand information, and event details to support promotional efforts",
                    "Market involvement with Appellation Lodi, being a featured winery of the month, participating in Neighbor Nights and similar programming",
                ]),
            ],
            "contact": {"name": "Victoria Klein", "title": None, "email": "victoriak@winerose.com"},
            "submit_text": "Use the form below to share marketing assets, photography, brand information, and event details for your Appellation Lodi Winery of the Month partnership.",
        },
    },
}

# Old URLs that must keep working. Each becomes a redirect page.
REDIRECTS = {
    "schedule": "healdsburg/schedule#2026",
    "partnership": "healdsburg/partnership",
    "healdsburg/schedule-2027": "healdsburg/schedule#2027",
    "healdsburg/schedule-2026": "healdsburg/schedule#2026",
    "lodi/schedule-2027": "lodi/schedule#2027",
}
