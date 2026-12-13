"""A* deep dives for OCR A-level History A (H505): data-led animations, synoptic overviews and
annotated answers in the style each unit group rewards."""
from _svg import *


# ---------- Y221 Weimar: depression and the Nazi vote ----------
_YRS = [1928, 1929, 1930, 1931, 1932]
_UNEMP = [1.4, 1.9, 3.1, 4.5, 5.6]          # registered unemployed, millions (annual averages, approx.)
_ELEC = [("May 1928", 1928.4, 2.6, 10.6), ("Sep 1930", 1930.7, 18.3, 13.1),
         ("Jul 1932", 1932.55, 37.3, 14.3), ("Nov 1932", 1932.85, 33.1, 16.9)]
X0, X1, Y0 = 90, 720, 330


def _x(year):
    return X0 + (year - 1927.8) / (1933.4 - 1927.8) * (X1 - X0)


def _yu(m):
    return Y0 - m / 7 * 260


def _yv(p):
    return Y0 - p / 50 * 260


WEIMAR = svg(840, 400,
    axes(X0, Y0, X1, 50, "", "Unemployed (millions)", [(_x(y + 0.5), str(y)) for y in _YRS] + [(_x(1933.2), "1933")],
         [(_yu(m), str(m)) for m in (0, 2, 4, 6)]),
    *[text(X1 + 40, _yv(p), f"{p}%", 11, cls="mu") for p in (0, 20, 40)],
    text(X1 + 80, 190, "Vote share", 12, cls="mu", transform=f"rotate(90 {X1 + 80} 190)"),
    *[g(f'<rect x="{_x(y) + 12}" y="{_yu(u)}" width="{_x(y + 1) - _x(y) - 24}" height="{Y0 - _yu(u)}" fill="{C["grey"]}" fill-opacity=".35"/>',
        text(_x(y + 0.5), Y0 + 32, f"{u}m jobless", 11, weight="700", fill=C["grey"]), s=1 if y < 1930 else (2 if y < 1931 else 3)) for y, u in zip(_YRS, _UNEMP)],
    g(path("M" + " L".join(f"{_x(t):.0f},{_yv(v):.0f}" for _, t, v, _k in _ELEC[:2]), "#6b4f1d", 3), s=2),
    g(path("M" + " L".join(f"{_x(t):.0f},{_yv(v):.0f}" for _, t, v, _k in _ELEC[1:3]), "#6b4f1d", 3), s=3),
    g(path("M" + " L".join(f"{_x(t):.0f},{_yv(v):.0f}" for _, t, v, _k in _ELEC[2:]), "#6b4f1d", 3), s=4),
    g(path("M" + " L".join(f"{_x(t):.0f},{_yv(k):.0f}" for _, t, _v, k in _ELEC), "red", 2, dash="6 4"),
      text(_x(1932.85) + 8, _yv(16.9) + 14, "KPD", 12, "start", weight="700", fill=C["red"]), s=5),
    *[g(circle(_x(t), _yv(v), 6, "#6b4f1d", fo=1), text(_x(t) + (0 if i < 3 else 10), _yv(v) - 16, f"NSDAP {v}%", 12, "middle" if i < 3 else "start",
        weight="700", fill="#6b4f1d"), s=[1, 2, 3, 4][i]) for i, (_, t, v, _k) in enumerate(_ELEC)],
    g(line(_x(1933.08), Y0, _x(1933.08), 60, "purple", 2, dash="5 4", arrow=False),
      text(_x(1933.08) - 6, 70, "30 Jan 1933: Hitler appointed", 12, "end", weight="700", fill=C["purple"]), s=6),
)
WEIMAR_CAPS = [
    "<b>1928</b>: the ‘Golden Years’. The Nazis win just <b>2.6%</b> of the vote. Any explanation of Hitler's rise has to explain this low starting point.",
    "<b>1929–30</b>: the Wall Street Crash ends US loans; unemployment climbs past 3 million. The grand coalition collapses over unemployment insurance (March 1930) and Brüning governs by <b>Article 48</b> decree. In September 1930 the Nazi vote leaps to <b>18.3%</b>.",
    "<b>1931–32</b>: deflation deepens the slump. In July 1932 the Nazis become the largest party with <b>37.3%</b>, drawing protestant, rural and middle-class voters, not mainly the unemployed.",
    "<b>November 1932</b>: the Nazi vote <b>falls to 33.1%</b>, with debts and a sense that the movement had peaked. A key point for essays: the Nazis did not vote themselves into power.",
    "Meanwhile the <b>KPD</b> rose every election (16.9% by November 1932). Fear of communism pushed elites and middle-class voters towards the right, and divided the left (the SPD and KPD would not cooperate).",
    "<b>January 1933</b>: Hitler is appointed through <b>‘backstairs intrigue’</b> by Papen, Hindenburg's circle and conservative elites who thought they could control him. Judgement: the depression created the opportunity, but elite decisions converted it into power.",
]


