"""Revision notes and quick checks for Unit group 2 (non-British period studies)."""
from bank.notekit import Kit

T = Kit()
NOTES, MCQS = T.NOTES, T.MCQS
EX = ["One hour, 30 marks, AO1 only. Answer one (a) question and one (b) question.",
      "(a) 10 marks: decide which of two named factors was more important, explaining both and comparing them directly.",
      "(b) 20 marks: an essay with a sustained argument and a judgement weighed against other factors."]
MI = ["In (a), explaining both factors but never comparing them.", "In (b), narrative instead of analysis.", "Running out of time on (a) – it is worth only a third of the marks."]


def U(slug, overview, dates, themes):
    T(slug, overview, dates, [("Key themes", themes)], EX, MI)


U("y201", "The rise of Islam c.550–750: Arabia before Islam, Muhammad, the Rightly Guided caliphs and the Umayyads.",
  [("c.570", "birth of Muhammad"), ("622", "the hijra to Medina"), ("624", "battle of Badr"), ("630", "Muhammad enters Mecca"), ("632", "death of Muhammad; Abu Bakr caliph"),
   ("636", "battle of Yarmuk"), ("661", "Ali murdered; Umayyad caliphate begins"), ("680", "Karbala"), ("750", "Abbasid revolution")],
  ["Muhammad's leadership and the umma.", "The conquests and why they succeeded.", "Division: Sunni and Shia; Umayyad rule."])
U("y202", "Charlemagne 768–814: conquests, coronation, government and the Carolingian Renaissance.",
  [("768", "Charlemagne and Carloman succeed Pippin"), ("771", "death of Carloman"), ("774", "conquest of the Lombard kingdom"), ("778", "Roncesvalles"), ("782", "massacre of Verden"),
   ("789", "Admonitio Generalis"), ("800", "coronation as emperor in Rome"), ("814", "death of Charlemagne")],
  ["Military expansion.", "Government: counts, missi, capitularies.", "Church and culture."])
U("y203", "The Crusades and the Crusader States 1095–1192.",
  [("1095", "Urban II preaches at Clermont"), ("1098", "fall of Antioch to the crusaders"), ("1099", "capture of Jerusalem"), ("1144", "fall of Edessa"), ("1148", "failure at Damascus"),
   ("1187", "Hattin and the fall of Jerusalem"), ("1191", "capture of Acre"), ("1192", "Treaty of Jaffa")],
  ["Motives of crusaders.", "Survival of the states.", "Muslim response and Saladin."])
U("y204", "Genghis Khan and the explosion from the steppes c.1167–1405.",
  [("c.1162", "birth of Temüjin"), ("1206", "Temüjin proclaimed Genghis Khan"), ("1215", "fall of Zhongdu"), ("1219", "invasion of Khwarazm"), ("1227", "death of Genghis Khan"),
   ("1241", "Mongol victory at Legnica"), ("1258", "sack of Baghdad"), ("1279", "Mongol conquest of Song China completed")],
  ["Rise to power.", "Military methods.", "Government of the empire."])
U("y205", "Exploration, encounters and empire 1445–1570.",
  [("1488", "Dias rounds the Cape of Good Hope"), ("1492", "Columbus reaches the Caribbean"), ("1494", "Treaty of Tordesillas"), ("1498", "da Gama reaches India"),
   ("1521", "fall of Tenochtitlan"), ("1533", "Pizarro takes Cuzco"), ("1542", "New Laws"), ("1545", "silver found at Potosí")],
  ["Motives.", "Conquest.", "Impact on native peoples."])
U("y206", "Spain 1469–1556: Ferdinand and Isabella and Charles I.",
  [("1469", "marriage of Ferdinand and Isabella"), ("1478", "Spanish Inquisition founded"), ("1492", "fall of Granada; expulsion of the Jews"), ("1504", "death of Isabella"),
   ("1516", "Charles I succeeds"), ("1519", "Charles elected Holy Roman Emperor"), ("1520", "Comuneros revolt"), ("1556", "Charles abdicates")],
  ["Royal power.", "Religion.", "Foreign policy."])
U("y207", "The German Reformation and the rule of Charles V 1500–1559.",
  [("1517", "Ninety-five Theses"), ("1520", "Luther's three treatises"), ("1521", "Diet of Worms"), ("1525", "Peasants' War defeated"), ("1530", "Augsburg Confession"),
   ("1531", "Schmalkaldic League"), ("1547", "Mühlberg"), ("1555", "Peace of Augsburg")],
  ["Luther's ideas.", "Spread.", "Charles V's problems."])
U("y208", "Philip II 1556–1598.",
  [("1556", "Philip succeeds"), ("1559", "Treaty of Cateau-Cambrésis"), ("1566", "Iconoclastic Fury"), ("1568", "Morisco revolt"), ("1571", "Lepanto"),
   ("1580", "annexation of Portugal"), ("1588", "Armada"), ("1598", "death of Philip")],
  ["Government.", "Netherlands.", "Foreign policy."])
U("y209", "African kingdoms c.1400–c.1800.",
  [("1464", "Sonni Ali becomes ruler of Songhai"), ("1493", "Askia Muhammad takes power"), ("1506", "Afonso I of Kongo"), ("1591", "Tondibi"), ("1665", "Mbwila"),
   ("c.1700", "rise of Asante"), ("1727", "Dahomey conquers Whydah")],
  ["Trade and empire.", "Religion.", "Impact of Europeans."])
U("y210", "Russia 1645–1741.",
  [("1645", "Alexis succeeds"), ("1649", "Ulozhenie"), ("1666", "church schism"), ("1682", "Peter becomes co-tsar"), ("1700", "Narva"), ("1703", "St Petersburg founded"),
   ("1709", "Poltava"), ("1721", "Treaty of Nystad")],
  ["Autocracy.", "Westernisation.", "Foreign policy."])
