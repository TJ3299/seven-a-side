"""Question bank for 3-30 December 2026.

Compact answer format: "Name:pts:alias|alias; Name:pts; ..."
pts 10-100 (higher = more obscure). Run: python3 tools/december.py  -> writes days/*.json
"""
import json, pathlib, datetime

P, I, E = "Premier League", "International", "European"

def q(tag, prompt, spec):
    answers = []
    for part in spec.split(";"):
        part = part.strip()
        if not part:
            continue
        bits = part.split(":")
        name, pts = bits[0].strip(), int(bits[1])
        alt = [a.strip() for a in bits[2].split("|")] if len(bits) > 2 and bits[2].strip() else []
        answers.append({"name": name, "pts": pts, "alt": alt})
    return {"tag": tag, "prompt": prompt, "answers": answers}

D = []  # list of (theme, blurb, [questions]) in date order from 3 Dec

D.append(("Boys in green", "The Republic of Ireland at major tournaments, and the Irish in England.", [
    q(I, "Name a country the Republic of Ireland played at a World Cup finals (1990, 1994 or 2002)",
      "Italy:12; England:15; Netherlands:25:holland; Germany:25:west germany; Spain:30; Romania:40; Saudi Arabia:45:saudi; Cameroon:50; Mexico:50; Norway:55; Egypt:65"),
    q(I, "Name a Republic of Ireland player who scored at a World Cup finals (penalty shootouts don't count)",
      "Robbie Keane:12; Ray Houghton:20:houghton; Kevin Sheedy:35:sheedy; Niall Quinn:40:quinn; John Aldridge:50:aldridge; Matt Holland:55:holland; Damien Duff:65:duff; Gary Breen:75:breen"),
    q(I, "Name a country the Republic of Ireland played at a European Championship finals (up to Euro 2016)",
      "England:15; Italy:20; Spain:25; Netherlands:30:holland; Croatia:35; France:35; Sweden:45; Belgium:45; Soviet Union:80:ussr|russia"),
    q(I, "Name a Republic of Ireland player who won 100 or more caps",
      "Robbie Keane:10; Shay Given:20:given; John O'Shea:30:john oshea|oshea|o shea; Damien Duff:50:duff; Kevin Kilbane:55:kilbane; Steve Staunton:60:staunton"),
    q(P, "Name a club Roy Keane played for",
      "Manchester United:10:man utd|man united; Nottingham Forest:35:forest; Celtic:45; Cobh Ramblers:90:cobh"),
    q(E, "Name a club Robbie Keane played for",
      "Tottenham Hotspur:10:tottenham|spurs; Liverpool:30; Leeds United:35:leeds; Inter Milan:45:inter|internazionale; LA Galaxy:40:galaxy|los angeles galaxy; Wolverhampton Wanderers:45:wolves|wolverhampton; Coventry City:55:coventry; Celtic:65; West Ham United:70:west ham; Aston Villa:75:villa; ATK:95:atletico de kolkata|atk kolkata"),
    q(P, "Name a club Damien Duff played for",
      "Chelsea:12; Blackburn Rovers:25:blackburn; Newcastle United:40:newcastle; Fulham:50; Shamrock Rovers:65:shamrock; Melbourne City:85:melbourne"),
]))

D.append(("Number ones", "Goalkeepers: gloves, clean sheets and the odd goal.", [
    q(P, "Name a goalkeeper who has won the Premier League Golden Glove (up to 2024-25)",
      "Petr Cech:12:cech; Joe Hart:20:hart; David de Gea:20:de gea|degea; Ederson:25; Alisson Becker:25:alisson; David Raya:35:raya; Pepe Reina:45:reina; Thibaut Courtois:45:courtois; Edwin van der Sar:55:van der sar|vds"),
    q(I, "Name a goalkeeper who won the World Cup's best goalkeeper award (1994 to 2022)",
      "Emiliano Martinez:15:dibu martinez|emi martinez; Manuel Neuer:20:neuer; Iker Casillas:25:casillas; Gianluigi Buffon:25:buffon; Thibaut Courtois:35:courtois; Oliver Kahn:40:kahn; Fabien Barthez:55:barthez; Michel Preud'homme:90:preudhomme|preud homme"),
    q(E, "Name a goalkeeper who has won the Ballon d'Or or the Yashin Trophy",
      "Lev Yashin:20:yashin; Thibaut Courtois:30:courtois; Emiliano Martinez:30:dibu martinez|emi martinez; Gianluigi Donnarumma:35:donnarumma; Alisson Becker:35:alisson"),
    q(P, "Name a goalkeeper who has scored a Premier League goal",
      "Alisson Becker:15:alisson; Peter Schmeichel:35:schmeichel; Tim Howard:45:howard; Asmir Begovic:50:begovic; Paul Robinson:60:robinson; Brad Friedel:75:friedel"),
    q(I, "Name a goalkeeper who captained his country to World Cup glory",
      "Hugo Lloris:15:lloris; Iker Casillas:20:casillas; Dino Zoff:45:zoff; Gianpiero Combi:95:combi"),
    q(E, "Name a goalkeeper who won a Champions League final for Real Madrid (1998 to 2024)",
      "Iker Casillas:12:casillas; Thibaut Courtois:20:courtois; Keylor Navas:30:navas; Bodo Illgner:85:illgner; Cesar Sanchez:90:cesar"),
    q(I, "Name a goalkeeper who has played for England at a World Cup or Euros since 1990",
      "Jordan Pickford:10:pickford; Joe Hart:20:hart; David Seaman:25:seaman; Paul Robinson:40:robinson; David James:40:james; Robert Green:45:rob green|green; Peter Shilton:50:shilton; Ben Foster:75:foster; Nigel Martyn:80:martyn"),
]))

D.append(("Maps and rivals", "Where the clubs are, who they've played, and who they hate.", [
    q(P, "Name a London club that has played in the Premier League (up to 2024-25)",
      "Arsenal:10; Chelsea:10; Tottenham Hotspur:10:tottenham|spurs; West Ham United:15:west ham; Crystal Palace:25:palace; Fulham:30; Brentford:40; Queens Park Rangers:55:qpr; Charlton Athletic:60:charlton; Wimbledon:75:wimbledon fc|crazy gang"),
    q(E, "Name a club from Rome, Milan, Turin or Genoa that has played in Serie A",
      "Juventus:10:juve; AC Milan:12:milan; Inter Milan:12:inter|internazionale; Roma:20:as roma; Lazio:25; Torino:45; Sampdoria:55; Genoa:60"),
    q(E, "Name a club that has won Scotland's top division",
      "Celtic:10; Rangers:10; Aberdeen:30; Hearts:45:heart of midlothian; Hibernian:50:hibs; Dundee United:55:dundee utd; Dundee:65; Kilmarnock:75; Motherwell:80; Third Lanark:95; Dumbarton:95"),
    q(P, "Name a club Wayne Rooney played for",
      "Manchester United:10:man utd|man united; Everton:15; Derby County:45:derby; DC United:60:d c united"),
    q(I, "Name a team from the British Isles that has played at a men's World Cup",
      "England:10; Scotland:25; Republic of Ireland:30:ireland|roi; Wales:40; Northern Ireland:55:ni"),
    q(P, "Name a club from the North West of England that has played in the Premier League (up to 2024-25)",
      "Manchester United:10:man utd|man united; Liverpool:10; Manchester City:12:man city; Everton:15; Blackburn Rovers:30:blackburn; Burnley:35; Bolton Wanderers:40:bolton; Wigan Athletic:50:wigan; Blackpool:65; Oldham Athletic:85:oldham"),
    q(I, "Name a country England played in a World Cup knockout match (1966 to 2022)",
      "Germany:12:west germany; Argentina:15; Brazil:25; Portugal:25; Croatia:25; France:30; Colombia:35; Sweden:35; Belgium:40; Cameroon:45; Italy:50; Denmark:50; Ecuador:60; Senegal:55; Paraguay:75"),
]))