# ---------- Y219 Russia: why 1905 survived and 1917 did not ----------
_ROWS = [
    ("Army", "Mostly loyal; brought back from Manchuria to crush risings", "Petrograd garrison mutinies (27 Feb)", ),
    ("War", "Ended by Treaty of Portsmouth (Sep 1905)", "Ongoing; millions of casualties; Tsar at front since 1915"),
    ("Concessions", "October Manifesto splits liberals from radicals", "None in time; Duma leaders turn against Tsar"),
    ("Opposition", "Divided: liberals, workers, peasants act separately", "Elites, generals and Duma all abandon Nicholas"),
    ("Outcome", "Regime survives; Stolypin repression", "Abdication, 2 March 1917"),
]


def _rrow(i, f, a, b):
    y = 90 + i * 56
    return g(text(110, y, f, 13, "end", weight="700"),
             box(300, y, 330, 46, a, "green", 11.5), box(660, y, 330, 46, b, "red", 11.5), s=i + 1)


RUSSIA = svg(840, 380,
    text(300, 40, "1905: Tsarism survives", 15, weight="700", fill=C["green"]),
    text(660, 40, "1917: Tsarism collapses", 15, weight="700", fill=C["red"]),
    *[_rrow(i, *r) for i, r in enumerate(_ROWS)],
)
RUSSIA_CAPS = [
    "<b>The army</b> is the decisive difference. In 1905 most units stayed loyal and the Semenovsky Guards crushed the Moscow rising in December. In 1917 the Petrograd garrison joined the crowds.",
    "<b>War</b>: defeat by Japan was humiliating but short and far away; Witte negotiated peace. The First World War was total, and after 1915 Nicholas, as commander-in-chief, was personally blamed.",
    "<b>Concessions</b>: the October Manifesto gave liberals what they wanted and split the opposition. In 1917 there was no comparable concession, and even the Duma's Progressive Bloc had turned against the Tsar.",
    "<b>Opposition</b>: in 1905 the risings were uncoordinated. In 1917 the regime lost its own supporters: generals advised abdication.",
    "<b>Judgement for an (a) question</b>: explain both factors, then link them. The army's loyalty in 1905 depended partly on the war ending; by 1917 the war had destroyed it. The factors interact, which lets you justify which was more important.",
]


# ---------- Y306 Tudor rebellions: the whole period at a glance ----------
_REB = [
    (1487, "Simnel", "dynastic", 8), (1489, "Yorkshire", "tax", 4), (1497, "Cornish", "tax", 15),
    (1497.6, "Warbeck", "dynastic", 3), (1536.8, "Pilgrimage of Grace", "religion", 30),
    (1549, "Western", "religion", 6), (1549.6, "Kett's", "economic", 16), (1553.5, "Northumberland", "dynastic", 3),
    (1554.1, "Wyatt", "faction", 3), (1569.9, "Northern Rising", "religion", 6), (1601.1, "Essex", "faction", 0.3),
]
_LANES = ["dynastic", "tax", "religion", "economic", "faction"]
_COL = dict(dynastic="purple", tax="orange", religion="blue", economic="green", faction="red")


def _rx(y):
    return 140 + (y - 1485) / (1603 - 1485) * 650


def _ly(cause):
    return 75 + _LANES.index(cause) * 56


def _reb(yr, name, cause, size):
    r = 5 + size ** 0.5 * 3.2
    yy = _ly(cause)
    step = 1 if yr < 1510 else (2 if yr < 1547 else (3 if yr < 1559 else 4))
    pos = dict(Warbeck="right", Kett_s="right", Wyatt="right", **{"Kett's": "right", "Northern Rising": "right", "Yorkshire": "below", "Western": "below"}).get(name, "above")
    c = C[_COL[cause]]
    lab = {"right": text(_rx(yr) + r + 6, yy, name, 11, "start", weight="700", fill=c),
           "above": text(_rx(yr), yy - r - 10, name, 11, weight="700", fill=c),
           "below": text(_rx(yr), yy + r + 12, name, 11, weight="700", fill=c)}[pos]
    return g(circle(_rx(yr), yy, r, _COL[cause], fo=0.35), lab, s=step)


