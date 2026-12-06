# make-lxq-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Lxq516008/make-lxq-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Lxq516008/make-lxq-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One picture of the world's news on **Saturday 5 December 2026**. A dated
masthead sits above nine stories from seven regions and six fields: war,
law, markets, diplomacy, space and nature. Each story has a short headline
and one line of detail. The photographs are real, freely licensed images
(see below); every word is drawn by the script, so the text stays sharp and
correctly spelled.

![entry](entry.png)

## A note on the date

The contest opened at 08:00 Beijing time on 5 December, so the stories
available were the ones that happened on Friday 4 December and led the
Saturday news cycle. Most entries below were first reported on 4 December;
the image's footer says so. None of the nine is older than that.

## How it is made

- `art/` holds nine photographs from Wikimedia Commons, each freely licensed
  (public domain, CC0, CC BY 2.0/4.0 or CC BY-SA 3.0/4.0 — credited below).
- `generate_image.py` (Python 3 + Pillow, DejaVu fonts) crops each photo to
  its tile and draws every word itself. It writes a 1024×1024 JPEG named
  `entry.png` (the gate tells PNG from JPEG by the first bytes) of about
  350 KB.
- `main.ts` (Node 22, standard library only) copies `entry.png` to
  `/output/entry.png`, so every run gives the same bytes.

```sh
python3 generate_image.py                          # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts  # what the grader runs
```

## The nine stories (5 Dec 2026 news cycle) and sources

1. **Russia: a blast at the Sarov nuclear research centre kills five
   workers; officials say a gunpowder charge detonated at a conventional
   munitions workshop and radiation levels are normal.** The blast happened
   on Thursday evening and was reported on Friday.
   [CNN](https://www.cnn.com/2026/12/04/europe/fatalities-research-institute-russian-nuclear-center-intl) ·
   [Al Jazeera](https://www.aljazeera.com/amp/news/2026/12/4/five-staff-killed-in-incident-at-russian-nuclear-research-centre)
2. **Cuba: a small plane flies over Havana dropping leaflets calling for
   free elections; a Cuban military jet scrambles overhead and President
   Díaz-Canel denounces a "flagrant violation" of Cuban airspace.** Nobody
   has claimed the flight; the pilot later landed in Florida.
   [Al Jazeera](https://www.aljazeera.com/news/2026/12/4/mystery-planes-over-havana-what-happened-and-why-is-cuba-concerned) ·
   [CNN](https://www.cnn.com/2026/12/04/americas/cuba-jets-mystery-plane-intl-latam)
3. **USA: former national security adviser John Bolton is sentenced to six
   months in prison for mishandling classified material, plus a $2.25m fine;
   prosecutors had sought five years. He must report by 8 February.**
   [CNN](https://www.cnn.com/2026/12/04/politics/john-bolton-sentencing) ·
   [Associated Press](https://www.military.com/ex-trump-national-security-adviser-bolton-gets-6-months-in-prison-for-mishandling-classified-info)
4. **Indonesia: at least 62 people are killed in riots in Papua, police say
   on Friday; 69 injured and more than 11,000 evacuated. The unrest followed
   an attack on a Papuan student dormitory and false reports of deaths.**
   [Al Jazeera](https://www.aljazeera.com/news/2026/12/4/indonesian-police-report-at-least-62-people-killed-in-papua-unrest) ·
   [Nikkei Asia](https://asia.nikkei.com/spotlight/society/at-least-62-killed-in-indonesia-s-papua-riots-police-say)
5. **India: the Reserve Bank of India raises its repo rate by 50 basis points
   to 6%, its biggest hike since September 2022, as retail inflation breaches
   its 6% tolerance band.**
   [The Hindu](https://www.thehindu.com/business/Economy/rbi-mpc-monetary-policy-updates-december-4-2026/article71775878.ece) ·
   [Economic Times](https://economictimes.indiatimes.com/news/economy/policy/rbi-monetary-policy-december-2026-repo-rate-6-0-50bps-decision-mpc-meeting-sanjay-malhotra-key-announcements/articleshow/136439901.cms)
6. **Space: new details emerge that China fired a projectile from an orbiting
   satellite, Shiyan-33, at a missile launched from Earth in late October —
   the first known test of its kind. It is unclear whether it hit.**
   [Jerusalem Post / Reuters](https://www.jpost.com/international/article-917134)
7. **Hong Kong: pro-democracy activist Joshua Wong appeals the 10-year jail
   term he received in November for colluding with foreign forces; if it
   stands he is not due for release until late 2036.**
   [Hong Kong Free Press](https://hongkongfp.com/2026/12/04/jailed-hong-kong-activist-joshua-wong-files-appeal-against-10-year-national-security-sentence-for-foreign-collusion/) ·
   [Malay Mail / AFP](https://www.malaymail.com/news/world/2026/12/04/hong-kong-activist-joshua-wong-appeals-10-year-jail-sentence-for-collusion/245887)
8. **USA / Nature: the world's largest wildlife crossing opens over Highway
   101 near Los Angeles — a $114m, 1,250-foot bridge reconnecting mountain
   lion habitat in the Santa Monica Mountains.**
   [California Governor's Office](https://www.gov.ca.gov/2026/12/03/california-opens-worlds-largest-wildlife-crossing-delivering-on-governor-newsoms-promise-to-build-more-faster/) ·
   [AFP](https://jen.jiji.com/afp/20261203049659a/)
9. **North Korea: Kim Jong Un returns home by private train after his first
   state visit to China, which state media say put ties on a "higher stage"
   after talks with Xi Jinping.**
   [Yonhap](https://en.yna.co.kr/view/AEN20261204000453315) ·
   [Arab News / AFP](https://www.arabnews.com/world/kim-jong-un-returns-to-north-korea-after-china-trip-3015175)

## Photographs (all Wikimedia Commons, freely licensed)

- `sarov.png` — satellite view of Sarov, Russia. Public domain.
- `havana.jpg` — El Capitolio, Havana. CC BY-SA 3.0.
- `bolton.jpg` — John R. Bolton, official portrait. Public domain.
- `papua.jpg` — Jayapura, Papua, from the hills above the city. CC BY-SA 4.0.
- `mumbai.jpg` — Reserve Bank of India building, Mumbai. CC BY-SA 4.0.
- `satellite.jpg` — CubeSats ejected into Earth orbit from the ISS (NASA).
  Public domain.
- `hongkong.jpg` — Hong Kong night skyline. CC BY-SA 3.0.
- `cougar.jpg` — a puma (mountain lion). CC BY-SA 4.0.
- `train.jpg` — Pyongyang Railway Station. CC BY-SA 3.0.

## License

MIT, see [LICENSE](LICENSE).