D.append(("The nineties", "Cantona's collar, Italia 90 and the birth of the Premier League.", [
    q(P, "Name a club that won the Premier League in the 1990s (1992-93 to 1999-2000)",
      "Manchester United:12:man utd|man united; Arsenal:35; Blackburn Rovers:55:blackburn"),
    q(P, "Name a club relegated from the first Premier League season, 1992-93",
      "Nottingham Forest:35:forest; Crystal Palace:55:palace; Middlesbrough:65:boro"),
    q(I, "Name a country that reached a World Cup semi-final in the 1990s",
      "Brazil:12; Italy:15; Germany:20:west germany; England:20; France:20; Argentina:25; Croatia:40; Netherlands:40:holland; Sweden:65; Bulgaria:75"),
    q(E, "Name a club that won the European Cup or Champions League in the 1990s",
      "Manchester United:12:man utd|man united; AC Milan:20:milan; Barcelona:25:barca; Real Madrid:25:real; Ajax:30; Juventus:30:juve; Borussia Dortmund:40:dortmund|bvb; Marseille:45:olympique de marseille|om; Red Star Belgrade:75:red star|crvena zvezda"),
    q(E, "Name a Ballon d'Or winner from the 1990s",
      "Ronaldo Nazario:15:ronaldo|r9; Zinedine Zidane:15:zidane; Rivaldo:35; Roberto Baggio:35:baggio; Marco van Basten:40:van basten; George Weah:40:weah; Lothar Matthaus:50:matthaus; Hristo Stoichkov:55:stoichkov; Matthias Sammer:75:sammer; Jean-Pierre Papin:80:papin|jpp"),
    q(I, "Name a city or stadium that hosted games at Euro 96",
      "Wembley:10:london; Old Trafford:30:manchester; Anfield:35:liverpool; Villa Park:40:birmingham; Elland Road:45:leeds; St James' Park:45:newcastle|st james park; Hillsborough:55:sheffield; City Ground:65:nottingham"),
    q(E, "Name a club Eric Cantona played for",
      "Manchester United:10:man utd|man united; Leeds United:25:leeds; Marseille:45:olympique de marseille|om; Auxerre:55; Montpellier:70; Nimes:75; Bordeaux:80; Martigues:95"),
]))

D.append(("Champions League nights", "The anthem, the finals and the goals that won them.", [
    q(E, "Name a club that has won the Champions League (1992-93 to 2024-25)",
      "Real Madrid:10:real; Barcelona:15:barca; Bayern Munich:20:bayern; Liverpool:20; AC Milan:25:milan; Manchester United:25:man utd|man united; Chelsea:30; Manchester City:30:man city; Inter Milan:40:inter|internazionale; Juventus:45:juve; Paris Saint-Germain:40:psg|paris sg|paris; Porto:55:fc porto; Ajax:55; Borussia Dortmund:60:dortmund|bvb; Marseille:70:olympique de marseille|om"),
    q(E, "Name a club that lost a Champions League final (1993 to 2025)",
      "Liverpool:15; Juventus:15:juve; Bayern Munich:20:bayern; Manchester United:25:man utd|man united; Atletico Madrid:25:atletico|atleti; Borussia Dortmund:30:dortmund|bvb; Inter Milan:30:inter|internazionale; Chelsea:35; Manchester City:35:man city; Tottenham Hotspur:35:tottenham|spurs; Arsenal:40; AC Milan:40:milan; Paris Saint-Germain:45:psg|paris sg; Valencia:55; Barcelona:60:barca; Ajax:65; Bayer Leverkusen:70:leverkusen; Monaco:70:as monaco"),
    q(E, "Name a city that hosted a Champions League final from 2010 to 2025",
      "London:12:wembley; Madrid:20; Munich:25:munchen; Lisbon:30:lisboa; Istanbul:35; Paris:35:saint-denis|saint denis; Berlin:40; Milan:45:milano; Kyiv:50:kiev; Cardiff:50; Porto:55"),
    q(P, "Name an English club that has won the European Cup or Champions League (up to 2025)",
      "Liverpool:10; Manchester United:15:man utd|man united; Chelsea:25; Manchester City:25:man city; Nottingham Forest:50:forest; Aston Villa:65:villa"),
    q(E, "Name a player who scored for Real Madrid in a Champions League final (2014 to 2024; shootouts don't count)",
      "Cristiano Ronaldo:10:ronaldo|cr7; Gareth Bale:20:bale; Sergio Ramos:20:ramos; Karim Benzema:30:benzema; Vinicius Junior:30:vinicius|vini|vini jr; Casemiro:45; Marcelo:50; Dani Carvajal:55:carvajal; Marco Asensio:60:asensio"),
    q(P, "Name a player who scored for an English club in a Champions League final (1999 to 2025; shootouts don't count)",
      "Steven Gerrard:12:gerrard; Didier Drogba:20:drogba; Ole Gunnar Solskjaer:25:solskjaer|ole; Teddy Sheringham:30:sheringham; Mohamed Salah:20:salah|mo salah; Cristiano Ronaldo:30:ronaldo|cr7; Frank Lampard:35:lampard; Wayne Rooney:40:rooney; Xabi Alonso:40:alonso; Kai Havertz:40:havertz; Rodri:45; Sadio Mane:45:mane; Divock Origi:50:origi; Vladimir Smicer:65:smicer; Dirk Kuyt:70:kuyt; Sol Campbell:75:campbell"),
    q(I, "Name a country whose clubs have won the European Cup or Champions League (up to 2025)",
      "Spain:10; England:10; Italy:15; Germany:20; Netherlands:30:holland; Portugal:35; France:40; Scotland:60; Romania:80; Serbia:85:yugoslavia"),
]))

D.append(("Big moves", "World records, journeymen and famous shirts.", [
    q(E, "Name a club Romelu Lukaku has played for",
      "Chelsea:12; Manchester United:15:man utd|man united; Inter Milan:20:inter|internazionale; Everton:25; Roma:40:as roma; Napoli:45; Anderlecht:55; West Bromwich Albion:65:west brom|wba"),
    q(E, "Name a club Nicolas Anelka played for",
      "Arsenal:12; Chelsea:15; Real Madrid:30:real; Paris Saint-Germain:35:psg|paris sg; Liverpool:35; Manchester City:40:man city; Bolton Wanderers:50:bolton; Fenerbahce:65; Juventus:70:juve; West Bromwich Albion:75:west brom|wba; Shanghai Shenhua:80:shanghai; Mumbai City:95:mumbai"),
    q(E, "Name a club that paid a world-record transfer fee (1990 to 2017)",
      "Real Madrid:10:real; Paris Saint-Germain:20:psg|paris sg; Manchester United:30:man utd|man united; Barcelona:35:barca; Inter Milan:45:inter|internazionale; Juventus:50:juve; Newcastle United:55:newcastle; AC Milan:60:milan; Lazio:70; Real Betis:85:betis"),
    q(I, "Name a club Neymar has played for",
      "Barcelona:10:barca; Paris Saint-Germain:12:psg|paris sg; Santos:30; Al Hilal:40:al-hilal"),
    q(P, "Name a club David Beckham played for",
      "Manchester United:10:man utd|man united; Real Madrid:15:real; LA Galaxy:25:galaxy|los angeles galaxy; AC Milan:45:milan; Paris Saint-Germain:45:psg|paris sg; Preston North End:80:preston"),
    q(E, "Name a club Zinedine Zidane played for",
      "Real Madrid:10:real; Juventus:15:juve; Bordeaux:50:girondins; Cannes:80:as cannes"),
    q(E, "Name a club Thierry Henry played for",
      "Arsenal:10; Barcelona:20:barca; Monaco:35:as monaco; Juventus:45:juve; New York Red Bulls:55:ny red bulls|red bulls"),
]))

