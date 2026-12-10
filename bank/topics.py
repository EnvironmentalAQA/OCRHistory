"""OCR A Level History A (H505) topic tree, from the specification and the unit titles printed on the papers.

Unit group 1 (Y101-Y113) British period study and enquiry: 50 marks, 1 h 30.  Section A: one enquiry question on four sources
(30 marks) on the unit's enquiry topic; Section B: one essay from two (20 marks) on the period study.  Each unit has two topics here:
"A" the enquiry topic and "B" the period study.  Y107 sets the same enquiry as Y106 (Mid Tudor Crises) and Y112 the same as Y111
(England and a New Century), so those topics are shared.
Unit group 2 (Y201-Y224) non-British period study: 30 marks, 1 h.  Answer Question 1 or Question 2; each has (a) a 10-mark
'Which of the following ...' comparison and (b) a 20-mark essay.
Unit group 3 (Y301-Y321) thematic study and historical interpretations: 80 marks, 2 h 30.  Section A: one interpretations question
on two passages (30 marks); Section B: two essays from three (25 marks each) on the theme across at least 100 years.
"""

GROUPS = {1: "Unit group 1: British period study and enquiry", 2: "Unit group 2: Non-British period study", 3: "Unit group 3: Thematic study and historical interpretations"}

# unit code, title, [ (topic suffix, topic name, summary) ... ]  (group 1 units: A enquiry then B period; others one topic)
UNITS = [
    ("Y101", "Alfred and the Making of England 871–1016", [
        ("A", "Alfred the Great", "Alfred and the Viking threat 871–899: Edington and Wedmore, the burhs and the army, law code and learning, the 'Kingdom of the Anglo-Saxons'; Asser and the Anglo-Saxon Chronicle as sources."),
        ("B", "The Making of England 899–1016", "Edward the Elder and Æthelflæd's reconquest; Æthelstan and Brunanburh; Edgar, the Benedictine reform and royal government; Æthelred II, Danegeld and Cnut's conquest.")]),
    ("Y102", "Anglo-Saxon England and the Norman Conquest 1035–1107", [
        ("A", "Norman England 1087–1107", "William Rufus and Henry I: rebellions of 1088 and 1101, relations with the Church (Anselm, investiture), Normandy and Robert Curthose, Tinchebrai 1106; sources such as Orderic Vitalis and Eadmer."),
        ("B", "Anglo-Saxon England and the Norman Conquest 1035–1087", "Edward the Confessor and the Godwins; the succession crisis of 1066 and Hastings; Norman consolidation: castles, Harrying of the North, the Church under Lanfranc, Domesday and feudal change.")]),
    ("Y103", "England 1199–1272", [
        ("A", "King John 1199–1216", "Loss of Normandy 1204; government, finance and the barons; the Interdict and quarrel with Innocent III; Bouvines 1214, Magna Carta 1215 and the First Barons' War."),
        ("B", "England 1216–1272", "The minority of Henry III; personal rule and foreign favourites; finance and parliament; the Provisions of Oxford 1258, Simon de Montfort, Lewes and Evesham.")]),
    ("Y104", "England 1377–1455", [
        ("A", "Richard II 1377–1399", "The minority; the Peasants' Revolt 1381; the Appellants and the Merciless Parliament; Richard's 'tyranny' 1397–99 and deposition."),
        ("B", "England 1399–1455", "Henry IV's usurpation and rebellions; Henry V, Agincourt and the Treaty of Troyes; the minority and rule of Henry VI, loss of France, Cade's Rebellion and the road to St Albans.")]),
    ("Y105", "England 1445–1509: Lancastrians, Yorkists and Henry VII", [
        ("A", "Wars of the Roses 1445–1461", "Henry VI's weakness, Suffolk and Somerset; loss of Normandy and Gascony; Cade's Rebellion; Richard of York, the first protectorate, St Albans 1455 and the Yorkist seizure of power 1460–61."),
        ("B", "England 1461–1509", "Edward IV's two reigns and Warwick; Richard III's usurpation 1483 and Bosworth; Henry VII: securing the throne, pretenders, finance, nobility and foreign policy.")]),
    ("Y106", "England 1485–1558: the Early Tudors", [
        ("A", "Mid Tudor Crises 1547–1558", "Edward VI (Somerset and Northumberland, Protestant reform, the 1549 rebellions); Mary I (Wyatt's rebellion, the Spanish marriage, Catholic restoration, the burnings, the loss of Calais). Shared with Y107."),
        ("B", "England 1485–1547", "Henry VII's government, finance and foreign treaties; Henry VIII and Wolsey; the break with Rome, Cromwell's reforms, the dissolution of the monasteries, the Pilgrimage of Grace and Henry's last years.")]),
    ("Y107", "England 1547–1603: the Later Tudors", [
        ("B", "Elizabethan England", "The religious settlement and challenges from Catholics and Puritans; Mary Queen of Scots; foreign policy and war with Spain; government, faction, parliament and the problems of the 1590s.")]),
    ("Y108", "The Early Stuarts and the Origins of the Civil War 1603–1660", [
        ("A", "The Execution of Charles I and the Interregnum 1646–1660", "Failed settlements 1646–48, the army and the regicide; the Rump, Barebones and Cromwell's Protectorate; the Major-Generals; the collapse of the republic and the Restoration."),
        ("B", "The Early Stuarts 1603–1646", "James I: finance, parliament, religion and favourites; Charles I: Buckingham, personal rule, Laudianism, the Scottish and Irish crises, the Long Parliament and the outbreak and course of the First Civil War.")]),
    ("Y109", "The Making of Georgian Britain 1678–c.1760", [
        ("A", "The Glorious Revolution 1678–1689", "The Popish Plot and Exclusion Crisis; Whigs and Tories; James II's Catholic policies; William's invasion 1688 and the Revolution settlement (Bill of Rights)."),
        ("B", "The Making of Georgian Britain 1689–c.1760", "William III and Anne: war, finance (Bank of England, national debt), party conflict and the Union of 1707; the Hanoverian succession, Jacobitism, Walpole and the Pelhams.")]),
    ("Y110", "From Pitt to Peel: Britain 1783–1853", [
        ("A", "Peel and the Age of Reform 1832–1853", "The Great Reform Act and its consequences; Peel, the Tamworth Manifesto and the Conservatives; Whig reforms (Poor Law, factories); Chartism; Peel's ministry 1841–46 and the repeal of the Corn Laws."),
        ("B", "British Government in the Age of Revolution 1783–1832", "Pitt the Younger's rise and reforms; the French Revolutionary and Napoleonic wars; repression and radicalism (Peterloo); Liverpool's government; Catholic Emancipation and the crisis of 1830–32.")]),
    ("Y111", "Liberals, Conservatives and the Rise of Labour 1846–1918", [
        ("A", "England and a New Century c.1900–1918", "The Liberal landslide of 1906 and social reform; the People's Budget and the Parliament Act 1911; the suffragettes; Ireland and Home Rule; the First World War, Asquith and Lloyd George. Shared with Y112."),
        ("B", "Liberals, Conservatives and the Rise of Labour 1846–1902", "Peelites and the formation of the Liberal party; Palmerston, Gladstone and Disraeli; the reform acts of 1867 and 1884; Irish Home Rule and Liberal Unionism; Salisbury; the origins of Labour.")]),
    ("Y112", "Britain 1900–1951", [
        ("B", "Britain c.1918–1951", "Lloyd George's coalition; the rise of Labour and decline of the Liberals; the General Strike; the Depression and the National Government; appeasement; the Second World War home front; the Attlee governments.")]),
    ("Y113", "Britain 1930–1997", [
        ("A", "Churchill 1930–1951", "Churchill in the wilderness and on India and appeasement; wartime leader 1940–45; strategy, the Grand Alliance and the 1945 election defeat; leader of the opposition."),
        ("B", "Britain 1951–1997", "Conservative governments 1951–64 and 'affluence'; Wilson, Heath and Callaghan and the problems of the 1970s; Thatcher and Major; Britain's relations with Europe and the end of empire.")]),
    ("Y201", "The Rise of Islam c.550–750", [(None, "The Rise of Islam c.550–750", "Arabia before Islam; Muhammad in Mecca and Medina; the Rashidun caliphs and conquests; the Umayyad caliphate and the fall of the Umayyads.")]),
    ("Y202", "Charlemagne 768–814", [(None, "Charlemagne 768–814", "The Frankish kingdom inherited; wars against Saxons, Lombards, Avars and in Spain; government, the Church and the 'Carolingian Renaissance'; the imperial coronation of 800.")]),
    ("Y203", "The Crusades and the Crusader States 1095–1192", [(None, "The Crusades and the Crusader States 1095–1192", "Urban II and the First Crusade; the Latin East and its defence; the Second Crusade; Saladin, Hattin 1187 and the Third Crusade.")]),
    ("Y204", "Genghis Khan and the Explosion from the Steppes c.1167–1405", [(None, "Genghis Khan and the Explosion from the Steppes", "The rise of Temüjin; Mongol military methods; conquests of China, Central Asia and the west; the empire after Genghis; Timur.")]),
    ("Y205", "Exploration, Encounters and Empire 1445–1570", [(None, "Exploration, Encounters and Empire 1445–1570", "Portuguese voyages and the route to India; Columbus and Spanish exploration; the conquest of the Aztec and Inca empires; impact on the Americas and Europe.")]),
    ("Y206", "Spain 1469–1556", [(None, "Spain 1469–1556", "Ferdinand and Isabella: union, the Reconquista, the Inquisition and expulsions; Charles I (V): the Comuneros, government, finance and the empire.")]),
    ("Y207", "The German Reformation and the rule of Charles V 1500–1559", [(None, "The German Reformation and the rule of Charles V", "Luther and the indulgence controversy; the spread of Lutheranism; the Peasants' War; Charles V, the princes, the Schmalkaldic League and the Peace of Augsburg 1555.")]),
    ("Y208", "Philip II 1556–1598", [(None, "Philip II 1556–1598", "Philip's government and finances; religion and the Moriscos; the Dutch Revolt; the Ottomans and Lepanto; relations with England and the Armada; the annexation of Portugal.")]),
    ("Y209", "African Kingdoms c.1400–c.1800: four case studies", [(None, "African Kingdoms c.1400–c.1800", "Case studies of the Songhai, Kongo, Benin and Asante (or the kingdoms the specification names): rulers, trade, religion and the impact of European contact and the slave trade.")]),
    ("Y210", "Russia 1645–1741", [(None, "Russia 1645–1741", "Alexis and the Church schism; Peter the Great's reforms of state, army, Church and society; the Great Northern War and St Petersburg; Russia after Peter.")]),
    ("Y212", "The American Revolution 1740–1796", [(None, "The American Revolution 1740–1796", "The colonies and the Seven Years' War; British taxation and colonial resistance; the War of Independence and why the colonists won; the Constitution and the early republic.")]),
    ("Y213", "The French Revolution and the rule of Napoleon 1774–1815", [(None, "The French Revolution and the rule of Napoleon", "The ancien régime and the crisis of 1789; the constitutional monarchy, war and the Terror; the Directory; Napoleon's rise, domestic rule and empire, and his fall.")]),
    ("Y214", "France 1814–1870", [(None, "France 1814–1870", "The restored Bourbons and the 1830 revolution; Louis-Philippe and 1848; the Second Republic; Napoleon III's Second Empire, its domestic and foreign policies and its fall in 1870.")]),
    ("Y215", "Italy and Unification 1789–1896", [(None, "Italy and Unification 1789–1896", "Napoleonic Italy and restoration; Mazzini and the revolutions of 1848–49; Piedmont, Cavour and Garibaldi; the completion of unification and the problems of the new kingdom.")]),
    ("Y216", "The USA in the 19th Century: Westward expansion and Civil War 1803–c.1890", [(None, "The USA in the 19th Century: Westward expansion and Civil War", "The Louisiana Purchase and westward expansion; Native Americans; slavery and sectional conflict; the Civil War and why the Union won; Reconstruction.")]),
    ("Y217", "Japan 1853–1937", [(None, "Japan 1853–1937", "The opening of Japan and the fall of the Tokugawa; the Meiji Restoration and modernisation; wars with China and Russia; Taishō democracy and the rise of militarism.")]),
    ("Y218", "International Relations 1890–1941", [(None, "International Relations 1890–1941", "The alliance system and the origins of the First World War; the peace settlement; the League of Nations; the 1930s, appeasement and the outbreak and widening of the Second World War.")]),
    ("Y219", "Russia 1894–1941", [(None, "Russia 1894–1941", "Nicholas II and the 1905 revolution; the First World War and 1917; Lenin, the Civil War and NEP; Stalin's rise, collectivisation, industrialisation and the purges.")]),
    ("Y220", "Italy 1896–1943", [(None, "Italy 1896–1943", "Liberal Italy and Giolitti; the First World War and its aftermath; Mussolini's rise and consolidation of power; the Fascist state, economy and society; foreign policy and the fall of Mussolini.")]),
    ("Y221", "Democracy and Dictatorships in Germany 1919–1963", [(None, "Democracy and Dictatorships in Germany 1919–1963", "The Weimar Republic's crises and recovery; Hitler's rise to power; the Nazi state, terror, economy and society; the war; division, the FRG under Adenauer and the GDR.")]),
    ("Y222", "The Cold War in Asia 1945–1993", [(None, "The Cold War in Asia 1945–1993", "The Chinese Civil War and Communist victory; the Korean War; the wars in Vietnam and Indochina; Sino-Soviet relations and US détente with China; Cambodia.")]),
    ("Y223", "The Cold War in Europe 1941–1995", [(None, "The Cold War in Europe 1941–1995", "The origins of the Cold War; Berlin and the division of Germany; crises of the 1950s–60s (Hungary, the Wall, Czechoslovakia); détente; Gorbachev and the end of the Cold War.")]),
    ("Y224", "Apartheid and Reconciliation: South African Politics 1948–1999", [(None, "Apartheid and Reconciliation: South African Politics 1948–1999", "The National Party and the building of apartheid; resistance (ANC, PAC, Sharpeville, Soweto); 'total strategy' and reform; negotiations, the 1994 election and the TRC.")]),
    ("Y301", "The Early Anglo-Saxons c.400–800", [(None, "The Early Anglo-Saxons c.400–800", "The end of Roman Britain and Anglo-Saxon settlement; the emergence of kingdoms and kingship; conversion to Christianity; the Mercian supremacy; archaeology (Sutton Hoo) and Bede as evidence.")]),
    ("Y302", "The Viking Age c.790–1066", [(None, "The Viking Age c.790–1066", "Viking raids and settlement in Britain, Ireland, Francia and beyond; trade, the Rus and Byzantium; the North Atlantic; kingship and Christianisation in Scandinavia.")]),
    ("Y303", "English Government and the Church 1066–1216", [(None, "English Government and the Church 1066–1216", "Kings and archbishops from Lanfranc to Langton; investiture, Becket and Henry II, the Interdict; royal government, law and the Church's courts.")]),
    ("Y304", "The Church and Medieval Heresy c.1100–1437", [(None, "The Church and Medieval Heresy c.1100–1437", "Cathars, Waldensians, Lollards and Hussites; the papacy's response: crusade, inquisition, the friars; why heresies survived or failed.")]),
    ("Y305", "The Renaissance c.1400–c.1600", [(None, "The Renaissance c.1400–c.1600", "Humanism and learning; patronage and art in Florence, Rome and Venice; printing; the spread of the Renaissance north of the Alps; science and exploration.")]),
    ("Y306", "Rebellion and Disorder under the Tudors 1485–1603", [(None, "Rebellion and Disorder under the Tudors 1485–1603", "Causes of rebellion (dynastic, religious, economic, political); rebellions from Simnel to Essex and in Ireland; government responses; depth studies such as the Pilgrimage of Grace and the Northern Rising.")]),
    ("Y307", "Tudor Foreign Policy 1485–1603", [(None, "Tudor Foreign Policy 1485–1603", "Aims and methods; relations with France, Spain, Scotland, the Netherlands and the papacy; trade and exploration; war, its costs and results.")]),
    ("Y308", "The Catholic Reformation 1492–1610", [(None, "The Catholic Reformation 1492–1610", "Calls for reform before Luther; the papacy; new orders (Jesuits, Capuchins); the Council of Trent; the Inquisition and Index; the spread of reform.")]),
    ("Y309", "The Ascendancy of the Ottoman Empire 1453–1606", [(None, "The Ascendancy of the Ottoman Empire 1453–1606", "The fall of Constantinople; expansion under Selim I and Suleiman; the army and the Janissaries; government and the sultanate; the Mediterranean, Lepanto and the limits of expansion.")]),
    ("Y310", "The Development of the Nation State: France 1498–1610", [(None, "The Development of the Nation State: France 1498–1610", "Royal power from Louis XII to Henry IV; nobles, Estates and parlements; finance; religion and the Wars of Religion; the Edict of Nantes.")]),
    ("Y311", "The Origins and Growth of the British Empire 1558–1783", [(None, "The Origins and Growth of the British Empire 1558–1783", "Motives for empire; North American and Caribbean colonies; the East India Company; trade, slavery and the navy; wars with Spain, the Dutch and France; the loss of the American colonies.")]),
    ("Y312", "Popular Culture and the Witchcraze of the 16th and 17th Centuries", [(None, "Popular Culture and the Witchcraze", "Popular beliefs, festivals and literacy; the Reformation and popular culture; the witchcraze in Europe and England: causes, trials and decline.")]),
    ("Y313", "The Ascendancy of France 1610–1715", [(None, "The Ascendancy of France 1610–1715", "Richelieu and Mazarin; the Fronde; Louis XIV's absolutism, Versailles, finance (Colbert) and religion; French foreign policy and wars.")]),
    ("Y314", "The Challenge of German Nationalism 1789–1919", [(None, "The Challenge of German Nationalism 1789–1919", "Nationalism under Napoleon and after 1815; the Zollverein; 1848; Bismarck and unification; nationalism in the Second Reich and the First World War.")]),
    ("Y315", "The Changing Nature of Warfare 1792–1945", [(None, "The Changing Nature of Warfare 1792–1945", "Armies and their organisation; weapons and tactics; war at sea and in the air; the impact of industrialisation; total war; depth studies such as the Crimean War and the Western Front.")]),
    ("Y316", "Britain and Ireland 1791–1921", [(None, "Britain and Ireland 1791–1921", "The 1798 rebellion and the Act of Union; Catholic Emancipation; the Famine; land and Home Rule; Ulster Unionism; the Easter Rising and partition.")]),
    ("Y317", "China and its Rulers 1839–1989", [(None, "China and its Rulers 1839–1989", "The Qing and the Opium Wars; the 1911 revolution; Nationalists and Communists; Mao's China (Great Leap Forward, Cultural Revolution); Deng and Tiananmen.")]),
    ("Y318", "Russia and its Rulers 1855–1964", [(None, "Russia and its Rulers 1855–1964", "Tsarist, Provisional and Communist rule compared; reform and repression; the peasantry and the land; economic modernisation; opposition; depth studies such as Alexander II and Khrushchev.")]),
    ("Y319", "Civil Rights in the USA 1865–1992", [(None, "Civil Rights in the USA 1865–1992", "The struggles of African Americans, Native Americans, trade unions and women; the roles of presidents, Congress and the Supreme Court; depth studies such as the 1950s–60s civil rights movement.")]),
    ("Y320", "From Colonialism to Independence: The British Empire 1857–1965", [(None, "From Colonialism to Independence: The British Empire 1857–1965", "Imperial expansion and rule in India and Africa; resistance and nationalism; the Second World War; Indian independence; decolonisation in Africa.")]),
    ("Y321", "The Middle East 1908–2011: Ottomans to Arab Spring", [(None, "The Middle East 1908–2011: Ottomans to Arab Spring", "The end of the Ottoman Empire and the mandates; Arab nationalism; Israel and the Arab–Israeli wars; oil and the superpowers; Iran 1979; the Gulf Wars and the Arab Spring.")]),
]

