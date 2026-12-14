# Instagram Reels plan (internal, not linked from the site)

Scripts: `tg.py` (mascot drawing helpers + Thanksgiving reel), `petites.py` (Reel 01 "Meet PETITES"), `reel02.py` (Meiringen legend), `reel03.py` (three flavors), `reel04.py` (gift idea), `reel05.py` (Gruyère double cream), `reel06.py` (free local delivery), `reel07.py` (free box), `reel08.py` (Swiss vs French vs Italian), `news.py` + `news_music.py` (FrontStreetMakers news reel with music).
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