D.append(("Euro vision", "The European Championship, from hosts to heroes.", [
    q(I, "Name a country that has hosted (or co-hosted) the Euros, not counting Euro 2020",
      "France:15; England:15; Germany:15:west germany; Portugal:25; Italy:30; Spain:35; Netherlands:35:holland; Belgium:35; Austria:40; Switzerland:40; Poland:45; Ukraine:45; Sweden:60; Yugoslavia:85"),
    q(I, "Name a semi-finalist at Euro 2024",
      "Spain:12; England:12; France:20; Netherlands:25:holland"),
    q(I, "Name a player who scored in a Euro final (1996 to 2024; shootouts don't count)",
      "Fernando Torres:20:torres; Cole Palmer:20:palmer; Luke Shaw:20:shaw; Eder:25; Nico Williams:30:nico; Leonardo Bonucci:35:bonucci; David Silva:40; Jordi Alba:40:alba; Juan Mata:45:mata; Angelos Charisteas:45:charisteas; Mikel Oyarzabal:45:oyarzabal; David Trezeguet:45:trezeguet; Oliver Bierhoff:55:bierhoff; Sylvain Wiltord:60:wiltord; Marco Delvecchio:85:delvecchio; Patrik Berger:80:berger"),
    q(I, "Name a country that has reached a Euro final but never won the tournament",
      "England:12; Belgium:55; Czech Republic:50:czechia; Yugoslavia:75"),
    q(I, "Name a country England played at Euro 2024",
      "Spain:12; Netherlands:15:holland; Switzerland:25; Slovakia:35; Serbia:40; Denmark:40; Slovenia:50"),
    q(I, "Name a country that played at its first ever Euros in 2016",
      "Iceland:15; Wales:20; Northern Ireland:30; Albania:55; Slovakia:65"),
    q(I, "Name a manager who won the Euros (1996 to 2024)",
      "Vicente del Bosque:20:del bosque; Roberto Mancini:20:mancini; Fernando Santos:30:santos; Luis Aragones:40:aragones; Luis de la Fuente:40:de la fuente; Otto Rehhagel:45:rehhagel; Berti Vogts:60:vogts; Roger Lemerre:80:lemerre"),
]))

D.append(("Samba", "Brazil: the shirts, the stars and the five stars.", [
    q(I, "Name a year Brazil won the World Cup",
      "2002:12; 1970:15; 1994:25; 1958:30; 1962:40"),
    q(I, "Name a Brazilian who has won the Ballon d'Or",
      "Ronaldinho:15; Kaka:20; Ronaldo Nazario:15:ronaldo|r9; Rivaldo:40"),
    q(E, "Name a club Ronaldinho played for",
      "Barcelona:10:barca; AC Milan:25:milan; Paris Saint-Germain:30:psg|paris sg; Gremio:40; Flamengo:50; Atletico Mineiro:65:atletico mg; Fluminense:75; Queretaro:90"),
    q(E, "Name a club Ronaldo Nazario played for",
      "Real Madrid:15:real; Barcelona:20:barca; Inter Milan:20:inter|internazionale; PSV Eindhoven:40:psv; AC Milan:50:milan; Corinthians:60; Cruzeiro:75"),
    q(I, "Name a country Brazil beat in a World Cup final",
      "Germany:15:west germany; Italy:20; Sweden:55; Czechoslovakia:75:czech republic"),
    q(I, "Name a Brazil player who scored at the 2002 World Cup",
      "Ronaldo Nazario:10:ronaldo|r9; Rivaldo:20; Ronaldinho:20; Roberto Carlos:45; Edmilson:85; Junior:90"),
    q(E, "Name a club Kaka played for",
      "AC Milan:10:milan; Real Madrid:15:real; Sao Paulo:45; Orlando City:55:orlando"),
]))

D.append(("Tiki-taka", "Spain, La Liga and the Spaniards of the Premier League.", [
    q(E, "Name a club that won La Liga since 2000",
      "Barcelona:10:barca; Real Madrid:10:real; Atletico Madrid:25:atletico|atleti; Valencia:50; Deportivo La Coruna:70:deportivo|depor"),
    q(I, "Name a Spain player who scored at the 2010 World Cup",
      "Andres Iniesta:15:iniesta; David Villa:20:villa; Carles Puyol:50:puyol"),
    q(E, "Name a club Fernando Torres played for",
      "Liverpool:10; Chelsea:12; Atletico Madrid:15:atletico|atleti; AC Milan:55:milan; Sagan Tosu:90:tosu"),
    q(P, "Name a Spanish manager who managed in the Premier League (up to 2024-25)",
      "Pep Guardiola:10:guardiola|pep; Mikel Arteta:12:arteta; Rafael Benitez:20:benitez|rafa; Unai Emery:20:emery; Roberto Martinez:40:martinez; Julen Lopetegui:40:lopetegui; Andoni Iraola:45:iraola; Quique Sanchez Flores:55:quique|sanchez flores; Javi Gracia:65:gracia; Juande Ramos:75:ramos; Xisco Munoz:90:xisco; Pepe Mel:90:mel"),
    q(E, "Name a Spanish club that won the UEFA Cup or Europa League",
      "Sevilla:12; Atletico Madrid:25:atletico|atleti; Villarreal:40; Valencia:50; Real Madrid:70:real"),
    q(I, "Name a player with 100 or more caps for Spain",
      "Sergio Ramos:10:ramos; Iker Casillas:15:casillas; Xavi:25:xavi hernandez; Andres Iniesta:25:iniesta; Sergio Busquets:30:busquets; David Silva:40; Fernando Torres:45:torres; Cesc Fabregas:45:fabregas|cesc; Xabi Alonso:50:alonso; Gerard Pique:55:pique; Raul:55:raul gonzalez; Andoni Zubizarreta:85:zubizarreta"),
    q(I, "Name a country Spain beat in a major tournament final (2008 to 2024)",
      "England:15; Netherlands:20:holland; Germany:30; Italy:35"),
]))

D.append(("Die Mannschaft", "Germany and the Bundesliga.", [
    q(E, "Name a club that won the Bundesliga since 2000",
      "Bayern Munich:10:bayern; Borussia Dortmund:20:dortmund|bvb; Bayer Leverkusen:30:leverkusen; VfL Wolfsburg:55:wolfsburg; VfB Stuttgart:60:stuttgart; Werder Bremen:65:bremen|werder"),
    q(I, "Name a year Germany (or West Germany) won the World Cup",
      "2014:10; 1990:30; 1974:30; 1954:50"),
    q(I, "Name a Germany player who scored at the 2014 World Cup",
      "Thomas Muller:10:muller; Mario Gotze:20:gotze; Miroslav Klose:20:klose; Toni Kroos:25:kroos; Andre Schurrle:30:schurrle; Mats Hummels:45:hummels; Sami Khedira:50:khedira; Mesut Ozil:55:ozil"),
    q(E, "Name a club Michael Ballack played for",
      "Chelsea:12; Bayern Munich:15:bayern; Bayer Leverkusen:30:leverkusen; Kaiserslautern:60:1 fc kaiserslautern; Chemnitzer FC:90:chemnitz|chemnitzer"),
    q(E, "Name a German club that has won the European Cup or Champions League",
      "Bayern Munich:10:bayern; Borussia Dortmund:30:dortmund|bvb; Hamburg:70:hamburger sv|hsv"),
    q(P, "Name a German manager who has managed in the Premier League (up to 2024-25)",
      "Jurgen Klopp:10:klopp; Thomas Tuchel:20:tuchel; Ralf Rangnick:35:rangnick; Daniel Farke:45:farke; David Wagner:55:wagner; Felix Magath:75:magath"),
    q(E, "Name a German who has won the Ballon d'Or",
      "Franz Beckenbauer:20:beckenbauer; Gerd Muller:25:muller; Lothar Matthaus:30:matthaus; Karl-Heinz Rummenigge:45:rummenigge; Matthias Sammer:65:sammer"),
]))