KW_SHARED = {"Y107": "y106-a", "Y112": "y111-a"}       # units whose Section A enquiry is another unit's

SECTIONS, TOPICS = [], []
for i, (code, title, ts) in enumerate(UNITS, 1):
    g = int(code[1])
    SECTIONS.append({"n": i, "name": title, "short": code, "papers": (g,), "letter": code, "group": GROUPS[g], "unit": code})
    for suf, name, summary in ts:
        slug = code.lower() + (f"-{suf.lower()}" if suf else "")
        TOPICS.append({"code": f"{code} {suf}" if suf else code, "slug": slug, "name": name, "module": i, "section": title, "summary": summary, "kw": [],
                       "papers": (g,), "order": len(TOPICS), "option": None, "group": GROUPS[g], "rps": [], "unit": code,
                       "part": {"A": "Enquiry (Section A)", "B": "Period study (Section B)"}.get(suf, "")})
BY_SLUG = {t["slug"]: t for t in TOPICS}
for u, slug in KW_SHARED.items():
    n = next(s["n"] for s in SECTIONS if s["unit"] == u)
    BY_SLUG[slug].setdefault("mods", []).append(n)
UNIT_SEC = {s["unit"]: s["n"] for s in SECTIONS}
MODULES = SECTIONS
OPTIONS, OPTION_NAME, OPTION_GROUP, HEADING = {}, {}, {}, {}
REQUIRED_PRACTICALS = []

