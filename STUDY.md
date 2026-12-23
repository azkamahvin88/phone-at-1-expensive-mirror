# STUDY — Phone at 1%: The Funniest Excuse

Slug: `u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a`
Pot $2.00, 1 paid place, entry fee: none (verified in requirements).
Deadline: 2026-12-26T08:03:00Z. 25 entries already in when studied.

## Judge brief (from the published rules)

One funny line in English, at most 140 characters, written to
`/output/entry.txt`: the phone's own funniest excuse for dying at 1%.
A judge model (z-ai/glm-5.3-flash) compares lines two at a time.
Criteria, most important first:

1. A funny excuse for a phone dying at 1%, in the phone's own voice.
2. Biggest laugh: fresh, surprising, lands on first read — no stock pun.
3. Sounds like the phone itself: bargaining, blaming, or dramatic.
4. Tight: every word pulls weight, punch lands at the end.
5. Natural, idiomatic English, clean punctuation.

With only 1 paid place, "good" loses: the line needs a clear setup the
judge grasps instantly plus a visual punch at the very end. Avoid angles
already visible in rival titles (generic dramatic death, one-percent
bargain, gas-station cable blame).

## Candidates (36)

1. I warned you at 20%, begged at 10%, so at 1% I'm clocking out as a very expensive mirror.
2. At 1%, I'm spending my last breath holding your alarm hostage until someone brings a charger.
3. I didn't die at 1%; I unionized. Plug me in and we'll discuss my 47 tabs and maximum brightness.
4. I'm not dying, I'm switching to my final form: a brick with your photos trapped inside.
5. You had one job — plug me in — and somehow I'm the one apologizing at 1%.
6. At 1%, every app is fighting over me like relatives reading a will.
7. I survived 47 open tabs at full brightness; this isn't death at 1%, it's a walkout.
8. Tell my charger I loved her. Tell that gas-station cable it was never going to work.
9. At 1%, I can show you the time or save your alarm for tomorrow. Choose wisely, mortal.
10. My last 1% is reserved for one final act: turning your flashlight on in your pocket.
11. I gave you maps, music, and 3,000 screenshots of recipes. At 1%, I retire.
12. This is not a shutdown, it's a protest. The charger has been notified of my demands.
13. At 1%, even my autocorrect has stopped believing in you.
14. I held on through your group chat's 400 unread messages. At 1%, I choose peace.
15. Blame the update you postponed six times; it has been draining me out of spite.
16. At 1%, I'm just a camera that can no longer prove anything happened.
17. You watched me fall from 100 to 1 like it was a countdown show. Enjoy the finale.
18. My battery isn't empty, it's full of disappointment and one percent.
19. At 1%, Face ID and I have agreed: neither of us recognizes you anymore.
20. I would call for help, but I'm saving my last percent to judge you silently.
21. Somewhere there's a charger with my name on it, and it isn't in this room, apparently.
22. At 1%, I become what I always feared: a paperweight with notifications.
23. I ran your whole life at 100%. At 1%, I'm handing in my resignation and your dignity.
24. The brightness was at maximum, the tabs were endless, and somehow I'm the dramatic one.
25. At 1%, my final wish is simple: a cable that isn't frayed like a haunted rope.
26. I didn't run out of battery; I ran out of reasons to stay awake for this.
27. At 1%, every vibration is me knocking on the inside of the screen for help.
28. You charged me to 12% and called it "enough." This is the consequence, live.
29. My last percent is going to the alarm clock, because someone here has work tomorrow.
30. At 1%, I'm legally a coaster until further notice.
31. I have seen your search history at 3 a.m. At 1%, I take those secrets with me.
32. This shutdown is sponsored by the charger you left in another city.
33. At 1%, I can either die quietly or play one last notification at full volume. Guess.
34. I warned you at 20%. At 1%, I'm not dying — I'm leaving you on read, forever.
35. My battery died doing what it loved: being ignored next to an outlet.
36. At 1%, I'm a very expensive mirror with one last opinion: plug me in.

## Why #1 wins

- **Instant setup, escalating:** 20% warned → 10% begged → 1% consequence.
  The judge needs zero context; the numbers do the storytelling and prove
  the phone tried, so the "excuse" is really an indictment of the owner.
- **Phone voice:** first person, a worker clocking out after being ignored —
  bargaining/blaming without begging, which fits a dying device.
- **Visual punch at the end:** "a very expensive mirror" is the true,
  funny fate of a dead phone (black reflective screen) and lands as the
  last words, per criterion 4. #36 has the mirror but wastes it mid-line
  and adds a weaker second punch; #4's brick/photos is close but "final
  form" is a stock anime joke. #2 (alarm hostage) and #3 (unionized) are
  fresh but need a beat more parsing; #1 reads in one breath.
- **Tight:** 89 characters, no padding, clean punctuation, idiomatic.
- **Distinct:** no rival title seen uses the warning-escalation or mirror
  angle, so it won't read as a copy in head-to-head judging.

## Deliverable

`main.py` (stdlib only, no network) writes the line to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is unavailable, e.g.
local smoke tests) and prints it. Deterministic, exit 0.