D.append(("Forza Azzurri", "Italy, Serie A and the Italians of English football.", [
    q(E, "Name a club that won Serie A from 2000 to 2025",
      "Juventus:10:juve; Inter Milan:12:inter|internazionale; AC Milan:20:milan; Napoli:25; Roma:55:as roma; Lazio:65"),
    q(I, "Name a year Italy won the World Cup",
      "2006:10; 1982:25; 1934:50; 1938:55"),
    q(I, "Name an Italy player who scored at the 2006 World Cup",
      "Marco Materazzi:15:materazzi; Fabio Grosso:25:grosso; Andrea Pirlo:30:pirlo; Alessandro Del Piero:30:del piero; Francesco Totti:30:totti; Luca Toni:35:toni; Filippo Inzaghi:40:inzaghi|pippo inzaghi; Alberto Gilardino:50:gilardino; Gianluca Zambrotta:55:zambrotta; Vincenzo Iaquinta:75:iaquinta"),
    q(E, "Name a club Andrea Pirlo played for",
      "AC Milan:10:milan; Juventus:15:juve; Inter Milan:40:inter|internazionale; Brescia:55; New York City FC:55:nycfc|new york city; Reggina:80"),
    q(P, "Name an Italian who has managed in the Premier League (up to 2024-25)",
      "Antonio Conte:10:conte; Carlo Ancelotti:15:ancelotti; Claudio Ranieri:15:ranieri; Roberto Mancini:20:mancini; Roberto De Zerbi:25:de zerbi; Maurizio Sarri:30:sarri; Enzo Maresca:30:maresca; Gianfranco Zola:40:zola; Roberto Di Matteo:40:di matteo; Gianluca Vialli:45:vialli; Paolo Di Canio:50:di canio; Walter Mazzarri:70:mazzarri; Francesco Guidolin:75:guidolin; Attilio Lombardo:90:lombardo"),
    q(E, "Name an Italian club that won the UEFA Cup (1972 to 2009)",
      "Juventus:20:juve; Inter Milan:20:inter|internazionale; Parma:40; Napoli:45"),
    q(P, "Name a club Gianfranco Zola played for",
      "Chelsea:10; Napoli:35; Parma:35; Cagliari:50; Torres:90; Nuorese:95"),
]))

D.append(("Allez les Bleus", "France, Ligue 1 and the French in England.", [
    q(E, "Name a club that won Ligue 1 since 2000",
      "Paris Saint-Germain:10:psg|paris sg; Lyon:20:olympique lyonnais|ol; Monaco:30:as monaco; Lille:35:losc; Marseille:40:om|olympique de marseille; Bordeaux:50:girondins; Montpellier:60; Nantes:65"),
    q(I, "Name a France player who scored in a World Cup final (shootouts don't count)",
      "Kylian Mbappe:10:mbappe; Zinedine Zidane:15:zidane; Antoine Griezmann:30:griezmann; Paul Pogba:35:pogba; Emmanuel Petit:50:petit"),
    q(E, "Name a club Patrick Vieira played for",
      "Arsenal:10; Juventus:30:juve; Inter Milan:35:inter|internazionale; Manchester City:40:man city; AC Milan:50:milan; Cannes:75"),
    q(P, "Name a French manager who managed in the Premier League (up to 2024-25)",
      "Arsene Wenger:10:wenger; Gerard Houllier:20:houllier; Patrick Vieira:35:vieira; Claude Puel:45:puel; Jean Tigana:55:tigana; Remi Garde:65:garde"),
    q(E, "Name a French club that has played in a European Cup or Champions League final",
      "Paris Saint-Germain:12:psg|paris sg; Marseille:20:om|olympique de marseille; Monaco:35:as monaco; Saint-Etienne:65:saint etienne|st etienne; Reims:80:stade de reims"),
    q(E, "Name a club Kylian Mbappe has played for",
      "Paris Saint-Germain:10:psg|paris sg; Real Madrid:12:real; Monaco:30:as monaco"),
    q(I, "Name a player with 100 or more caps for France",
      "Hugo Lloris:15:lloris; Antoine Griezmann:15:griezmann; Olivier Giroud:20:giroud; Thierry Henry:25:henry; Zinedine Zidane:30:zidane; Kylian Mbappe:35:mbappe; Lilian Thuram:40:thuram; Patrick Vieira:45:vieira; Marcel Desailly:50:desailly; Didier Deschamps:55:deschamps"),
]))

D.append(("Premier League special", "Ever-presents, cup winners and the class of 92-93.", [
    q(P, "Name a club that has played in every Premier League season",
      "Manchester United:10:man utd|man united; Arsenal:12; Liverpool:12; Chelsea:15; Tottenham Hotspur:25:tottenham|spurs; Everton:40"),
    q(P, "Name a club Jamie Vardy has played for",
      "Leicester City:10:leicester; Fleetwood Town:50:fleetwood; Halifax Town:70:fc halifax|halifax; Stocksbridge Park Steels:85:stocksbridge; Cremonese:60"),
    q(P, "Name a club Peter Crouch played for",
      "Liverpool:15; Stoke City:20:stoke; Tottenham Hotspur:25:tottenham|spurs; Portsmouth:35:pompey; Southampton:35; Aston Villa:40:villa; Queens Park Rangers:50:qpr; Burnley:55; Norwich City:65:norwich; Dulwich Hamlet:90:dulwich; IFK Hassleholm:95:hassleholm"),
    q(P, "Name a club that won the League Cup from 2000 to 2025",
      "Manchester City:10:man city; Liverpool:12; Manchester United:15:man utd|man united; Chelsea:15; Newcastle United:25:newcastle; Tottenham Hotspur:35:tottenham|spurs; Swansea City:45:swansea; Birmingham City:55:birmingham; Middlesbrough:55:boro; Blackburn Rovers:60:blackburn; Leicester City:65:leicester"),
    q(P, "Name a club that has finished second in the Premier League (up to 2024-25)",
      "Manchester United:10:man utd|man united; Arsenal:12; Liverpool:12; Manchester City:15:man city; Chelsea:15; Tottenham Hotspur:35:tottenham|spurs; Newcastle United:45:newcastle; Blackburn Rovers:65:blackburn; Aston Villa:70:villa"),
    q(P, "Name a club that played in the first Premier League season, 1992-93",
      "Manchester United:10:man utd|man united; Arsenal:10; Liverpool:10; Chelsea:10; Tottenham Hotspur:12:tottenham|spurs; Everton:15; Aston Villa:20:villa; Manchester City:20:man city; Leeds United:25:leeds; Blackburn Rovers:30:blackburn; Southampton:35; Nottingham Forest:35:forest; Norwich City:40:norwich; Coventry City:45:coventry; Sheffield Wednesday:50:sheff wed|wednesday; Sheffield United:50:sheff utd|sheffield utd; Queens Park Rangers:50:qpr; Middlesbrough:55:boro; Crystal Palace:50:palace; Ipswich Town:55:ipswich; Wimbledon:60; Oldham Athletic:75:oldham"),
    q(P, "Name a Welsh club that has played in the Premier League",
      "Swansea City:15:swansea; Cardiff City:30:cardiff"),
]))

D.append(("Albiceleste", "Argentina: three stars and a lot of number tens.", [
    q(I, "Name a year Argentina won the World Cup",
      "2022:10; 1986:15; 1978:35"),
    q(I, "Name an Argentina player who scored at the 2022 World Cup (shootouts don't count)",
      "Lionel Messi:10:messi; Julian Alvarez:20:alvarez|julian; Angel Di Maria:30:di maria; Enzo Fernandez:40:enzo; Alexis Mac Allister:45:mac allister|macallister; Nahuel Molina:65:molina"),
    q(E, "Name a club Diego Maradona played for",
      "Napoli:10; Barcelona:20:barca; Boca Juniors:20:boca; Sevilla:55; Argentinos Juniors:65:argentinos; Newell's Old Boys:75:newells|newells old boys"),
    q(P, "Name a club Carlos Tevez played for",
      "Manchester United:12:man utd|man united; Manchester City:12:man city; West Ham United:20:west ham; Juventus:30:juve; Boca Juniors:30:boca; Corinthians:55; Shanghai Shenhua:65:shanghai"),
    q(I, "Name a year Argentina won the Copa America since 1990",
      "2021:15; 2024:15; 1993:50; 1991:55"),
    q(P, "Name an Argentine who has managed in the Premier League (up to 2024-25)",
      "Mauricio Pochettino:10:pochettino|poch; Marcelo Bielsa:25:bielsa; Ossie Ardiles:60:ardiles"),
    q(E, "Name a club Gabriel Batistuta played for",
      "Fiorentina:10; Roma:30:as roma; Inter Milan:50:inter|internazionale; Boca Juniors:50:boca; River Plate:55:river; Newell's Old Boys:65:newells; Al-Arabi:85:al arabi"),
]))

