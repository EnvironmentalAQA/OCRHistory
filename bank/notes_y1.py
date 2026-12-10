"""Revision notes and quick checks for Unit group 1 (British period studies and enquiries)."""
from bank.notekit import Kit

T = Kit()
NOTES, MCQS = T.NOTES, T.MCQS
EA = ["Section A: one 30-mark enquiry – use four sources in their historical context to assess how far they support a view.",
      "Evaluate each source's provenance (author, date, purpose, audience, tone) against your own knowledge; group sources for and against; reach a judgement.",
      "Do not write a separate essay from own knowledge: knowledge is credited when it tests what the sources say."]
EB = ["Section B: answer one of two 20-mark essays (AO1) on the period study.",
      "Reward goes to analysis with a sustained argument and a judgement weighed throughout – not narrative.",
      "Plan three or four factors, compare them, and decide which mattered most and why."]
MA = ["Paraphrasing sources without evaluating their provenance.", "Treating a source as unreliable just because it is biased – bias can still be useful evidence.",
      "Ignoring the view in the question or not reaching a final judgement."]
MB = ["Narrating events in order instead of answering the question.", "Listing factors without weighing them against each other.", "Ending without a clear judgement."]

T("y101-a", "Alfred (871–899) saved Wessex from the Viking 'great army', rebuilt its defences and laid the ideological foundations of an English kingdom.",
  [("871", "Alfred becomes king of Wessex after a year of battles against the great army"), ("878", "Viking surprise attack at Chippenham; Alfred retreats to Athelney"),
   ("878", "Alfred defeats Guthrum at Edington; Guthrum is baptised"), ("c.886", "Alfred occupies London and agreement with Guthrum defines the Danelaw"),
   ("892–896", "renewed Viking invasions defeated by burhs and the divided fyrd"), ("893", "Asser writes his Life of King Alfred"), ("899", "death of Alfred")],
  [("Themes", ["Military reform: burhs (Burghal Hidage), the fyrd in rotation, ships.", "Learning and religion: translations, the Pastoral Care preface, law code.",
               "Kingship: Anglo-Saxon identity, alliance with Mercia through Æthelflæd and Æthelred."])], EA, MA)
T("y101-b", "From 899 to 1016 Alfred's successors conquered the Danelaw and created a single English kingdom, which then fell to Danish conquest under Æthelred II.",
  [("899", "Edward the Elder succeeds Alfred"), ("918", "death of Æthelflæd, Lady of the Mercians"), ("927", "Æthelstan takes York"),
   ("937", "Æthelstan wins the battle of Brunanburh"), ("954", "Eric Bloodaxe expelled; end of the Viking kingdom of York"),
   ("973", "Edgar's coronation at Bath"), ("991", "battle of Maldon; first large Danegeld"), ("1002", "St Brice's Day massacre"),
   ("1013", "Swein Forkbeard conquers England"), ("1016", "Cnut becomes king of all England")],
  [("Themes", ["Unification: conquest, shires and hundreds, coinage reform, law codes.", "Church: the Benedictine reform of Dunstan, Æthelwold and Oswald.",
               "The second Viking age: why Æthelred's rule collapsed."])], EB, MB)
T("y102-a", "William Rufus (1087–1100) and the early years of Henry I (1100–1107) secured the Norman settlement and the union of England and Normandy.",
  [("1087", "death of William I; William Rufus crowned"), ("1088", "rebellion led by Odo of Bayeux defeated"), ("1093", "Anselm becomes archbishop of Canterbury"),
   ("1096", "Rufus takes Normandy in pledge from Robert Curthose"), ("1100", "death of Rufus in the New Forest; Henry I crowned and issues his Charter of Liberties"),
   ("1106", "Henry I defeats Robert at Tinchebray"), ("1107", "Concordat of London settles the investiture dispute")],
  [("Themes", ["Relations with the barons and the Anglo-Norman realm.", "Church–state relations: Anselm, investiture, vacancies.", "Character and reputation in monastic chronicles."])], EA, MA)
