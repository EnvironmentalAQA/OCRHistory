"""Revision notes and quick checks for Unit group 3 (thematic studies and historical interpretations)."""
from bank.notekit import Kit

T = Kit()
NOTES, MCQS = T.NOTES, T.MCQS
EX = ["2 hours 30 minutes, 80 marks. Section A: one 30-mark interpretations question on one of the three named depth studies (AO3).",
      "Section B: two 25-mark synoptic essays from three, each covering about 100 years (AO1).",
      "In Section A evaluate both passages with your own knowledge, then judge which is more convincing; provenance of the historians is not needed."]
MI = ["Section A: summarising the passages instead of testing them with knowledge.", "Section B: writing period by period instead of comparing across the whole period.",
      "Ignoring the start or end of the period in synoptic essays."]


def U(slug, overview, dates, themes, depth):
    T(slug, overview, dates, [("Key themes", themes), ("Depth studies (interpretations)", depth)], EX, MI)


U("y301", "The early Anglo-Saxons c.400–800.",
  [("c.410", "end of Roman rule in Britain"), ("c.540", "Gildas writes On the Ruin of Britain"), ("597", "Augustine arrives in Kent"), ("c.625", "Sutton Hoo ship burial"),
   ("664", "Synod of Whitby"), ("731", "Bede completes his Ecclesiastical History"), ("757", "Offa becomes king of Mercia"), ("796", "death of Offa")],
  ["Settlement and kingdoms.", "Conversion.", "Kingship and culture."], ["The nature of the settlement.", "Sutton Hoo and kingship.", "The conversion."])
U("y302", "The Viking Age c.790–1066.",
  [("793", "attack on Lindisfarne"), ("865", "great army lands in East Anglia"), ("878", "Edington"), ("911", "Rollo granted Normandy"), ("c.930", "Icelandic Althing founded"),
   ("1014", "Clontarf"), ("1016", "Cnut king of England"), ("1066", "Stamford Bridge")],
  ["Raids.", "Settlement.", "Kingdoms."], ["Causes of the raids.", "Vikings in England.", "Vikings in the east (Rus)."])
U("y303", "English government and the Church 1066–1216.",
  [("1070", "Lanfranc archbishop"), ("1086", "Domesday"), ("1107", "Concordat of London"), ("1135", "Anarchy begins"), ("1164", "Constitutions of Clarendon"),
   ("1166", "Assize of Clarendon"), ("1170", "murder of Becket"), ("1215", "Magna Carta")],
  ["Royal government.", "Church and state.", "Baronial opposition."], ["William I's government.", "Henry II's legal reforms.", "King John and the Church."])
U("y304", "The Church and medieval heresy c.1100–1437.",
  [("1179", "Third Lateran Council"), ("1209", "Albigensian Crusade begins"), ("1215", "Fourth Lateran Council"), ("1231", "papal Inquisition"), ("1382", "Wyclif condemned"),
   ("1414", "Oldcastle's revolt"), ("1415", "Hus burned at Constance"), ("1436", "Compacts of Basel")],
  ["Causes of heresy.", "Church response.", "Heresy and politics."], ["Cathars.", "Lollards.", "Hussites."])
U("y305", "The Renaissance c.1400–c.1600.",
  [("1401", "competition for the Baptistery doors in Florence"), ("1434", "Cosimo de' Medici returns to Florence"), ("1453", "fall of Constantinople"), ("c.1455", "Gutenberg Bible"),
   ("1498", "Leonardo completes the Last Supper"), ("1512", "Sistine Chapel ceiling finished"), ("1516", "Erasmus's Greek New Testament"), ("1550", "Vasari's Lives")],
  ["Causes.", "Patronage.", "Spread north."], ["Florence.", "Rome.", "Northern Renaissance."])
U("y306", "Rebellion and disorder under the Tudors 1485–1603.",
  [("1487", "Stoke"), ("1497", "Cornish rebellion"), ("1536", "Pilgrimage of Grace"), ("1549", "Western and Kett's rebellions"), ("1554", "Wyatt"), ("1569", "Northern Rising"),
   ("1594", "Nine Years' War begins"), ("1601", "Essex")],
  ["Causes.", "Threat.", "Government response."], ["Henry VII's challenges.", "Pilgrimage of Grace.", "Tyrone's rebellion."])
U("y307", "Tudor foreign policy 1485–1603.",
  [("1492", "Étaples"), ("1513", "Flodden"), ("1520", "Field of Cloth of Gold"), ("1544", "Boulogne captured"), ("1558", "loss of Calais"), ("1585", "Nonsuch"),
   ("1588", "Armada"), ("1604", "Treaty of London")],
  ["Aims.", "France and Scotland.", "Spain."], ["Henry VII.", "Henry VIII.", "Elizabeth and Spain."])
U("y308", "The Catholic Reformation 1492–1610.",
  [("1517", "Oratory of Divine Love"), ("1540", "Jesuits approved"), ("1542", "Roman Inquisition"), ("1545", "Trent opens"), ("1559", "Index"), ("1563", "Trent closes"),
   ("1566", "Catechism"), ("1609", "Catholic League formed in Germany")],
  ["Causes.", "Papacy.", "Orders."], ["Trent.", "Jesuits.", "Popes."])
U("y309", "The ascendancy of the Ottoman Empire 1453–1606.",
  [("1453", "Constantinople"), ("1517", "Egypt conquered"), ("1520", "Suleiman succeeds"), ("1526", "Mohács"), ("1529", "Vienna besieged"), ("1565", "Malta"),
   ("1571", "Lepanto"), ("1606", "Zsitvatorok")],
  ["Expansion.", "Government.", "Decline debate."], ["Mehmed II.", "Suleiman.", "1566–1606."])
