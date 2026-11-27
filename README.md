# The World Today — Friday 27 November 2026 in one image

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Samot72/news-image-20261127-entry/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Samot72/news-image-20261127-entry/reward.svg)](https://make.fun/c/news-image-20261127)

A program that writes one image summing up the world's news of Friday
27 November 2026 to `/output/entry.png`.

## The image

`entry.png` — 1024x1024 PNG, 186,119 bytes.

- sha256: `af97d7dd34fcd725ac9365373f53069831a91a90733d996d6fe9f755a5e2292c`
- Masthead "THE WORLD TODAY" with the date, Friday 27 November 2026.
- Lead story: the drone attack in Kuwait that killed two Italian
  technicians, with a drawn radar-and-drone scene.
- Three secondary stories with drawn icons: Trump–Putin diplomacy,
  the US tariff fight, and the Thanksgiving storms.
- A numbered index of all 50 stories (5–50), plus a source line.

## How it works

`render.py` (Python 3, Pillow only, no network, no clock, no randomness)
draws the broadsheet deterministically from the 50 verified stories in
`STORIES.md`. Running it twice writes byte-identical PNGs.

`main.ts` (Node, standard library only) copies `entry.png` to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` outside the
grader) and verifies it before returning: PNG magic, 1024x1024
dimensions, size within the 1 MiB gate, and the exact sha256 above.

```sh
python3 render.py entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## The 50 stories

Lead: (1) Drone attack in Kuwait kills two Italians as Gulf war widens.
Secondary: (2) Trump urges Putin to pull back; Kyiv warns of new mass
strike. (3) Partners reject new US tariffs; markets slide as AI rally
fades. (4) Thanksgiving storms cut power to nearly a million in the US.

Index (5–50):

5. Houthi attacks test Saudi image of security
6. Iran says two tankers hit mines near Hormuz
7. EU leaders fail to bridge budget splits; €45bn loan stalls
8. Eurozone picks Hernández de Cos as next ECB chief
9. UK net migration falls to 77,000, lowest since 1997
10. UK contacts 100,000 reservists over readiness
11. Spain's leaders clash in final debate; vote on Sunday
12. New Zealand coalition falls one seat short of majority
13. Guinea-Bissau rulers delay civilian rule until 2028
14. Uganda to pull troops from DR Congo's Lubero amid row
15. At least 13 Niger soldiers killed in Sanam attack
16. Israel's Katz threatens to displace one million Gazans
17. Israeli strikes in Gaza kill 10
18. News agency AFP hit by cyberattack; platform offline
19. Hackers breach US Air Force Cloud One platform
20. US judge blocks Trump's birthright citizenship rules
21. Nvidia halts server shipments to Southeast Asia
22. China pledges market support; chip stocks soar
23. China tests new Taiwan landing tactics in drills
24. Kim urges wider deployment of tactical nukes
25. South Korea repatriates six North Koreans
26. Taiwan candidates campaign on final day before votes
27. Bangladesh garment workers clash with police
28. Hasina sets 16 December return to Bangladesh
29. Indonesia arrests three over share manipulation
30. Nickel tycoon linked to treason probe; may have fled
31. Indonesia gold mine flood toll rises to 13
32. Indonesia daycare chief jailed nine years over abuse
33. Argentina bars central bank from printing money
34. Colombia halts bid to join BRICS bank
35. Floods leave parts of Ecuador under water
36. Brazilian footballer arrested in drug probe
37. Erdogan completes ratification of Mecca defence pact
38. EU fines three perfume makers $517m in cartel case
39. Germany arrests two over alleged synagogue plot
40. French cyber chief warns of 'unprecedented' threat
41. Italy's ex-police chief defends record in suicide note
42. UK MoD lacks emails for half its reservists
43. NHS boss warns of 'horrible spike' in flu
44. England seal T20 series lead in Brisbane
45. Europa League: Palace, Bournemouth win; Salah scores
46. MotoGP: Marquez to retire after final race of 2026
47. Depardieu ordered to stand trial for rape, assault
48. Gukesh draws second World Championship game
49. India women beat Japan 4-0 in hockey
50. WeSports to buy HSNG for SEK 600m

Every story happened, or was first reported, on 27 November 2026.
Full detail and per-story sources: [STORIES.md](STORIES.md).

Sources: Reuters, BBC News, Al Jazeera, AFP, Associated Press, Financial
Times, Xinhua, NPR, The Kyiv Independent, TBS News, Inderes, Jagran Josh,
10things.news, Daily Summary of World.

## License

MIT — see [LICENSE](LICENSE).