T("y102-b", "From Edward the Confessor to William I: the late Anglo-Saxon state, the succession crisis of 1066 and the Norman Conquest and settlement.",
  [("1042", "Edward the Confessor becomes king"), ("1051", "crisis with Earl Godwin; Godwins exiled"), ("1066", "battles of Stamford Bridge and Hastings"),
   ("1069–70", "Harrying of the North"), ("1070", "Lanfranc becomes archbishop of Canterbury"), ("1075", "Revolt of the Earls"),
   ("1086", "Domesday survey and the Oath of Salisbury")],
  [("Themes", ["The succession and Harold's claim.", "Methods of control: castles, land redistribution, the Church.", "Change and continuity in government."])], EB, MB)
T("y103-a", "King John (1199–1216) lost Normandy, quarrelled with the papacy and faced baronial rebellion that produced Magna Carta.",
  [("1199", "John becomes king"), ("1204", "loss of Normandy"), ("1208", "papal Interdict on England"), ("1213", "John submits to Innocent III"),
   ("1214", "defeat of John's allies at Bouvines"), ("1215", "Magna Carta sealed at Runnymede"), ("1216", "death of John during the civil war")],
  [("Themes", ["Angevin finance and its burdens.", "Church and Interdict.", "Causes and nature of the 1215 rebellion."])], EA, MA)
T("y103-b", "Henry III's minority, personal rule and the baronial reform movement and civil war led by Simon de Montfort.",
  [("1216", "Henry III succeeds aged nine"), ("1217", "royalist victory at Lincoln"), ("1225", "definitive reissue of Magna Carta"), ("1258", "Provisions of Oxford"),
   ("1264", "Montfort wins at Lewes"), ("1265", "Montfort's parliament; his death at Evesham"), ("1267", "Statute of Marlborough"), ("1272", "death of Henry III")],
  [("Themes", ["Minority government and the Marshal.", "Favourites, finance and the Sicilian Business.", "The reform movement and parliament."])], EB, MB)
T("y104-a", "Richard II (1377–1399): minority, the Peasants' Revolt, conflict with the Appellants, the 'tyranny' and deposition.",
  [("1377", "Richard II succeeds aged ten"), ("1381", "Peasants' Revolt"), ("1386", "the 'Wonderful Parliament'"), ("1388", "the Merciless Parliament; Appellants purge the court"),
   ("1397", "Richard's revenge on the Appellants"), ("1399", "Henry Bolingbroke deposes Richard")],
  [("Themes", ["Government in the minority.", "Relations with the nobility.", "Causes of deposition."])], EA, MA)
T("y104-b", "Lancastrian England: Henry IV's insecurity, Henry V's French victories and Henry VI's failures to 1455.",
  [("1399", "Henry IV seizes the throne"), ("1403", "battle of Shrewsbury"), ("1415", "Agincourt"), ("1420", "Treaty of Troyes"), ("1422", "deaths of Henry V and Charles VI"),
   ("1435", "Congress of Arras; death of Bedford"), ("1450", "Jack Cade's rebellion; loss of Normandy"), ("1453", "loss of Gascony; Henry VI's breakdown"), ("1455", "first battle of St Albans")],
  [("Themes", ["Securing the dynasty.", "War in France.", "Henry VI's kingship."])], EB, MB)
T("y105-a", "The Wars of the Roses 1445–1461: Henry VI's government, York's opposition and the Yorkist seizure of the throne.",
  [("1445", "Henry VI marries Margaret of Anjou"), ("1450", "murder of Suffolk; Cade's rebellion"), ("1453", "Henry VI's mental collapse"), ("1454", "York's first protectorate"),
   ("1455", "first battle of St Albans"), ("1459", "Parliament of Devils attaints the Yorkists"), ("1460", "Act of Accord; York killed at Wakefield"), ("1461", "Towton; Edward IV king")],
  [("Themes", ["Misgovernment and loss of France.", "York's motives.", "Noble feuds and their role."])], EA, MA)