U("y212", "The American Revolution 1740–1796.",
  [("1763", "Peace of Paris; Proclamation"), ("1765", "Stamp Act"), ("1773", "Boston Tea Party"), ("1776", "Declaration of Independence"), ("1777", "Saratoga"),
   ("1781", "Yorktown"), ("1787", "Constitution drafted"), ("1789", "Washington president")],
  ["Causes.", "War.", "New nation."])
U("y213", "The French Revolution and Napoleon 1774–1815.",
  [("1789", "Estates-General; fall of the Bastille"), ("1792", "republic declared"), ("1793", "execution of Louis XVI; Terror"), ("1794", "fall of Robespierre"),
   ("1799", "Brumaire"), ("1804", "Napoleon emperor"), ("1812", "Russian campaign"), ("1815", "Waterloo")],
  ["Causes.", "Radicalisation.", "Napoleon."])
U("y214", "France 1814–1870.",
  [("1814", "Louis XVIII restored"), ("1830", "July Revolution"), ("1848", "February Revolution"), ("1851", "coup by Louis-Napoleon"), ("1852", "Second Empire"),
   ("1867", "French withdraw from Mexico"), ("1870", "Sedan")],
  ["Regimes.", "Opposition.", "Foreign policy."])
U("y215", "Italy and unification 1789–1896.",
  [("1831", "Mazzini founds Young Italy"), ("1848", "revolutions in Italy"), ("1859", "Magenta and Solferino"), ("1860", "Garibaldi's Thousand"), ("1861", "Kingdom of Italy"),
   ("1866", "Venetia gained"), ("1870", "Rome taken"), ("1896", "Adwa")],
  ["Nationalism.", "Cavour and Garibaldi.", "Liberal Italy."])
U("y216", "The USA in the 19th century: westward expansion and Civil War 1803–c.1890.",
  [("1803", "Louisiana Purchase"), ("1830", "Indian Removal Act"), ("1846", "Mexican War begins"), ("1854", "Kansas–Nebraska Act"), ("1860", "Lincoln elected"),
   ("1863", "Gettysburg; Emancipation Proclamation"), ("1865", "Civil War ends"), ("1877", "end of Reconstruction")],
  ["Expansion.", "Slavery.", "War and Reconstruction."])
U("y217", "Japan 1853–1937.",
  [("1853", "Perry arrives"), ("1868", "Meiji Restoration"), ("1889", "Meiji constitution"), ("1895", "victory over China"), ("1905", "victory over Russia"),
   ("1925", "universal male suffrage"), ("1931", "Manchurian incident"), ("1937", "war with China")],
  ["Modernisation.", "Politics.", "Militarism."])
U("y218", "International relations 1890–1941.",
  [("1904", "Entente Cordiale"), ("1914", "First World War"), ("1919", "Versailles"), ("1925", "Locarno"), ("1931", "Manchuria"), ("1936", "Rhineland"), ("1938", "Munich"),
   ("1941", "Pearl Harbor")],
  ["Causes of war.", "Peace.", "Appeasement."])
U("y219", "Russia 1894–1941.",
  [("1894", "Nicholas II succeeds"), ("1905", "Revolution"), ("1914", "war"), ("1917", "revolutions"), ("1921", "NEP"), ("1924", "death of Lenin"), ("1928", "Five-Year Plan"),
   ("1936", "show trials")],
  ["Tsarism.", "Revolution.", "Stalin."])
U("y220", "Italy 1896–1943.",
  [("1915", "Italy enters the war"), ("1919", "Fascist movement founded"), ("1922", "March on Rome"), ("1924", "Matteotti murder"), ("1929", "Lateran Pacts"),
   ("1935", "Abyssinia invaded"), ("1940", "Italy enters WWII"), ("1943", "Mussolini overthrown")],
  ["Liberal Italy.", "Fascism.", "Foreign policy."])
U("y221", "Democracy and dictatorships in Germany 1919–1963.",
  [("1919", "Weimar constitution"), ("1923", "hyperinflation; Munich Putsch"), ("1929", "Wall Street Crash"), ("1933", "Hitler chancellor"), ("1934", "Night of Long Knives"),
   ("1938", "Kristallnacht"), ("1949", "Federal Republic founded"), ("1963", "Adenauer retires")],
  ["Weimar.", "Nazi state.", "Post-war."])
U("y222", "The Cold War in Asia 1945–1993.",
  [("1949", "Communist victory in China"), ("1950", "Korean War"), ("1954", "Dien Bien Phu"), ("1964", "Gulf of Tonkin"), ("1968", "Tet Offensive"), ("1975", "fall of Saigon"),
   ("1979", "Vietnam invades Cambodia")],
  ["China.", "Korea.", "Vietnam."])
U("y223", "The Cold War in Europe 1941–1995.",
  [("1945", "Yalta and Potsdam"), ("1948", "Berlin Blockade"), ("1949", "NATO"), ("1956", "Hungary"), ("1961", "Berlin Wall"), ("1968", "Prague Spring"),
   ("1989", "fall of Berlin Wall"), ("1991", "end of USSR")],
  ["Origins.", "Crises.", "End."])
U("y224", "Apartheid and reconciliation: South African politics 1948–1999.",
  [("1948", "National Party victory"), ("1950", "Group Areas Act"), ("1960", "Sharpeville"), ("1964", "Rivonia trial"), ("1976", "Soweto"), ("1990", "Mandela released"),
   ("1994", "first multiracial election"), ("1996", "TRC hearings begin")],
  ["Apartheid.", "Resistance.", "Transition."])