D.append(("You'll never walk alone", "Liverpool: bosses, goals and European nights.", [
    q(P, "Name a Liverpool manager since 1959 (caretakers count)",
      "Jurgen Klopp:10:klopp; Bill Shankly:15:shankly; Bob Paisley:20:paisley; Kenny Dalglish:20:dalglish; Rafael Benitez:20:benitez|rafa; Arne Slot:20:slot; Gerard Houllier:30:houllier; Brendan Rodgers:30:rodgers; Roy Hodgson:35:hodgson; Graeme Souness:40:souness; Roy Evans:45:evans; Joe Fagan:60:fagan; Ronnie Moran:80:moran; Phil Thompson:85:thompson"),
    q(P, "Name a club Steven Gerrard has managed",
      "Rangers:15; Aston Villa:20:villa; Al-Ettifaq:40:al ettifaq|ettifaq"),
    q(E, "Name a club Luis Suarez has played for",
      "Liverpool:10; Barcelona:12:barca; Ajax:25; Atletico Madrid:35:atletico|atleti; Inter Miami:35:miami; Nacional:55:club nacional; Gremio:60; Groningen:75"),
    q(E, "Name a club Liverpool beat in a European Cup or Champions League final",
      "AC Milan:10:milan; Tottenham Hotspur:12:tottenham|spurs; Real Madrid:40:real; Roma:45:as roma; Borussia Monchengladbach:60:gladbach|monchengladbach; Club Brugge:70:brugge|bruges"),
    q(P, "Name a Liverpool player who scored 20 or more Premier League goals in a season",
      "Mohamed Salah:10:salah|mo salah; Luis Suarez:20:suarez; Fernando Torres:30:torres; Robbie Fowler:35:fowler; Daniel Sturridge:45:sturridge; Sadio Mane:45:mane"),
    q(I, "Name a country that won the Africa Cup of Nations (2000 to the 2023 edition)",
      "Senegal:20; Egypt:20; Ivory Coast:25:cote d'ivoire|cote divoire; Cameroon:25; Nigeria:30; Algeria:35; Zambia:55; Tunisia:60"),
    q(P, "Name a club Kenny Dalglish has managed",
      "Liverpool:10; Blackburn Rovers:30:blackburn; Newcastle United:50:newcastle; Celtic:65"),
]))

D.append(("Theatre of Dreams", "Manchester United: Fergie, the Class of 92 and Barcelona 1999.", [
    q(E, "Name a club Cristiano Ronaldo has played for",
      "Manchester United:10:man utd|man united; Real Madrid:10:real; Juventus:20:juve; Al Nassr:30:al-nassr; Sporting CP:40:sporting|sporting lisbon"),
    q(P, "Name a Manchester United player who played in the 1999 Champions League final",
      "Teddy Sheringham:15:sheringham; Ole Gunnar Solskjaer:15:solskjaer|ole; David Beckham:15:beckham; Peter Schmeichel:20:schmeichel; Ryan Giggs:20:giggs; Andy Cole:30:cole|andrew cole; Dwight Yorke:30:yorke; Gary Neville:35; Jaap Stam:40:stam; Denis Irwin:45:irwin; Nicky Butt:50:butt; Ronny Johnsen:65:johnsen; Jesper Blomqvist:80:blomqvist"),
    q(E, "Name a club Ruud van Nistelrooy played for",
      "Manchester United:10:man utd|man united; Real Madrid:25:real; PSV Eindhoven:30:psv; Hamburg:60:hamburger sv|hsv; Heerenveen:65; Malaga:70; Den Bosch:90:fc den bosch"),
    q(E, "Name a club Manchester United beat in a European Cup or Champions League final",
      "Bayern Munich:10:bayern; Chelsea:20; Benfica:45"),
    q(P, "Name a member of Manchester United's 'Class of 92'",
      "David Beckham:10:beckham; Ryan Giggs:15:giggs; Paul Scholes:15:scholes; Gary Neville:20; Phil Neville:35; Nicky Butt:35:butt"),
    q(E, "Name a team Alex Ferguson managed",
      "Manchester United:10:man utd|man united; Aberdeen:30; Scotland:60; St Mirren:65; East Stirlingshire:90:east stirling"),
    q(I, "Name a player who won the World Cup while at Manchester United",
      "Bobby Charlton:15:charlton; Paul Pogba:20:pogba; Nobby Stiles:30:stiles; Lisandro Martinez:40:lisandro|licha; John Connelly:90:connelly"),
]))

D.append(("Blue is the colour", "Chelsea: managers, legends and European finals.", [
    q(P, "Name a Chelsea manager from 2003 to 2024-25 (caretakers count)",
      "Jose Mourinho:10:mourinho; Antonio Conte:15:conte; Carlo Ancelotti:20:ancelotti; Thomas Tuchel:20:tuchel; Frank Lampard:20:lampard; Roberto Di Matteo:30:di matteo; Mauricio Pochettino:25:pochettino|poch; Maurizio Sarri:30:sarri; Graham Potter:30:potter; Rafael Benitez:35:benitez|rafa; Enzo Maresca:30:maresca; Guus Hiddink:40:hiddink; Andre Villas-Boas:40:villas boas|avb; Luiz Felipe Scolari:45:scolari|big phil; Claudio Ranieri:45:ranieri; Avram Grant:55:grant; Ray Wilkins:85:wilkins; Bruno Saltor:90:bruno"),
    q(E, "Name a club Didier Drogba played for",
      "Chelsea:10; Marseille:30:om|olympique de marseille; Galatasaray:45; Shanghai Shenhua:65:shanghai; Guingamp:65; Montreal Impact:65:montreal; Le Mans:80; Phoenix Rising:85:phoenix"),
    q(P, "Name a club Frank Lampard played for",
      "Chelsea:10; West Ham United:20:west ham; Manchester City:35:man city; New York City FC:45:nycfc|new york city; Swansea City:80:swansea"),
    q(E, "Name a club Chelsea beat in a major European final (up to 2025)",
      "Bayern Munich:12:bayern; Manchester City:20:man city; Arsenal:30; Benfica:40; Real Betis:45:betis; Real Madrid:60:real; VfB Stuttgart:75:stuttgart"),
    q(P, "Name a player who scored 100 or more goals for Chelsea",
      "Frank Lampard:10:lampard; Didier Drogba:15:drogba; Eden Hazard:35:hazard; Jimmy Greaves:55:greaves; Kerry Dixon:55:dixon; Peter Osgood:60:osgood; Bobby Tambling:70:tambling; Roy Bentley:85:bentley; George Hilsdon:95:hilsdon"),
    q(E, "Name a club Eden Hazard played for",
      "Chelsea:10; Real Madrid:15:real; Lille:40:losc"),
    q(I, "Name a player who won the World Cup while at Chelsea",
      "N'Golo Kante:15:kante|ngolo kante; Olivier Giroud:25:giroud; Marcel Desailly:50:desailly; Andre Schurrle:50:schurrle; Frank Leboeuf:60:leboeuf"),
]))

D.append(("Lilywhites and London", "Spurs, and the capital's cup winners.", [
    q(P, "Name a Tottenham manager from 2010 to 2025 (caretakers count)",
      "Mauricio Pochettino:10:pochettino|poch; Ange Postecoglou:15:postecoglou|ange; Jose Mourinho:15:mourinho; Antonio Conte:15:conte; Harry Redknapp:25:redknapp; Thomas Frank:25:frank; Andre Villas-Boas:30:villas boas|avb; Nuno Espirito Santo:35:nuno; Tim Sherwood:40:sherwood; Ryan Mason:45:mason; Cristian Stellini:75:stellini"),
    q(P, "Name a club Harry Kane has played for",
      "Tottenham Hotspur:10:tottenham|spurs; Bayern Munich:12:bayern; Leicester City:50:leicester; Millwall:55; Norwich City:60:norwich; Leyton Orient:65:orient"),
    q(E, "Name a club Gareth Bale played for",
      "Real Madrid:10:real; Tottenham Hotspur:12:tottenham|spurs; Southampton:35; Los Angeles FC:55:lafc"),
    q(I, "Name an Asian Football Confederation country that has played at a World Cup (up to 2022)",
      "Japan:12; South Korea:12:korea; Saudi Arabia:20:saudi; Iran:25; Australia:30; Qatar:30; North Korea:45; China:50; Iraq:65; United Arab Emirates:70:uae; Kuwait:75; Israel:85; Indonesia:90:dutch east indies"),
    q(P, "Name a club Jermain Defoe played for",
      "Tottenham Hotspur:10:tottenham|spurs; West Ham United:25:west ham; Sunderland:25; Portsmouth:40:pompey; Bournemouth:40:afc bournemouth; Rangers:45; Toronto FC:55:toronto"),
    q(E, "Name a club Tottenham beat in a European final",
      "Manchester United:15:man utd|man united; Wolverhampton Wanderers:50:wolves|wolverhampton; Anderlecht:55; Atletico Madrid:70:atletico|atleti"),
    q(P, "Name a London club that has won the FA Cup since 1946",
      "Arsenal:10; Chelsea:12; Tottenham Hotspur:15:tottenham|spurs; West Ham United:30:west ham; Crystal Palace:30:palace; Wimbledon:50; Charlton Athletic:80:charlton"),
]))

