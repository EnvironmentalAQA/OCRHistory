"""Fuller exam-focused notes for every H505 unit: what each question type rewards at Level 6, debates to build judgements on, and where
marks are lost.  Our own words.  These extend notes_y1/2/3 (build.py appends sections and mistakes to each topic's existing notes)."""
from gen.model import Note

G1A = ("Writing for Level 6 (Unit group 1, Section A enquiry, 30 marks)", [
    "Evaluate **every source in its historical context**: who wrote it, when, why and for whom, and how that affects what it says about the view.",
    "Group sources (for / against / mixed) rather than working A–B–C–D, and integrate own knowledge to test each one.",
    "Provenance must be used, not just stated – explain *why* a chronicler, charter or speech would say this.",
    "Reach a judgement on **how far** the sources support the view, weighing their reliability."])
G1B = ("Writing for Level 6 (Unit group 1, Section B essay, 20 marks)", [
    "A sustained argument with a judgement in the introduction and conclusion.",
    "Analyse the stated factor first, then weigh it against two or three others with precise evidence.",
    "Every paragraph ends with a mini-judgement linking back to the question.",
    "Use dates and specific examples – they separate Level 5 from Level 6."])
G2 = ("Writing for Level 6 (Unit group 2)", [
    "**(a) 10 marks:** analyse both factors with specific evidence, then **directly compare** them and say which mattered more and why.",
    "**(b) 20 marks:** a focused essay with a substantiated judgement; weigh the named factor against others.",
    "In (a) a link between the factors (one made the other possible) is a strong way to justify a judgement.",
    "Keep (a) to about 15 minutes – it is only 10 marks."])
G3 = ("Writing for Level 6 (Unit group 3)", [
    "**Interpretations (30 marks):** evaluate each passage's argument using your own detailed knowledge of the depth study; do not evaluate the historians' provenance.",
    "**Synoptic essays (25 marks):** cover the whole period and compare across it – similarity and difference, change and continuity, in every paragraph.",
    "Avoid period-by-period narratives; organise by factor or theme and range across the whole time span.",
    "Identify turning points and justify them – the strongest answers show *when* and *why* change happened."])


def N(topic, debates, mistake):
    g = G3 if topic.startswith("y3") else G2 if topic.startswith("y2") else G1A if topic.endswith("-a") else G1B
    return Note(topic, [g, ("Debates to build a judgement on", debates)], mistakes=[mistake])


