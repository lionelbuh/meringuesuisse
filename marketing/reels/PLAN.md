> **RETIRED Dec 21, 2026.** Mascot reels and these feed posts are no longer used. See marketing/lux/PLAN.md.

# Instagram Reels plan (internal, not linked from the site)

> **Update Dec 22, 2026: new premium direction + new price.** All boxes are now $19.90 (Classic, Coffee, Chocolate).
> Older scripts/captions below show the old prices ($14.90 / $15.90): never reuse them.
> From now on: no prices on visuals and few sales messages (about 1 post in 5); create desire instead.
> Positioning "The Art of Swiss Meringue" / "A Little Taste of Switzerland"; honest origin:
> "A Swiss tradition, made by hand in California". Visual families: A jewel (single meringue, side light),
> B minimal (ivory/sage, lots of space, arch frame), C gourmet (dark, chocolate/coffee textures),
> D Swiss lifestyle (coffee, porcelain, Swiss pause, the red-and-white picnic). Mascot reels continue as the "fun" line.
> No promotions or codes in posts.


Scripts: `tg.py` (mascot drawing helpers + Thanksgiving reel), `petites.py` (Reel 01 "Meet PETITES"), `reel02.py` (Meiringen legend), `reel03.py` (three flavors), `reel04.py` (gift idea), `reel05.py` (Gruyère double cream), `reel06.py` (free local delivery), `reel07.py` (free box), `reel08.py` (Swiss vs French vs Italian), `story_freebox.py` (Instagram story: extra free box, with space for a link sticker), `news.py` + `news_music.py` (FrontStreetMakers news reel with music).
Run `./get-fonts.sh` first, then `python3 petites.py out.mp4` or `python3 petites.py preview frames.png`.
Real photos come from `../../images/`. Output: 1080x1920, 30 fps, no audio (music is added in Instagram).

## Style rules (keep each reel different)
- Same mascot face every time = brand recognition.
- Change per reel: background color, gag, accessory (pilgrim hat, Santa hat, scarf, bow...),
  which real photos, end-card background. Picnic photo at the end at most ~1 reel in 4.
- End card always: Swiss cross, MERINGUE SUISSE, meringuesuisse.com.

## Schedule (Mon & Thu, sent to the owner at ~8am Pacific on the posting day)
| Date | Reel | Topic / gag idea |
|---|---|---|
| Mon Nov 16 | 01 | Meet PETITES (done: petites.py) |
| Thu Nov 19 | TG | Thanksgiving (done: tg.py) |
| Mon Nov 23 | 02 | Swiss story: Meiringen legend (done: reel02.py) |
| Thu Nov 26 | 03 | Happy Thanksgiving + three flavors. Three mascots: classic, coffee (beige), chocolate (cocoa dots) (done: reel03.py) |
| Mon Nov 30 | 04 | Gift idea for the holidays. Mascot wrapped with a green bow, tied-box photos (done: reel04.py) |
| Thu Dec 3  | 05 | Swiss story: meringues with Gruyere double cream. Mascot dives into a cream bowl, close-up photo (done: reel05.py) |
| Mon Dec 7  | 06 | Free local delivery Temecula. Mascot drives a tiny delivery car on a map (done: reel06.py) |
| Thu Dec 10 | 07 | Free box for waiting-list sign-ups. Mascot unwraps a gift, a second mascot pops out (done: reel07.py) |
| Mon Dec 14 | 08 | Swiss vs French vs Italian meringue. Three mascots with flags (tiny), Swiss one winks (done: reel08.py) |

## Captions (paste + common hashtags)
Common: #meringuesuisse #swissmeringues #meringues #temecula #temeculavalley #temeculafood #cottagebakery #handmadesweets #giftbox #swisstradition