TUDOR = svg(840, 390,
    *[g(line(130, _ly(k), 800, _ly(k), "grey", 1, dash="3 5", arrow=False), text(120, _ly(k), k, 12, "end", weight="700", fill=C[c]))
      for k, c in _COL.items()],
    line(130, 330, 800, 330, "ink", 1.5, arrow=False),
    *[g(line(_rx(y), 325, _rx(y), 335, "ink", 1, arrow=False), text(_rx(y), 347, str(y), 11, cls="mu")) for y in (1485, 1509, 1547, 1558, 1603)],
    *[text((_rx(a) + _rx(b)) / 2, 372, n, 12, weight="700") for a, b, n in
      ((1485, 1509, "Henry VII"), (1509, 1547, "Henry VIII"), (1547, 1558, "Mid-Tudor"), (1558, 1603, "Elizabeth I"))],
    text(800, 22, "Circle size ≈ number of rebels", 11, "end", cls="mu"),
    *[_reb(*r) for r in _REB],
)
TUDOR_CAPS = [
    "<b>Henry VII</b>: dynastic threats (pretenders Simnel and Warbeck) and tax revolts. The Battle of Stoke (1487) was the last real challenge to the throne in battle.",
    "<b>Henry VIII</b>: one huge rising. The Pilgrimage of Grace (c.30,000) combined religion (dissolution of the monasteries), economic grievances and faction, and was ended by promises, then executions.",
    "<b>Mid-Tudor crisis?</b> 1549 saw two major risings in one summer (religious in the West, agrarian in Norfolk), then the succession crisis of 1553 and Wyatt (1554). Yet the monarchy survived each one.",
    "<b>Elizabeth</b>: risings in England get smaller and more factional (Northern Rising 1569, Essex 1601 with a few hundred men), while the real threat shifts to Ireland (Tyrone, 1594–1603). <b>Synoptic judgement</b>: threat declined over time in England as the Crown's authority, the gentry's loyalty and local government strengthened.",
]