U("y310", "France 1498–1610.",
  [("1515", "Marignano"), ("1516", "Concordat of Bologna"), ("1559", "death of Henry II"), ("1562", "wars begin"), ("1572", "St Bartholomew"), ("1589", "Henry IV"),
   ("1598", "Edict of Nantes"), ("1610", "Henry IV assassinated")],
  ["Monarchy.", "Religion.", "Nobility."], ["Francis I.", "Wars of Religion.", "Henry IV."])
U("y311", "The British Empire 1558–1783.",
  [("1600", "East India Company"), ("1607", "Jamestown"), ("1651", "Navigation Act"), ("1713", "Utrecht"), ("1757", "Plassey"), ("1763", "Paris"), ("1776", "Independence"),
   ("1783", "Treaty of Paris")],
  ["Trade.", "Rivalry.", "Colonies."], ["Elizabeth.", "Seven Years' War.", "American Revolution."])
U("y312", "Popular culture and the witchcraze 16th–17th centuries.",
  [("1486", "Malleus Maleficarum"), ("1542", "English Witchcraft Act"), ("1563", "Scottish Witchcraft Act"), ("1590", "North Berwick trials"), ("1612", "Pendle trials"),
   ("1645", "Hopkins"), ("1692", "Salem"), ("1736", "Witchcraft Act repealed")],
  ["Culture.", "Witchcraze.", "Decline."], ["Germany.", "England.", "Salem."])
U("y313", "The ascendancy of France 1610–1715.",
  [("1624", "Richelieu"), ("1643", "Louis XIV"), ("1648", "Fronde"), ("1661", "personal rule"), ("1682", "Versailles"), ("1685", "Nantes revoked"), ("1713", "Utrecht"),
   ("1715", "death of Louis XIV")],
  ["Absolutism.", "War.", "Religion."], ["Richelieu.", "Fronde.", "Louis XIV."])
U("y314", "German nationalism 1789–1919.",
  [("1815", "Confederation"), ("1834", "Zollverein"), ("1848", "Frankfurt"), ("1862", "Bismarck"), ("1866", "Königgrätz"), ("1871", "Empire"), ("1914", "war"),
   ("1919", "Versailles")],
  ["Nationalism.", "Prussia.", "Empire."], ["1848.", "Unification.", "Wilhelm II."])
U("y315", "Warfare 1792–1945.",
  [("1805", "Austerlitz"), ("1815", "Waterloo"), ("1854", "Crimea"), ("1861", "American Civil War"), ("1870", "Franco-Prussian War"), ("1916", "Somme"),
   ("1939", "WWII"), ("1945", "atom bomb")],
  ["Technology.", "Economy.", "Leadership."], ["Napoleon.", "Civil War.", "Western Front."])
U("y316", "Britain and Ireland 1791–1921.",
  [("1798", "rebellion"), ("1800", "Union"), ("1829", "Emancipation"), ("1845", "famine"), ("1870", "Land Act"), ("1886", "Home Rule"), ("1916", "Easter Rising"),
   ("1921", "Treaty")],
  ["Union.", "Land.", "Nationalism."], ["O'Connell.", "Famine.", "1912–21."])
U("y317", "China 1839–1989.",
  [("1839", "Opium War"), ("1850", "Taiping"), ("1900", "Boxers"), ("1911", "revolution"), ("1949", "PRC"), ("1958", "Great Leap"), ("1966", "Cultural Revolution"),
   ("1989", "Tiananmen")],
  ["Rulers.", "Foreign powers.", "Peasants."], ["Opium Wars.", "Great Leap.", "Tiananmen."])
U("y318", "Russia 1855–1964.",
  [("1861", "emancipation"), ("1881", "Alexander II assassinated"), ("1905", "revolution"), ("1917", "revolutions"), ("1928", "Five-Year Plan"), ("1953", "Stalin dies"),
   ("1956", "Secret Speech"), ("1964", "Khrushchev removed")],
  ["Government.", "Peasants.", "Repression."], ["Alexander II.", "Provisional Government.", "Khrushchev."])
U("y319", "Civil rights in the USA 1865–1992.",
  [("1865", "13th Amendment"), ("1896", "Plessy"), ("1954", "Brown"), ("1955", "Montgomery"), ("1964", "Civil Rights Act"), ("1965", "Voting Rights Act"),
   ("1973", "Wounded Knee"), ("1992", "LA riots")],
  ["African Americans.", "Native Americans.", "Federal role."], ["Reconstruction.", "1950s–60s.", "Black Power."])
U("y320", "British Empire 1857–1965.",
  [("1857", "Mutiny"), ("1885", "Congress"), ("1919", "Amritsar"), ("1947", "Indian independence"), ("1956", "Suez"), ("1957", "Ghana"), ("1960", "Wind of Change"),
   ("1965", "Rhodesia UDI")],
  ["Rule.", "Nationalism.", "Decolonisation."], ["1857.", "India.", "Africa."])
U("y321", "The Middle East 1908–2011.",
  [("1908", "Young Turks"), ("1916", "Sykes-Picot"), ("1917", "Balfour"), ("1923", "Turkish Republic"), ("1948", "Israel"), ("1956", "Suez"), ("1979", "Iran revolution"),
   ("2011", "Arab Spring")],
  ["Ottomans.", "Nationalism.", "Foreign powers."], ["Ottomans.", "Nasser.", "Arab Spring."])