T("y105-b", "Edward IV, Richard III and Henry VII 1461–1509: Yorkist recovery, usurpation and Tudor consolidation.",
  [("1464", "Edward IV marries Elizabeth Woodville"), ("1470", "readeption of Henry VI"), ("1471", "Barnet and Tewkesbury"), ("1483", "Richard III usurps the throne"),
   ("1485", "Bosworth"), ("1487", "battle of Stoke"), ("1497", "Cornish rebellion; capture of Warbeck"), ("1509", "death of Henry VII")],
  [("Themes", ["Royal finance and government.", "The nobility.", "Threats to the crown."])], EB, MB)
T("y106-a", "Mid-Tudor crises 1547–1558: Edward VI's minority, religious change, rebellion, and Mary I's Catholic restoration.",
  [("1547", "Edward VI succeeds; Somerset becomes Protector"), ("1549", "Prayer Book Rebellion and Kett's Rebellion"), ("1552", "second Book of Common Prayer"),
   ("1553", "Lady Jane Grey's attempted succession; Mary I queen"), ("1554", "Wyatt's rebellion; Mary marries Philip of Spain"), ("1555", "burnings of Protestants begin"),
   ("1558", "loss of Calais; death of Mary")],
  [("Themes", ["Stability of government.", "Religious change.", "Economic and social problems."])], EA, MA)
T("y106-b", "Henry VII and Henry VIII 1485–1547: securing the dynasty, Wolsey, the break with Rome and Cromwell's reforms.",
  [("1485", "Henry VII wins at Bosworth"), ("1509", "Henry VIII becomes king"), ("1515", "Wolsey becomes Lord Chancellor"), ("1525", "Amicable Grant"),
   ("1529", "fall of Wolsey"), ("1534", "Act of Supremacy"), ("1536", "Pilgrimage of Grace"), ("1540", "fall of Cromwell"), ("1547", "death of Henry VIII")],
  [("Themes", ["Government and ministers.", "Foreign policy.", "Religion and the Reformation."])], EB, MB)
T("y107-b", "Elizabeth I 1558–1603: the settlement, Mary Queen of Scots, war with Spain and the final decade.",
  [("1559", "Elizabethan religious settlement"), ("1569", "Northern Rising"), ("1570", "papal bull excommunicates Elizabeth"), ("1585", "Treaty of Nonsuch"),
   ("1587", "execution of Mary Queen of Scots"), ("1588", "Armada"), ("1601", "Essex's rebellion; Golden Speech"), ("1603", "death of Elizabeth")],
  [("Themes", ["Religion and threats.", "Foreign relations.", "Government and faction."])], EB, MB)
T("y108-a", "The execution of Charles I and the Interregnum 1646–1660.",
  [("1647", "army seizes the king; Putney debates"), ("1648", "Second Civil War; Pride's Purge"), ("1649", "execution of Charles I"), ("1653", "dissolution of the Rump; Protectorate"),
   ("1655", "Rule of the Major-Generals"), ("1658", "death of Oliver Cromwell"), ("1660", "Restoration of Charles II")],
  [("Themes", ["Reasons for regicide.", "Radicalism.", "Failure of the republic."])], EA, MA)
T("y108-b", "The early Stuarts 1603–1646: James I, Charles I's personal rule and the outbreak of civil war.",
  [("1603", "James VI of Scotland becomes James I"), ("1605", "Gunpowder Plot"), ("1610", "Great Contract fails"), ("1628", "Petition of Right"),
   ("1629", "start of the Personal Rule"), ("1637", "Scottish Prayer Book riots"), ("1640", "Long Parliament meets"), ("1642", "civil war begins")],
  [("Themes", ["Finance.", "Religion.", "Crown and parliament."])], EB, MB)
T("y109-a", "The Glorious Revolution 1678–1689: Popish Plot, Exclusion Crisis, James II and the revolution settlement.",
  [("1678", "Popish Plot"), ("1679", "Exclusion Crisis begins"), ("1685", "James II succeeds; Monmouth's rebellion"), ("1687", "Declaration of Indulgence"),
   ("1688", "Seven Bishops; William of Orange lands"), ("1689", "Bill of Rights")],
  [("Themes", ["Fear of Catholicism.", "Parties.", "Revolution settlement."])], EA, MA)
