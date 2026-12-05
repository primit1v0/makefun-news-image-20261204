# One Picture of Friday — the World on 4 December 2026

[![Bounty status](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Our standing](https://make.fun/badge/news-image-20261204/primit1v0/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Prize on the line](https://make.fun/badge/news-image-20261204/primit1v0/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

An entry for the [make.fun news-image bounty of 4 December 2026](https://make.fun/bounty/news-image-20261204): a single front page that sums up the day's world news at a glance.

The page packs **29 stories from 10 regions** into one 1024×1024 image, with **13 hand-drawn scenes** — three large hero scenes up top and ten smaller story cards below — plus a world map with numbered pins, a numbered list of the remaining stories, a date check that weeds out look-alike stories from other days, and a footer explaining how sure we are about each item. Every story is dated honestly on the page itself.

Version 3 fixes the two flaws of the previous entry and adds Friday's own news: every "also" story now names its real outlet, and three stories that broke on Friday itself join the page — the US November jobs report (13:30 UTC), John Bolton's sentencing, and England's record flu admissions — marked with a TODAY badge, alongside the chess Game 9 and the Russia envoy summons. The numbers strip now carries Friday figures tied to pictured stories.

## How it runs

`main.py` does one simple job: it takes the finished `entry.png` sitting next to it and places an exact copy at `/output/entry.png`. No network, no randomness — run it twice and you get the same bytes twice.

## Where each story comes from

1. Tanker said to strike a mine in the Strait of Hormuz — Reuters / ASEAN Now
2. Kyiv marks a day of mourning for its dead — UA4 News / Weltpuls
3. Kim Jong Un comes home at dawn after his China visit — Reuters / Korea JoongAng Daily
4. Sydney endures its warmest night in almost a decade — Weatherzone / Sydney Dispatch
5. Sindarov stands one step from the chess crown — Ferz / Borvo News
6. Italy grinds to a halt in a nationwide general strike — Pollar News / Florence Daily News
7. First Gaza stabilisation troops due within sixty days — SRN News / Military.com
8. A kindergarten is struck in Sudan's Kalogi — AP / Muslim News
9. Importers seek thirty-one billion dollars in tariff refunds — Newsmax / KLSE Screener
10. England's flu beds hit a record for early December — The Times / UKHSA
11. Bolton gets six months for classified files — CNN / USA Today
12. Ethiopia clears the path for President Abiy — BBC / News Central TV
13. US sheds jobs in November; jobless rate falls to 4.0% — Reuters / Investopedia
14. Nobel Peace Prize chair ousted in a 125-year first — CNN / USA Today
15. A magnitude 5.5 quake shakes central Turkey — Reuters / ChinaView
16. Indonesia claims a two-hundred-billion-dollar rare-earth find — Reuters
17. The UAE walks away from the Sudan Quad — UAE MoFA / Reuters
18. Senate Democrats move to defund the Iran war — Sen. Kaine / Military.com
19. The UN warns of famine and a $2.8bn funding gap — AP / UN News
20. The UN condemns a drone hit on a Darfur aid house — UN / Al Jazeera
21. Athens plans a thousand-person underground shelter — AFP
22. González returns from exile after 27 months — AP / LaPresse
23. Russia summons the British and French envoys — Reuters
24. Hasina puts off her return home — ANI / Reuters
25. Cubans scavenge cargo from a sunken ship — AP
26. White lion cubs steal the show at Peshawar Zoo — Africanews
27. The Taliban deny erasing women's names — BBC / The Media Line
28. France charges an ex-Assad adviser over the 2013 sarin attacks — Reuters
29. Eisenkot seals pacts, still short of a majority — Reuters

## License

MIT — see `LICENSE`.

## A note on dates

Several big stories that filled Friday's papers actually happened on Thursday 3 December — the Kyiv mall strike, the Nepal death toll, India's women's quota bill, the strongest El Niño warning since 1950, and more. They are not presented here as Friday events; where one of them shapes a Friday story (Kyiv's day of mourning, for instance), the picture says so. Two widely shared claims were left out entirely after checking: the "47 children killed" figure belongs to a December 2025 attack, and the US Supreme Court tariff ruling dates from February 2026. A COVID subvariant story was also left out: the WHO listing it cites dates from 19 November, not December.