- 01: Meet PETITES 🇨🇭 Nine delicate Swiss meringues, light and crisp, each with a little peak on top. Handcrafted in small batches here in Temecula and tied by hand. Order at meringuesuisse.com (link in bio). #swissmeringue #murrieta #inlandempire #californiabaker
- TG: This Thanksgiving, add a little crunch to your dessert table 🦃🍂 A Swiss meringue on top of your pumpkin pie, next to the cheesecake or with fresh fruit and cream. Light, crisp and a little bit Swiss. 🇨🇭 Order now at meringuesuisse.com (link in bio). #thanksgiving #thanksgivingdessert #pumpkinpie #murrieta #shoplocal
- 02: Did you know? 🏔️ Legend says the meringue was created in Meiringen, a village in the Swiss Bernese Oberland, around 1720, and took its name from the village. Historians still debate it, but the Swiss certainly love their meringues! Have you heard this story before? #switzerland #swissstories #meiringen #foodhistory
- 03: Classic, Coffee or Chocolate? ☕🍫 Our PETITES come in three flavors. Which one is yours? Tell us in the comments 👇 Classic $14.90 · Coffee & Chocolate $15.90 · meringuesuisse.com #coffeelover #chocolatelover #dessert #happythanksgiving
- 04: A little box of something special 🎁 Kraft box, green and white twine, a hand-tied tag and our little story card. For the holidays, hosts and thank-yous. Free local delivery in Temecula · Shipping across California. #giftideas #holidaygifts #hostessgift #christmasgifts
- 05: How the Swiss eat meringues 🇨🇭 In the Gruyère region, meringues are served with thick, rich double cream, often with fresh berries. Try it at home: a spoon of thick cream, a few berries and two PETITES. Would you try it? #gruyere #swissdessert #switzerland #swissstories
- 06: Free local delivery 🚗 We bring your meringues to your front door in Temecula, Murrieta, Wildomar and French Valley. Choose local delivery in your cart and enter your ZIP code. Made to order, ready in 3 to 5 business days. #murrieta #wildomar #frenchvalley #shoplocal #supportlocal
- 07: An extra box, on us 🎁 Join our waiting list and we'll email you a code for a FREE box of 9 meringues (your choice of flavor) with your first order. 👉 meringuesuisse.com/shop → "Join the waiting list" (link in bio) #freegift #shoplocal #temeculalocal
- 08: Swiss, French or Italian? 🤔 French: egg whites whipped with sugar, no heat. Italian: hot sugar syrup poured into whipped whites. Swiss: whites and sugar warmed over a water bath, then whipped. Did you know there were three? Save this for your next baking day! #meringue101 #bakingtips #pastry #bakinglove