D.append(("Low Countries", "The Netherlands and Belgium.", [
    q(E, "Name a club that won the Eredivisie since 2000",
      "Ajax:10; PSV Eindhoven:12:psv; Feyenoord:30; AZ Alkmaar:60:az; FC Twente:70:twente"),
    q(E, "Name a club Johan Cruyff played for",
      "Ajax:10; Barcelona:15:barca; Feyenoord:45; Los Angeles Aztecs:80:la aztecs|aztecs; Washington Diplomats:85:diplomats; Levante:85"),
    q(E, "Name a Dutchman who has won the Ballon d'Or",
      "Johan Cruyff:10:cruyff; Marco van Basten:20:van basten; Ruud Gullit:40:gullit"),
    q(P, "Name a club Kevin De Bruyne has played for",
      "Manchester City:10:man city; Chelsea:30; Wolfsburg:35:vfl wolfsburg; Napoli:35; Genk:60:krc genk; Werder Bremen:70:bremen|werder"),
    q(P, "Name a Dutch manager who has managed in the Premier League (up to 2024-25; caretakers count)",
      "Erik ten Hag:10:ten hag; Arne Slot:12:slot; Louis van Gaal:20:van gaal; Ruud van Nistelrooy:25:van nistelrooy|rvn; Ronald Koeman:30:koeman; Ruud Gullit:35:gullit; Guus Hiddink:35:hiddink; Martin Jol:40:jol; Frank de Boer:45:de boer; Dick Advocaat:60:advocaat"),
    q(I, "Name a country the Netherlands lost to in a World Cup final",
      "Spain:15; Germany:25:west germany; Argentina:35"),
    q(E, "Name a Belgian club that has played in a major European final",
      "Anderlecht:20; Club Brugge:25:brugge|bruges; Standard Liege:50:standard; Mechelen:70:kv mechelen"),
]))

D.append(("Portugal", "Liga titles, Mourinho's travels and Euro 2016.", [
    q(E, "Name a club that won the Portuguese league since 2000",
      "Porto:10:fc porto; Benfica:10; Sporting CP:20:sporting|sporting lisbon; Boavista:75"),
    q(E, "Name a club Luis Figo played for",
      "Real Madrid:10:real; Barcelona:15:barca; Inter Milan:35:inter|internazionale; Sporting CP:40:sporting|sporting lisbon"),
    q(P, "Name a Portuguese manager who managed in the Premier League (up to 2024-25)",
      "Jose Mourinho:10:mourinho; Ruben Amorim:20:amorim; Nuno Espirito Santo:25:nuno; Marco Silva:30:silva; Andre Villas-Boas:35:villas boas|avb; Bruno Lage:50:lage; Vitor Pereira:55:pereira"),
    q(I, "Name a country Portugal beat in the knockout rounds of Euro 2016",
      "France:15; Wales:25; Croatia:40; Poland:45"),
    q(P, "Name a club Bruno Fernandes has played for",
      "Manchester United:10:man utd|man united; Sporting CP:25:sporting|sporting lisbon; Sampdoria:50; Udinese:55; Novara:85"),
    q(E, "Name a club Porto beat in a major European final",
      "Monaco:20:as monaco; Celtic:35; Bayern Munich:45:bayern; Braga:65:sc braga"),
    q(E, "Name a club Jose Mourinho has managed",
      "Chelsea:10; Real Madrid:15:real; Manchester United:15:man utd|man united; Inter Milan:20:inter|internazionale; Porto:20:fc porto; Tottenham Hotspur:25:tottenham|spurs; Roma:30:as roma; Fenerbahce:40; Benfica:45; Uniao de Leiria:85:leiria"),
]))

D.append(("Celtic nations", "Scotland and Wales: bosses, caps and European runs.", [
    q(E, "Name a club Henrik Larsson played for",
      "Celtic:10; Barcelona:20:barca; Manchester United:30:man utd|man united; Feyenoord:45; Helsingborgs IF:55:helsingborg|helsingborgs; Hogaborgs BK:95:hogaborg"),
    q(I, "Name a Scotland manager since 1990",
      "Steve Clarke:10:clarke; Gordon Strachan:20:strachan; Craig Brown:35:brown; Walter Smith:35:smith; Alex McLeish:40:mcleish; Berti Vogts:45:vogts; George Burley:55:burley; Craig Levein:55:levein; Andy Roxburgh:65:roxburgh"),
    q(I, "Name a player who has won 100 or more caps for Wales",
      "Gareth Bale:10:bale; Chris Gunter:40:gunter; Wayne Hennessey:40:hennessey; Ben Davies:50"),
    q(E, "Name a Scottish club that has played in a major European final",
      "Celtic:12; Rangers:15; Aberdeen:35; Dundee United:65:dundee utd"),
    q(P, "Name a Scottish manager who won the English league title (since 1950)",
      "Alex Ferguson:10:sir alex ferguson|fergie|ferguson; Kenny Dalglish:20:dalglish; Bill Shankly:30:shankly; Matt Busby:40:busby; George Graham:45:graham"),
    q(I, "Name a country Scotland played at Euro 2024",
      "Germany:15; Switzerland:35; Hungary:35"),
    q(E, "Name a Celtic manager since 2000 (caretakers count)",
      "Brendan Rodgers:10:rodgers; Martin O'Neill:15:martin oneill|o neill|oneill; Neil Lennon:20:lennon; Ange Postecoglou:20:postecoglou|ange; Gordon Strachan:30:strachan; Ronny Deila:45:deila; Tony Mowbray:50:mowbray; Kenny Dalglish:60:dalglish; John Barnes:65:barnes; John Kennedy:85:kennedy"),
]))

D.append(("World Cup legends", "Finals, hosts and Golden Balls.", [
    q(I, "Name a player who has scored in two different World Cup finals",
      "Kylian Mbappe:12:mbappe; Zinedine Zidane:15:zidane; Pele:20; Paul Breitner:75:breitner; Vava:90"),
    q(I, "Name a country that has hosted (or co-hosted) the men's World Cup, up to 2026",
      "Brazil:10; Germany:12:west germany; France:15; England:15; Qatar:15; Russia:20; USA:15:united states|america; Mexico:20; Canada:30; Italy:25; Spain:30; Argentina:35; South Africa:30; Japan:35; South Korea:35:korea; Uruguay:50; Sweden:55; Chile:60; Switzerland:70"),
    q(I, "Name a World Cup Golden Ball winner from 1982 to 2022",
      "Lionel Messi:10:messi; Luka Modric:20:modric; Zinedine Zidane:25:zidane; Diego Maradona:25:maradona; Ronaldo Nazario:30:ronaldo|r9; Oliver Kahn:45:kahn; Diego Forlan:50:forlan; Romario:50; Paolo Rossi:55:rossi; Salvatore Schillaci:65:toto schillaci|schillaci"),
    q(I, "Name a country that has finished runner-up at a World Cup (up to 2022)",
      "Argentina:15; France:15; Germany:15:west germany; Netherlands:20:holland; Brazil:25; Italy:25; Croatia:30; Hungary:55; Czechoslovakia:65:czech republic; Sweden:65"),
    q(I, "Name a country that won the World Cup on home soil",
      "England:15; France:20; Argentina:30; Germany:35:west germany; Italy:40; Uruguay:55"),
    q(I, "Name a city that has hosted a World Cup final (up to 2026)",
      "London:15:wembley; Rio de Janeiro:20:rio|maracana; Paris:25:saint-denis|saint denis|colombes; Mexico City:25:azteca; Berlin:30; Buenos Aires:35; Madrid:35; Moscow:35; Lusail:40:doha; Los Angeles:40:pasadena|la; Johannesburg:45; Munich:45:munchen; Rome:45:roma; Yokohama:50; New York:40:new jersey|east rutherford|new york new jersey|metlife; Montevideo:60; Stockholm:65:solna; Santiago:70; Bern:75"),
    q(I, "Name a man who won the World Cup as both a player and a manager",
      "Didier Deschamps:15:deschamps; Franz Beckenbauer:25:beckenbauer; Mario Zagallo:60:zagallo"),
]))