T("y109-b", "The making of Georgian Britain 1689–c.1760: the revolution settlement, Union and the Hanoverian succession, Walpole and the Jacobites.",
  [("1694", "Bank of England founded"), ("1701", "Act of Settlement"), ("1707", "Act of Union with Scotland"), ("1714", "George I succeeds"), ("1715", "Jacobite rising"),
   ("1721", "Walpole becomes First Lord of the Treasury"), ("1742", "fall of Walpole"), ("1746", "Culloden")],
  [("Themes", ["Political stability.", "Union.", "Jacobitism."])], EB, MB)
T("y110-a", "Peel and the age of reform 1832–1853: Tamworth, Peel's ministry, free trade and the repeal of the Corn Laws.",
  [("1832", "Great Reform Act"), ("1834", "Tamworth Manifesto"), ("1841", "Peel becomes prime minister"), ("1842", "income tax reintroduced"),
   ("1845", "Maynooth grant; Irish famine begins"), ("1846", "repeal of the Corn Laws")],
  [("Themes", ["Conservatism.", "Economic policy.", "Ireland."])], EA, MA)
T("y110-b", "British government 1783–1832: Pitt the Younger, war with France, Liverpool and the coming of reform.",
  [("1783", "Pitt becomes prime minister"), ("1800", "Act of Union with Ireland"), ("1815", "Corn Law"), ("1819", "Peterloo"), ("1829", "Catholic Emancipation"), ("1832", "Great Reform Act")],
  [("Themes", ["Pitt.", "Radicalism.", "Reform."])], EB, MB)
T("y111-a", "England and a new century c.1900–1918: Liberal reforms, constitutional crisis, suffragettes and war.",
  [("1906", "Liberal landslide"), ("1908", "Old Age Pensions Act"), ("1909", "People's Budget"), ("1911", "Parliament Act; National Insurance Act"),
   ("1913", "Cat and Mouse Act"), ("1916", "Lloyd George replaces Asquith"), ("1918", "Representation of the People Act")],
  [("Themes", ["New Liberalism.", "Constitutional crisis.", "Women's suffrage."])], EA, MA)
T("y111-b", "Liberals, Conservatives and the rise of Labour 1846–1902.",
  [("1867", "Second Reform Act"), ("1868", "Gladstone's first ministry"), ("1872", "Ballot Act"), ("1874", "Disraeli's ministry"), ("1884", "Third Reform Act"),
   ("1886", "Home Rule Bill splits the Liberals"), ("1900", "Labour Representation Committee formed")],
  [("Themes", ["Gladstone and Disraeli.", "Ireland.", "Labour."])], EB, MB)
T("y112-b", "Britain c.1918–1951: the decline of the Liberals, interwar governments, war and the Attlee settlement.",
  [("1918", "coupon election"), ("1924", "first Labour government"), ("1926", "General Strike"), ("1931", "National Government formed"),
   ("1942", "Beveridge Report"), ("1945", "Labour landslide"), ("1948", "NHS founded")],
  [("Themes", ["Party politics.", "Economy.", "Welfare."])], EB, MB)
T("y113-a", "Churchill 1930–1951: wilderness years, war leadership and the post-war period.",
  [("1935", "Government of India Act opposed by Churchill"), ("1938", "Munich"), ("1940", "Churchill becomes prime minister"), ("1941", "Atlantic Charter"),
   ("1945", "Churchill loses election"), ("1946", "Iron Curtain speech"), ("1951", "Churchill returns to power")],
  [("Themes", ["Appeasement.", "War leadership.", "Post-war."])], EA, MA)
T("y113-b", "Britain 1951–1997: Conservative governments, affluence, the 1970s crises, Thatcherism and Major.",
  [("1956", "Suez crisis"), ("1964", "Wilson becomes prime minister"), ("1973", "Britain joins the EEC"), ("1979", "Thatcher elected"),
   ("1984", "miners' strike begins"), ("1990", "Major replaces Thatcher"), ("1997", "Blair elected")],
  [("Themes", ["Economy.", "Consensus.", "Europe."])], EB, MB)