D = {
    "y101-a": (["Alfred's reputation owes much to Asser and the Chronicle, both produced at his court.", "Reform or survival: were the burhs planned before 878 or a response to near-defeat?", "Alfred as 'king of the Anglo-Saxons' – the start of English unity or a West Saxon project?"], "Accepting Asser's portrait without considering its purpose."),
    "y101-b": (["Who 'made' England: Alfred, Edward and Æthelflæd, Æthelstan or Edgar?", "Was the English state strong (taxation, coinage) even under Æthelred II?", "The role of the Church in shaping royal ideology."], "Writing narrative instead of weighing kings against each other."),
    "y102-a": (["Was Rufus a tyrant or a capable soldier-king damned by monastic writers?", "Henry I's seizure of the throne in 1100 and his need to win support.", "The settlement of Church–state relations (London, 1107)."], "Forgetting the clerical bias of the chroniclers."),
    "y102-b": (["Was the Norman Conquest a decisive break or did Anglo-Saxon institutions survive?", "Harold's mistakes versus William's strengths at Hastings.", "How far the 'harrying of the north' secured Norman rule."], "Treating 1066 as the end of the story."),
    "y103-a": (["Was John a tyrant or a victim of circumstance (Philip II, Angevin debts)?", "Magna Carta: baronial self-interest or a statement of principle?", "Chroniclers like Wendover and Paris wrote with hostility after John's death."], "Using Matthew Paris as if he were a neutral witness."),
    "y103-b": (["The growth of parliament under Henry III.", "Simon de Montfort: reformer or ambitious magnate?", "Royal minority and the reissues of Magna Carta."], "Describing events of 1258–65 without explaining their significance."),
    "y104-a": (["Was Richard II a tyrant in 1397–99 or the victim of Lancastrian propaganda?", "The Peasants' Revolt (1381) and its effect on Richard's view of kingship.", "The Appellants and the Merciless Parliament (1388)."], "Relying on the Lancastrian record of the deposition uncritically."),
    "y104-b": (["Henry IV's insecure throne and rebellions.", "Henry V's success: real or short-lived?", "Henry VI's minority and the loss of France."], "Treating 1399–1455 as one story without turning points."),
    "y105-a": (["Henry VI's personal weakness versus 'overmighty subjects'.", "York's aims: reform or the crown?", "The role of Margaret of Anjou."], "Calling it all 'the Wars of the Roses' without precise chronology."),
    "y105-b": (["Edward IV's two reigns compared.", "Richard III: usurper or able king?", "Henry VII's security: bonds, pretenders, finance."], "Assuming Henry VII was secure from 1485."),
    "y106-a": (["Was there a 'mid-Tudor crisis' at all?", "Somerset and Northumberland compared.", "Mary I: failure or achievement (Church restoration, finance)?"], "Repeating the 'crisis' label without testing it."),
    "y106-b": (["Henry VII's consolidation.", "Wolsey's power and fall.", "The break with Rome: dynastic or religious?"], "Ignoring change over time between 1485 and 1547."),
    "y107-b": (["Elizabeth's religious settlement: compromise or Protestant?", "Threats: Catholic, Puritan, foreign.", "Faction and the later years."], "Treating Elizabeth's reign as uniformly successful."),
    "y108-a": (["Why no settlement 1646–49?", "Cromwell's aims as Protector.", "Why the Restoration in 1660?"], "Writing narrative without analysis of causes."),
    "y108-b": (["Long-term vs short-term causes of the Civil War.", "Charles I's personality.", "The role of religion."], "Ignoring Scotland and Ireland."),
    "y109-a": (["Whig vs revisionist views of the Glorious Revolution.", "James II's aims – absolutism or toleration?", "William's motives."], "Assuming the revolution was bloodless everywhere (Ireland, Scotland)."),
    "y109-b": (["Walpole's dominance.", "The Hanoverian succession and Jacobitism.", "Financial revolution."], "Forgetting the Jacobite threat."),
    "y110-a": (["Peel: statesman or party wrecker?", "The Tamworth Manifesto and modern conservatism.", "Repeal: principle or pragmatism?"], "Ignoring the Irish context."),
    "y110-b": (["Pitt's reforms and repression.", "Liberal Tories.", "The 1832 Reform Act's significance."], "Overstating the 1832 Act's democratic effect."),
    "y111-a": (["Liberal reforms: new Liberalism or pragmatism?", "The constitutional crisis 1909–11.", "Women's suffrage and the war's impact."], "Treating the war as the only cause of the 1918 franchise."),
    "y111-b": (["Gladstone vs Disraeli.", "The rise of Labour.", "Irish Home Rule splits."], "Ignoring change over the period."),
    "y112-b": (["The decline of the Liberals.", "Labour's rise.", "Attlee's achievements."], "Treating 1945 as inevitable."),
    "y113-a": (["Churchill in the 'wilderness years': prophet or maverick?", "Churchill's war leadership.", "Why defeated in 1945?"], "Hero-worship without evidence."),
    "y113-b": (["Post-war consensus: real or myth?", "Thatcherism's impact.", "Decline or prosperity?"], "Assuming consensus without testing it."),
}
Y2 = {
    "y201": ["Speed of the Arab conquests: the unity and zeal created by Islam, or the exhaustion of Byzantium and Persia after 602–628?", "The origins of the Sunni–Shia split: a dispute over succession that became religious after Karbala (680).", "Were the Umayyads builders of an Islamic state (Abd al-Malik's coinage, the Dome of the Rock) or an Arab kingdom that alienated the mawali?"],
    "y202": ["Charlemagne's government: genuine institutions (missi, capitularies) or rule resting on his personal power and constant war?", "The coronation of 800: Leo III's need for protection or Charlemagne's ambition? Einhard claims reluctance.", "Was the Carolingian Renaissance religious reform first, with political benefits second?"],
    "y203": ["Crusader motives: piety and remission of sins versus land and wealth – Riley-Smith stresses religion.", "Why the First Crusade succeeded: Muslim disunity or crusader determination at Antioch?", "Saladin's victory in 1187: his unification of Egypt and Syria or crusader divisions at Hattin?"],
    "y204": ["Mongol success: Genghis Khan's leadership and meritocracy, or cavalry tactics and the weakness of settled states?", "Destruction or connection: the Pax Mongolica and trade along the Silk Road.", "How Mongol rule adapted to conquered peoples (taxation, religious tolerance)."],
    "y205": ["Motives for exploration: religion, trade and prestige weighed against each other.", "Portuguese sea-borne trading empire compared with the Spanish land empire in the Americas.", "Impact of encounters: disease, conquest and resistance (Aztecs, Incas)."],
    "y206": ["How far Ferdinand and Isabella created a united Spain or a union of crowns.", "The Inquisition and expulsion of the Jews (1492): unity through religion.", "Charles V's inheritance: strength or burden (Comuneros revolt 1520–21)?"],
    "y207": ["Why Luther survived: princely protection, printing and Charles V's distractions (France, the Ottomans).", "Was the Reformation spread by ideas or by politics?", "The Peace of Augsburg (1555): defeat for Charles V?"],
    "y208": ["Philip II's government: hard-working bureaucrat or rigid, slow 'paper king'?", "Causes of the Dutch Revolt: religion, taxation or Spanish centralisation?", "Why the Armada failed: English tactics, weather or Spanish planning?"],
    "y209": ["Trade and state formation: gold, slaves and firearms in the growth of Asante, Dahomey and others.", "The impact of the Atlantic slave trade on African societies.", "African agency: states chose how to deal with Europeans."],
    "y210": ["Peter the Great's reforms: revolution or continuation of his predecessors' changes?", "Westernisation: how deep did it go beyond the elite?", "The Great Northern War: Russian strength or Swedish overreach?"],
    "y212": ["Causes of the Revolution: British taxation and control or colonial ideology?", "Why the colonists won: French alliance, British mistakes or Washington's leadership?", "The Constitution: a radical or conservative settlement?"],
    "y213": ["Causes of the French Revolution: financial crisis, ideas or social tension?", "The Terror: response to war and crisis or product of revolutionary ideology?", "Napoleon: heir to the Revolution or its betrayer?"],
    "y214": ["Why the Bourbon restoration failed in 1830.", "The July Monarchy: a bourgeois regime that ignored social change.", "Napoleon III: authoritarian moderniser or adventurer?"],
    "y215": ["Cavour or Garibaldi: diplomacy or popular nationalism?", "The importance of foreign help (France 1859, Prussia 1866 and 1870).", "Was unification 'completed'? The southern question and the papacy."],
    "y216": ["Causes of the Civil War: slavery, states' rights or westward expansion?", "Union victory: resources or leadership?", "Reconstruction: why it failed to secure rights for freedmen."],
    "y217": ["Meiji modernisation: Western borrowing or Japanese tradition adapted?", "The rise of militarism in the 1930s: depression, army factions, weak politics.", "Expansion: Korea, Manchuria, China."],
    "y218": ["Causes of the First World War: German aims (Fischer) or shared responsibility?", "Versailles: too harsh or too weak?", "Appeasement: guilty men or realistic policy?"],
    "y219": ["1905 and 1917: why the Tsarist regime survived one revolution but not the other.", "Lenin's or Stalin's Russia: continuity or break?", "Collectivisation and industrialisation: success at what cost?"],
    "y220": ["Mussolini's rise: fear of socialism or liberal Italy's weaknesses?", "How totalitarian was the Fascist state?", "Foreign policy: opportunism or a plan?"],
    "y221": ["Weimar's failure: structural flaws or economic crises?", "Nazi rule: consent or terror?", "The two Germanies after 1949 compared."],
    "y222": ["Korean War origins: Kim Il-sung's initiative or superpower rivalry?", "US failure in Vietnam: military tactics or political weakness?", "The Sino-Soviet split and its effects on the Cold War in Asia."],
    "y223": ["Origins of the Cold War: orthodox, revisionist and post-revisionist views.", "Détente: a genuine thaw or management of rivalry?", "End of the Cold War: Gorbachev, Reagan or economics?"],
    "y224": ["Why apartheid was established: ideology, economics or fear?", "Resistance: non-violence to armed struggle.", "End of apartheid: internal pressure or international?"],
}
Y3 = {
    "y301": ["Mass migration or elite takeover? DNA, archaeology and Gildas compared.", "How Christianity changed kingship and law.", "Overlordship: Northumbria, then Mercia."],
    "y302": ["Raiders or traders and settlers? Monastic sources stress destruction.", "The impact of settlement on language, towns and law.", "Viking states in Scandinavia, England, Normandy and Ireland."],
    "y303": ["The growth of royal government: exchequer, sheriffs, justices.", "Church–state conflict: investiture, Becket, the Interdict.", "Henry II as founder of common law or continuer of Henry I?"],
    "y304": ["Why some heresies spread: local support, Church failings, protection by lords.", "Church responses: persuasion, crusade, inquisition.", "Lollards and Hussites compared."],
    "y305": ["The role of patronage: the Medici, the papacy, princes.", "Humanism and the classical revival.", "How the Renaissance spread north of the Alps."],
    "y306": ["Causes of rebellion: religion, economics, faction, dynastic claims.", "Government responses: concession and repression.", "Why most Tudor rebellions failed."],
    "y307": ["Aims: security, dynasty, glory, religion – how the balance changed.", "Relations with France, Spain and Scotland.", "Successes and failures across the period."],
    "y308": ["Counter-Reformation or Catholic Reformation – reaction or renewal?", "The role of the Jesuits and the Council of Trent.", "Papal leadership and its limits."],
    "y309": ["Sultans as the key to success: Mehmed II, Selim I, Suleiman.", "The military system: janissaries, timars.", "Was there decline after Suleiman?"],
    "y310": ["Growth of royal power under Francis I and Henry II.", "The Wars of Religion as a crisis of the state.", "Henry IV's restoration of order."],
    "y311": ["Trade, settlement and war as drivers of empire.", "Mercantilism and the chartered companies.", "The loss of America and its meaning."],
    "y312": ["Causes of the witchcraze: religious change, war, social tension.", "Why trials declined: legal reform, scepticism.", "Popular culture and elite fears."],
    "y313": ["Richelieu and Mazarin as founders of French power.", "Louis XIV: absolutism in theory and practice.", "Wars and their cost."],
    "y314": ["Cultural vs political nationalism.", "Prussia's role.", "Unification and its legacy to 1919."],
    "y315": ["Technology vs tactics as drivers of change.", "Total war: when did it arrive?", "Leadership and command."],
    "y316": ["The Act of Union and its consequences.", "Land and religion in nationalism.", "Constitutional vs physical-force nationalism."],
    "y317": ["Qing decline: internal rebellion or foreign pressure?", "Mao's rule: continuity with imperial China?", "Deng's reforms: break or continuity?"],
    "y318": ["Continuity in Russian rule: autocracy, repression.", "Reform from above: Alexander II, Lenin's NEP, Khrushchev.", "Peasants and the state."],
    "y319": ["Federal government vs local activism as driver of change.", "The Supreme Court's role.", "Different groups: African Americans, Native Americans, women."],
    "y320": ["Nationalism vs British weakness as cause of decolonisation.", "Different paths: India, Kenya, Malaya.", "The role of the world wars."],
    "y321": ["Ottoman collapse and the mandate system.", "Oil and Western interests.", "Nationalism, Islamism and the Arab Spring."],
}
for t, deb in Y2.items():
    D[t] = (deb, "Not comparing the two factors directly in the (a) question.")
for t, deb in Y3.items():
    D[t] = (deb, "Writing period-by-period instead of comparing across the whole period.")

NOTES = [N(t, d, m) for t, (d, m) in D.items()]
MCQS = []