D.append(("Noughties", "The 2000s: Big Four, Big Sam and Harry's teams.", [
    q(P, "Name a club that finished in the Premier League top four between 2000-01 and 2009-10",
      "Manchester United:10:man utd|man united; Arsenal:10; Chelsea:12; Liverpool:12; Newcastle United:40:newcastle; Leeds United:45:leeds; Everton:45; Tottenham Hotspur:40:tottenham|spurs"),
    q(P, "Name a club Robbie Fowler played for",
      "Liverpool:10; Leeds United:35:leeds; Manchester City:40:man city; Blackburn Rovers:65:blackburn; Cardiff City:65:cardiff; Perth Glory:80:perth; North Queensland Fury:90:north queensland; Muangthong United:95:muangthong"),
    q(P, "Name a club Jimmy Floyd Hasselbaink played for",
      "Chelsea:12; Leeds United:15:leeds; Atletico Madrid:35:atletico|atleti; Middlesbrough:35:boro; Charlton Athletic:50:charlton; Boavista:55; Cardiff City:60:cardiff; Campomaiorense:90; AZ Alkmaar:90:az; Telstar:95"),
    q(P, "Name a Premier League club Sam Allardyce has managed",
      "Bolton Wanderers:10:bolton; West Ham United:15:west ham; Newcastle United:25:newcastle; Everton:25; Crystal Palace:30:palace; Sunderland:30; Blackburn Rovers:40:blackburn; West Bromwich Albion:40:west brom|wba; Leeds United:45:leeds"),
    q(P, "Name a club Harry Redknapp has managed",
      "Tottenham Hotspur:10:tottenham|spurs; West Ham United:15:west ham; Portsmouth:15:pompey; Southampton:35; Queens Park Rangers:35:qpr; Bournemouth:45:afc bournemouth; Birmingham City:60:birmingham"),
    q(I, "Name a semi-finalist at the 2002 World Cup",
      "Brazil:10; Germany:15; South Korea:25:korea; Turkey:35:turkiye"),
    q(E, "Name a club that won the Champions League from 2000 to 2009",
      "Barcelona:12:barca; Liverpool:15; Manchester United:15:man utd|man united; AC Milan:20:milan; Real Madrid:20:real; Porto:35:fc porto; Bayern Munich:45:bayern"),
]))

D.append(("Have boots, will travel", "Strikers and the clubs that paid for their goals.", [
    q(P, "Name a club Gary Lineker played for",
      "Leicester City:15:leicester; Tottenham Hotspur:20:tottenham|spurs; Barcelona:25:barca; Everton:35; Nagoya Grampus:80:nagoya|grampus eight"),
    q(E, "Name a club Edinson Cavani has played for",
      "Paris Saint-Germain:10:psg|paris sg; Napoli:20; Manchester United:20:man utd|man united; Boca Juniors:40:boca; Palermo:50; Valencia:50; Danubio:85"),
    q(E, "Name a club Robert Lewandowski has played for",
      "Bayern Munich:10:bayern; Borussia Dortmund:15:dortmund|bvb; Barcelona:15:barca; Lech Poznan:55:lech; Znicz Pruszkow:85:znicz; Legia Warsaw:85:legia; Delta Warsaw:95:delta"),
    q(P, "Name a club Michael Owen played for",
      "Liverpool:10; Real Madrid:25:real; Newcastle United:25:newcastle; Manchester United:30:man utd|man united; Stoke City:60:stoke"),
    q(E, "Name a club Samuel Eto'o played for",
      "Barcelona:10:barca; Inter Milan:20:inter|internazionale; Chelsea:25; Everton:40; Mallorca:45; Real Madrid:55:real; Anzhi Makhachkala:55:anzhi; Sampdoria:65; Antalyaspor:70; Espanyol:80; Leganes:85; Konyaspor:85; Qatar SC:90"),
    q(P, "Name a club Ian Rush played for",
      "Liverpool:10; Juventus:30:juve; Leeds United:45:leeds; Newcastle United:55:newcastle; Chester City:55:chester; Wrexham:60; Sheffield United:80:sheff utd|sheffield utd; Sydney Olympic:95"),
    q(E, "Name a club Erling Haaland has played for",
      "Manchester City:10:man city; Borussia Dortmund:15:dortmund|bvb; Red Bull Salzburg:30:salzburg; Molde:50; Bryne:80"),
]))

D.append(("Around the world", "Africa, the Americas and the stars who came to Europe.", [
    q(I, "Name an African country that reached a World Cup quarter-final (up to 2022)",
      "Morocco:12; Cameroon:30; Ghana:30; Senegal:35"),
    q(I, "Name a CAF African Player of the Year winner from 2000 to 2024",
      "Mohamed Salah:10:salah|mo salah; Sadio Mane:15:mane; Didier Drogba:20:drogba; Samuel Eto'o:20:eto o|etoo; Yaya Toure:30:toure; Riyad Mahrez:35:mahrez; Pierre-Emerick Aubameyang:40:aubameyang; Victor Osimhen:40:osimhen; Emmanuel Adebayor:45:adebayor; Ademola Lookman:50:lookman; El Hadji Diouf:60:diouf; Frederic Kanoute:75:kanoute; Patrick Mboma:85:mboma"),
    q(P, "Name a club Yaya Toure played for",
      "Manchester City:10:man city; Barcelona:20:barca; Monaco:50:as monaco; Olympiacos:50; Metalurh Donetsk:80:metalurh; Beveren:80:ksk beveren; Qingdao Huanghai:90:qingdao"),
    q(P, "Name a club Mohamed Salah has played for",
      "Liverpool:10; Chelsea:25; Roma:30:as roma; Fiorentina:45; Basel:45:fc basel; Al Mokawloon:85:arab contractors|el mokawloon"),
    q(I, "Name a CONCACAF country that has played at a men's World Cup (up to 2022)",
      "USA:10:united states|america; Mexico:10; Costa Rica:20; Canada:25; Panama:35; Honduras:40; Jamaica:45; Trinidad and Tobago:50:trinidad|t and t; El Salvador:65; Haiti:75; Cuba:85"),
    q(E, "Name a club Sadio Mane has played for",
      "Liverpool:10; Southampton:25; Bayern Munich:25:bayern; Al Nassr:35:al-nassr; Red Bull Salzburg:50:salzburg; Metz:75:fc metz"),
    q(P, "Name a club Tim Cahill played for",
      "Everton:10; Millwall:30; New York Red Bulls:45:ny red bulls|red bulls; Melbourne City:60:melbourne; Shanghai Shenhua:70:shanghai; Hangzhou Greentown:85:hangzhou; Jamshedpur:90"),
]))