# ---------- Y113 A Churchill: source enquiry ----------
DEEP = [
    dict(topic="y221", title="Depression, votes and the ‘backstairs intrigue’",
         intro="For a (b) essay on why Hitler came to power, the strongest judgements use <b>precise data</b> to weigh long-term weaknesses, the depression and elite decisions. Step through the figures.",
         blocks=[
             ("anim", "Unemployment and the Nazi vote, 1928–33", WEIMAR, WEIMAR_CAPS),
             ("model", "Which of the following was more important in Hitler becoming Chancellor in January 1933? (i) The Depression (ii) The actions of the conservative elites", 10, [
                 "Explains the Depression with specific evidence: unemployment over 5 million, Nazi vote from 2.6% (1928) to 37.3% (July 1932).",
                 "Explains its limit: the Nazi vote fell in November 1932, so the Depression alone did not deliver power.",
                 "Explains elites' role with specifics: Hindenburg, Papen and Schleicher; government by Article 48 since 1930; the Papen–Hitler deal of January 1933.",
                 "Explains why elites acted: fear of the KPD, desire for an authoritarian government with mass backing.",
                 "<b>Directly compares</b>: the Depression created the mass support that made Hitler worth recruiting, but elites chose to appoint him when his movement was declining.",
                 "Reaches a supported judgement: the elites were the more <b>immediate</b> and decisive factor, because they turned a weakening electoral position into office.",
             ], "Level 6 needs both factors analysed with precise evidence and an explicit comparison, not two separate mini-essays."),
             ("pitfalls", ["Claiming Hitler was ‘elected’ chancellor.", "Treating the unemployed as the main Nazi voters (they tended to vote KPD).", "Listing Weimar's problems from 1919 without linking them to 1933."]),
         ]),
    dict(topic="y219", title="1905 vs 1917: why one revolution failed",
         intro="A classic (a) and (b) theme. Comparing the two revolutions side by side shows which factors were <b>necessary</b> for the regime to fall.",
         blocks=[
             ("anim", "Side-by-side comparison", RUSSIA, RUSSIA_CAPS),
             ("timeline", [("Jan 1905", "Bloody Sunday: troops fire on Gapon's petitioners"), ("Oct 1905", "General strike; October Manifesto promises a Duma"),
                           ("1906–11", "Stolypin: repression (‘Stolypin's necktie’) and land reform"), ("Sep 1915", "Nicholas takes command at the front"),
                           ("Feb 1917", "Bread riots, strikes, garrison mutiny; Nicholas abdicates (2 March)"), ("Oct 1917", "Bolsheviks seize power from the Provisional Government")]),
             ("tip", "Keep the (a) answer to about 15 minutes: two developed paragraphs and a third that compares and links the factors. A one-line conclusion does not count as comparison."),
         ]),
    dict(topic="y306", title="Tudor rebellions across the whole period",
         intro="Synoptic essays (25 marks) must range across <b>1485 to 1603</b>. Use this overview to compare causes, scale and outcome across reigns, then organise essays by theme rather than by monarch.",
         blocks=[
             ("anim", "Rebellions by date, size and main cause", TUDOR, TUDOR_CAPS),
             ("table", ["Theme", "Continuity", "Change", "Turning point"], [
                 ["Causes", "Economic grievance appears throughout (1489, 1497, 1549)", "Dynastic threats end after Warbeck; religion dominates 1536–69", "1536: the Reformation makes religion a cause"],
                 ["Threat", "Most rebels claimed loyalty to the monarch", "Only the Cornish (1497) and Wyatt (1554) marched on London", "1569: last major noble rising in England"],
                 ["Response", "Mix of negotiation then punishment", "Lord Lieutenants and militia strengthen local control", "1549: the failures of Somerset's government"],
             ]),
             ("essay", "‘Religion was the main cause of rebellion in the Tudor period.’ How far do you agree? (Opening and one paragraph)", [
                 ("Religion was the most important cause of rebellion only between 1536 and 1569; across the whole period, economic grievance was the more persistent cause, and religion mattered most when it combined with it.", "A synoptic thesis that sets a time frame and a judgement in the first sentence."),
                 ("The Pilgrimage of Grace (1536) and the Western Rebellion (1549) show religion as a mobilising cause: both responded to Reformation changes (the dissolution, the 1549 Prayer Book). Yet economic concerns ran alongside it in 1536 (the Subsidy, enclosure), just as they drove the Yorkshire (1489) and Cornish (1497) tax rebellions under Henry VII and Kett's rebellion in 1549.", "Ranges across the period within one paragraph, comparing similar examples from different reigns."),
                 ("Religion's role then declined: the Northern Rising (1569) mixed Catholicism with noble faction, and the Essex rising (1601) was purely factional. This suggests religion was a powerful cause in the decades of rapid Reformation change, but not a constant one.", "Identifies change over time and a turning point, the hallmark of Level 5 synoptic answers."),
             ], "Synoptic marks reward comparisons across the period in every paragraph, not reign-by-reign narrative."),
         ]),
    dict(topic="y113-a", title="Evaluating a source in context: Churchill and Munich",
         intro="The Section A enquiry rewards using <b>provenance and context</b> to judge how far a source supports a view. Here is how a top-band answer handles one source.",
         blocks=[
             ("flow", ["Content: what does the source say about the view?", "Provenance: who, when, why, for whom?", "Context: what was happening that shapes it?", "Own knowledge: does the evidence support or undercut it?", "Weight: how far does this source support the view?"]),
             ("essay", "Using the sources in their historical context, assess how far they support the view that Churchill was right about the dangers of appeasement. (Treatment of one source)", [
                 ("Churchill's speech to the Commons on 5 October 1938 strongly supports the view, condemning Munich as <i>“a total and unmitigated defeat”</i> and warning that it was only the beginning.", "Content clearly linked to the view in the question."),
                 ("However, its provenance limits its value as proof of foresight: Churchill was a backbencher in the ‘wilderness’, at odds with the leadership over India since 1931, and the speech was a political attack made to a House that had just cheered Chamberlain's return.", "Provenance is <b>used</b>, not just stated: purpose and audience explain the tone."),
                 ("Context partly vindicates him: within six months Germany occupied the rest of Czechoslovakia (March 1939), proving Hitler's promises worthless. Yet Chamberlain's defenders argue Munich bought a year for rearmament, especially of fighter aircraft, so the speech supports the view about Hitler's aims more securely than it supports Churchill's case that Britain should have fought in 1938.", "Own knowledge tests the claim in both directions and refines the judgement."),
             ], "Level 6: every source is evaluated in its context, and the answer reaches a judgement on the view rather than on each source in isolation."),
         ]),
]