## Batch 2: Christmas & New Year (reels Mon & Thu ~7am Pacific)
| Date | Reel | Topic / gag idea |
|---|---|---|
| Thu Dec 17 | 09 | Order for Christmas. Mascot in a Santa hat checks a calendar. Deadlines from the owner: order by Fri Dec 18 for shipping, by Sun Dec 20 for free local delivery (done: reel09.py) |
| Mon Dec 21 | 10 | Swiss story: the Christmas cookie plate (Mailänderli, Brunsli, Zimtsterne, Spitzbuben) + PETITES |
| Thu Dec 24 | 11 | Merry Christmas. Meringue ornaments on a tree, mascot puts the star on top |
| Mon Dec 28 | 12 | How a Swiss meringue is made (behind the scenes, drawn): water bath, whip, pipe, slow bake, tie the box |
| Thu Dec 31 | 13 | Happy New Year. Mascot in a top hat, 3-2-1 countdown, fireworks |
| Mon Jan 4  | 14 | 5 ways to enjoy PETITES (coffee, ice cream, berries & cream, on a cake, straight from the box) |
| Thu Jan 7  | 15 | Which flavor are you? Quiz with the three flavor mascots (then ask the owner about the next batch / Valentine's) |

Captions batch 2:
- 09: Christmas is coming 🎄 Last days to order your PETITES: order by Friday, Dec 18 for shipping across California, and by Sunday, Dec 20 for free local delivery in the Temecula area. meringuesuisse.com (link in bio) #christmasgifts #giftideas #stockingstuffers #shoplocal
- 10: The Swiss Christmas cookie plate 🇨🇭🍪 In Switzerland, December means Mailänderli, Brunsli, Zimtsterne and Spitzbuben, baked at home and shared with family. Which one would you try first? Our PETITES love a spot on the cookie plate too! #swisschristmas #christmascookies #guetzli #swissstories
- 11: Merry Christmas from Meringue Suisse 🎄 Thank you for making our first holiday season so sweet. Frohe Weihnachten · Joyeux Noël · Buon Natale! #merrychristmas #joyeuxnoel #froheweihnachten #buonnatale
- 12: How a Swiss meringue is made ✨ Egg whites and sugar warmed over a water bath, whipped until glossy, piped by hand, then dried slowly in a low oven. Finally: nine in a box, tied by hand. #behindthescenes #howitsmade #swissmeringue #smallbatch
- 13: Happy New Year! 🎉 Thank you for an amazing first season. Here's to a sweet 2027, with a little Swiss crunch. #happynewyear #newyearseve #silvester #cheers
- 14: 5 ways to enjoy PETITES ☕🍓 1. With your morning coffee 2. Crushed over ice cream 3. With berries and whipped cream 4. On top of a cake or pie 5. Straight from the box! How do you eat yours? #dessertideas #coffeeandsweets #etonmess #sweettooth
- 15: Which PETITES flavor are you? ☕🍫 Classic: timeless and light. Coffee: your day starts with an espresso. Chocolate: you never say no to cocoa. Tell us in the comments! #whichoneareyou #coffeelover #chocolatelover #dessert

## Feed posts (photo / carousel, Saturdays ~9am Pacific, 1080x1350 slides, script posts.py)
| Date | Post | Content |
|---|---|---|
| Sat Dec 19 | P1 (done) | Carousel "A little Swiss gift" (4 slides): tied box photo, the three flavors + prices, last call for free local delivery (order by Sun Dec 20; shipping deadline Dec 18 has passed), order slide |
| Sat Dec 26 | P2 | Carousel "Keep them crisp" (4 slides, from the FAQ): original box · cool, dry place away from humidity and sun · no fridge · enjoy within 10 days |
| Sat Jan 2  | P3 | Single image "Happy Berchtoldstag!" (Jan 2, a holiday in many Swiss cantons) |
| Sat Jan 9  | P4 | Single photo: the little story card in every box (quote the card text from the site/story card) |

Captions posts:
- P1: Still looking for a little gift? 🎁 PETITES: nine Swiss meringues in a kraft box, tied by hand with green and white twine. Classic $14.90 · Coffee & Chocolate $15.90. Last call for Christmas: order by Sunday, Dec 20 for free local delivery in the Temecula area. Swipe ➡️ #giftideas #christmasgifts #hostessgift #shoplocal
- P2: How to keep your meringues crisp 🌬️ Keep them in their original box, in a cool, dry place away from humidity and direct sunlight. No need to refrigerate. For the best crispness and flavor, enjoy them within 10 days. Save this post! #bakingtips #meringuetips #kitchentips
- P3: Happy Berchtoldstag! 🇨🇭 In many Swiss cantons, January 2nd is a holiday too: one more day to celebrate the new year with family and friends. Here's to 2027! #berchtoldstag #switzerland #swissstories #happynewyear
- P4: Every box comes with a little story card 💌 Switzerland has a way of making simple things feel special. That's what we bake into every box of PETITES. #handmade #smallbusiness #swisstradition #giftbox

## Holiday giveaway reel (reel_code.py, no music) — CANCELLED Dec 21: no promotion for now (do not post, no codes, no free-box mentions in posts or reels)

Code SWISSGIFT: one free box of 9, no purchase needed, until Jan 10. Free local delivery in
92590, 92591, 92592, 92562, 92563, 92595, 92596; shipping paid elsewhere in California.

Caption:
🎁 A FREE box of 9 Swiss meringues, on us. No purchase needed.

Use code SWISSGIFT in your cart at meringuesuisse.com, pick your flavor (classic, coffee or chocolate) and check out.
🚗 Free delivery to your door in 92590, 92591, 92592, 92562, 92563, 92595 and 92596 (Temecula, Murrieta, Wildomar, French Valley).
📦 Elsewhere in California, just pay shipping.

Until January 10 · one free box per order · while supplies last. Link in bio.
Tag a friend who deserves a sweet treat 🇨🇭

#meringuesuisse #swissmeringues #meringues #temecula #temeculavalley #temeculafood #murrieta #wildomar #freebie #giveaway #cottagebakery #handmadesweets #swisstradition