D.append(("Home grounds", "Stadiums old and new, finals and venues.", [
    q(E, "Name a stadium that hosted a Champions League final from 2000 to 2025",
      "Wembley:10; Stade de France:20; Allianz Arena:25:munich; San Siro:25:giuseppe meazza; Ataturk Olympic Stadium:30:ataturk|istanbul; Estadio da Luz:35:da luz|benfica stadium; Santiago Bernabeu:35:bernabeu; Metropolitano:40:wanda metropolitano|riyadh air metropolitano; Old Trafford:45; Millennium Stadium:45:principality stadium|cardiff; Olympiastadion Berlin:45:olympiastadion|berlin; Stadio Olimpico:45:olimpico|rome; Luzhniki:50:moscow; Hampden Park:50:hampden|glasgow; Estadio do Dragao:55:dragao|porto; Olympic Stadium Kyiv:60:nsc olimpiyskiy|olimpiyskiy|kyiv|kiev; Arena AufSchalke:75:veltins arena|gelsenkirchen; Athens Olympic Stadium:65:spyros louis|oaka|athens"),
    q(P, "Name the home ground of a 2024-25 Premier League club",
      "Anfield:10; Old Trafford:10; Emirates Stadium:12:emirates; Etihad Stadium:12:etihad; Stamford Bridge:12; Tottenham Hotspur Stadium:20; St James' Park:20:st james park; Villa Park:20; London Stadium:25; Goodison Park:25:goodison; Selhurst Park:30; Molineux:30; Craven Cottage:30; City Ground:35; Amex Stadium:35:amex|falmer|american express stadium; St Mary's Stadium:40:st marys|st mary's; King Power Stadium:40:king power; Vitality Stadium:45:dean court|vitality; Gtech Community Stadium:50:gtech|brentford community stadium; Portman Road:50"),
    q(P, "Name a ground that a Premier League club has left since 1992",
      "Highbury:12; White Hart Lane:15; Upton Park:20:boleyn ground; Maine Road:20; Goodison Park:25:goodison; The Dell:35:dell; Roker Park:40:roker; Filbert Street:45:filbert; Ayresome Park:50:ayresome; Highfield Road:60; Baseball Ground:60; Burnden Park:60:burnden; Plough Lane:65"),
    q(P, "Name a club that moved to a new stadium since 2000 and has played Premier League football there",
      "Arsenal:10; Tottenham Hotspur:12:tottenham|spurs; West Ham United:15:west ham; Manchester City:20:man city; Brighton and Hove Albion:25:brighton; Brentford:30; Everton:30; Leicester City:35:leicester; Southampton:40; Swansea City:45:swansea; Hull City:55:hull; Cardiff City:55:cardiff"),
    q(I, "Name a host city of Euro 2024",
      "Berlin:10; Munich:12:munchen; Dortmund:20; Hamburg:25; Cologne:30:koln; Frankfurt:30; Stuttgart:30; Gelsenkirchen:40; Dusseldorf:40; Leipzig:40"),
    q(I, "Name a host city of the 2026 World Cup",
      "New York:12:new jersey|new york new jersey|east rutherford; Los Angeles:12:la; Mexico City:15; Miami:20; Toronto:20; Dallas:25:arlington; Boston:30:foxborough; Atlanta:30; Seattle:30; Houston:30; Vancouver:30; Philadelphia:35; San Francisco:40:santa clara|bay area|san francisco bay area; Kansas City:45; Guadalajara:45; Monterrey:50"),
    q(E, "Name a club that played in a European Cup or Champions League final at Wembley",
      "Manchester United:15:man utd|man united; Barcelona:15:barca; Real Madrid:20:real; Bayern Munich:25:bayern; Borussia Dortmund:25:dortmund|bvb; Liverpool:25; AC Milan:40:milan; Benfica:45; Ajax:50; Sampdoria:65; Club Brugge:70:brugge|bruges; Panathinaikos:80"),
]))

D.append(("Gaffer journeys", "Follow the managers around Europe.", [
    q(E, "Name a team Mauricio Pochettino has managed",
      "Tottenham Hotspur:10:tottenham|spurs; Chelsea:20; Paris Saint-Germain:25:psg|paris sg; Southampton:30; USA:40:united states|america|usmnt; Espanyol:60"),
    q(E, "Name a team Antonio Conte has managed",
      "Chelsea:10; Juventus:15:juve; Inter Milan:20:inter|internazionale; Tottenham Hotspur:20:tottenham|spurs; Italy:30; Napoli:30; Atalanta:65; Bari:65; Siena:70; Arezzo:85"),
    q(E, "Name a team Carlo Ancelotti has managed",
      "Real Madrid:10:real; AC Milan:15:milan; Chelsea:15; Bayern Munich:30:bayern; Paris Saint-Germain:30:psg|paris sg; Juventus:35:juve; Everton:35; Napoli:40; Brazil:30; Parma:55; Reggiana:85"),
    q(E, "Name a team Pep Guardiola has managed",
      "Manchester City:10:man city; Barcelona:12:barca; Bayern Munich:20:bayern; Barcelona B:85:barca b|barcelona atletic"),
    q(E, "Name a team Unai Emery has managed",
      "Arsenal:12; Aston Villa:12:villa; Sevilla:20; Paris Saint-Germain:30:psg|paris sg; Villarreal:30; Valencia:40; Spartak Moscow:65:spartak; Almeria:70; Lorca Deportiva:90:lorca"),
    q(E, "Name a team Claudio Ranieri has managed",
      "Leicester City:10:leicester; Chelsea:15; Roma:25:as roma; Juventus:30:juve; Valencia:35; Fulham:40; Inter Milan:40:inter|internazionale; Napoli:45; Fiorentina:45; Monaco:45:as monaco; Watford:45; Atletico Madrid:50:atletico|atleti; Sampdoria:50; Cagliari:40; Parma:60; Nantes:60; Greece:65"),
    q(E, "Name a team Rafael Benitez has managed",
      "Liverpool:10; Chelsea:20; Real Madrid:25:real; Newcastle United:25:newcastle; Valencia:30; Napoli:35; Inter Milan:35:inter|internazionale; Everton:40; Celta Vigo:55:celta; Dalian Yifang:75:dalian; Tenerife:75; Panathinaikos:65; Extremadura:85; Osasuna:85; Real Valladolid:85:valladolid"),
]))

D.append(("Record breakers", "Trebles, streaks and the unbeaten.", [
    q(E, "Name a club that has won the treble of league, domestic cup and European Cup (up to 2025)",
      "Manchester United:10:man utd|man united; Barcelona:15:barca; Manchester City:15:man city; Bayern Munich:20:bayern; Inter Milan:25:inter|internazionale; Paris Saint-Germain:30:psg|paris sg; Celtic:35; Ajax:45; PSV Eindhoven:65:psv"),
    q(E, "Name a club that has won back-to-back European Cups or Champions Leagues",
      "Real Madrid:10:real; AC Milan:25:milan; Bayern Munich:30:bayern; Liverpool:35; Nottingham Forest:40:forest; Ajax:45; Inter Milan:55:inter|internazionale; Benfica:60"),
    q(P, "Name a club that has won the English league title three or more seasons in a row",
      "Manchester United:10:man utd|man united; Manchester City:10:man city; Liverpool:30; Arsenal:45; Huddersfield Town:85:huddersfield"),
    q(P, "Name a player who has made 600 or more Premier League appearances",
      "Ryan Giggs:15:giggs; James Milner:20:milner; Gareth Barry:25:barry; Frank Lampard:40:lampard"),
    q(E, "Name a club that went a whole season unbeaten while winning its top-flight league in England, Spain, Italy, Germany or France",
      "Arsenal:10; Bayer Leverkusen:20:leverkusen; Juventus:40:juve; AC Milan:55:milan; Preston North End:70:preston"),
    q(I, "Name a country that has won both the World Cup and the European Championship",
      "Spain:15; France:15; Germany:15:west germany; Italy:20"),
    q(P, "Name an English club that won the European Cup Winners' Cup",
      "Chelsea:15; Manchester United:25:man utd|man united; Arsenal:30; Tottenham Hotspur:35:tottenham|spurs; Everton:45; West Ham United:50:west ham; Manchester City:60:man city"),
]))

out = pathlib.Path(__file__).resolve().parent.parent / "days"
start = datetime.date(2026, 12, 3)
for i, (theme, blurb, qs) in enumerate(D):
    d = (start + datetime.timedelta(days=i)).isoformat()
    assert len(qs) == 7, (d, theme, len(qs))
    for x in qs:
        assert 2 <= len(x["answers"]) <= 25, (d, x["prompt"])
        assert all(10 <= a["pts"] <= 100 for a in x["answers"]), (d, x["prompt"])
    (out / f"{d}.json").write_text(json.dumps({"date": d, "theme": theme, "blurb": blurb, "questions": qs}, ensure_ascii=False))
    print(d, theme)
print(len(D), "days")