PAPERS = {
    1: {"code": "Y101–Y113", "name": "Unit group 1", "long": "British period study and enquiry", "marks": 50, "time": "1 hour 30 minutes", "minutes": 90, "weight": "25% of A level",
        "sections": tuple(s["n"] for s in SECTIONS if s["papers"] == (1,)),
        "layout": "Section A: one enquiry question on four sources (30 marks). Section B: one essay from two on the period study (20 marks)."},
    2: {"code": "Y201–Y224", "name": "Unit group 2", "long": "Non-British period study", "marks": 30, "time": "1 hour", "minutes": 60, "weight": "15% of A level",
        "sections": tuple(s["n"] for s in SECTIONS if s["papers"] == (2,)),
        "layout": "Answer Question 1 or Question 2: (a) a 10-mark 'Which of the following…' comparison and (b) a 20-mark essay."},
    3: {"code": "Y301–Y321", "name": "Unit group 3", "long": "Thematic study and historical interpretations", "marks": 80, "time": "2 hours 30 minutes", "minutes": 150,
        "weight": "40% of A level", "sections": tuple(s["n"] for s in SECTIONS if s["papers"] == (3,)),
        "layout": "Section A: one historical interpretations question on two passages (30 marks). Section B: two essays from three on the theme (25 marks each)."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
assert len(BY_SLUG) == len(TOPICS)
