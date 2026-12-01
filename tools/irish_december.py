"""Square Ball (Irish sport) question bank, 1-9 December 2026.
Same compact format as tools/december.py. Run: python3 tools/irish_december.py -> irish/days/*.json
"""
import json, pathlib, datetime, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from december import q  # noqa: E402  (re-running december.py output is harmless)

GAA, RUG, RAC, OLY, GOLF, SOC = "GAA", "Rugby", "Racing", "Olympics", "Golf", "Soccer"
M = "Munster"

D = []
D.append(("The big ones", "A taste of everything: GAA, rugby, racing, golf, the Olympics and the League of Ireland.", [
    q(GAA, "Name a county that has won the All-Ireland senior football championship",
      "Kerry:10; Dublin:12; Galway:25; Cork:25; Tyrone:25; Meath:30; Donegal:30; Armagh:35; Down:40; Mayo:40; Kildare:45; Cavan:50; Offaly:50; Derry:55; Roscommon:60; Wexford:70; Tipperary:70; Louth:70; Limerick:85"),
    q(GAA, "Name a county that has won the All-Ireland senior hurling championship",
      "Kilkenny:10; Cork:12; Tipperary:15; Limerick:15; Clare:30; Galway:30; Wexford:40; Offaly:50; Waterford:50; Dublin:60; Laois:85; Kerry:90; London:90"),
    q(RUG, "Name a year Ireland won the Six Nations (2000 to 2025)",
      "2023:15; 2009:15; 2018:15; 2024:20; 2014:30; 2015:35"),
    q(RAC, "Name an Irish-trained Grand National winner from 2016 to 2025",
      "Tiger Roll:10; Minella Times:25; Noble Yeats:40; I Am Maximus:45; Nick Rockett:55; Rule The World:70"),
    q(GOLF, "Name a golfer from the island of Ireland who has won a men's major",
      "Rory McIlroy:10:mcilroy|rory; Shane Lowry:15:lowry; Padraig Harrington:15:harrington; Graeme McDowell:25:mcdowell|gmac; Darren Clarke:30:clarke; Fred Daly:90:daly"),
    q(OLY, "Name an Olympic gold medallist for Ireland",
      "Katie Taylor:10; Kellie Harrington:10:harrington; Daniel Wiffen:20:wiffen; Paul O'Donovan:20:paul odonovan|odonovan; Fintan McCarthy:25:mccarthy; Rhys McClenaghan:25:mcclenaghan; Michael Carruth:30:carruth; Ronnie Delany:35:delany; Michelle Smith:40:michelle de bruin|michelle smith de bruin; Pat O'Callaghan:70:pat ocallaghan|ocallaghan; Bob Tisdall:80:tisdall"),
    q(SOC, "Name a club that has won the League of Ireland Premier Division since 2000",
      "Shamrock Rovers:10:rovers|shams; Dundalk:15; Shelbourne:20:shels; Bohemians:30:bohs; St Patrick's Athletic:35:st pats|pats|st patricks athletic; Cork City:35; Sligo Rovers:50:sligo; Drogheda United:60:drogheda"),
]))

D.append(("Four provinces", "Counties, provinces and the grounds they call home.", [
    q(GAA, "Name a county in Ulster",
      "Tyrone:10; Donegal:10; Armagh:10; Derry:15:londonderry; Down:15; Monaghan:20; Cavan:25; Antrim:25; Fermanagh:30"),
    q(GAA, "Name a county in Leinster",
      "Dublin:10; Kilkenny:10; Meath:15; Kildare:15; Wexford:15; Offaly:20; Laois:25; Westmeath:25; Louth:25; Wicklow:30; Longford:35; Carlow:35"),
    q(GAA, "Name a county in Connacht",
      "Galway:10; Mayo:10; Roscommon:20; Sligo:25; Leitrim:30"),
    q(GAA, "Name a county in Munster",
      "Cork:10; Kerry:10; Tipperary:12; Limerick:15; Clare:20; Waterford:20"),
    q(RUG, "Name a stadium an Irish rugby province calls home",
      "Thomond Park:10; RDS Arena:10:rds; Kingspan Stadium:15:ravenhill|affidea stadium; Aviva Stadium:15:aviva|lansdowne road; Dexcom Stadium:30:sportsground|galway sportsground; Musgrave Park:40:virgin media park"),
    q(RUG, "Name an Irish province that has won the Celtic League, Pro14 or URC",
      "Leinster:10; Munster:20; Ulster:50; Connacht:50"),
    q(GAA, "Name a county that has won the Ulster senior football title since 2000",
      "Tyrone:10; Donegal:10; Armagh:15; Derry:25; Monaghan:30; Cavan:50"),
]))

D.append(("Sam and Liam", "All-Ireland finals, finalists and the cups they play for.", [
    q(GAA, "Name a county that has won Sam Maguire since 2000",
      "Dublin:10; Kerry:10; Tyrone:15; Armagh:30; Donegal:30; Galway:45; Cork:45"),
    q(GAA, "Name a county that has won Liam MacCarthy since 2000",
      "Kilkenny:10; Limerick:10; Tipperary:15; Clare:30; Cork:40; Galway:40"),
    q(GAA, "Name a county that has played in an All-Ireland senior football final since 2000",
      "Dublin:10; Kerry:10; Mayo:15; Tyrone:20; Galway:25; Donegal:25; Armagh:30; Cork:40; Meath:60; Down:60"),
    q(GAA, "Name a county that has played in an All-Ireland senior hurling final since 2000",
      "Kilkenny:10; Limerick:10; Tipperary:12; Cork:15; Galway:20; Clare:25; Waterford:40; Offaly:75"),
    q(GAA, "Name a Dublin captain who lifted Sam Maguire from 2011 onwards",
      "Stephen Cluxton:10:cluxton|clucko; James McCarthy:40:mccarthy; Bryan Cullen:60:cullen"),
    q(GAA, "Name a venue that has hosted an All-Ireland senior final",
      "Croke Park:10:croker|jones's road|jones road; Semple Stadium:50:thurles|fbd semple; Polo Grounds:70:new york; Fitzgerald Stadium:85:killarney"),
    q(GAA, "Name a trophy presented to inter-county champions (past or present)",
      "Sam Maguire:10:sam|sam maguire cup; Liam MacCarthy:10:liam|liam mccarthy|liam maccarthy cup; Tailteann Cup:30:tailteann; Joe McDonagh Cup:35:joe mcdonagh; Christy Ring Cup:40:christy ring; Nicky Rackard Cup:50:nicky rackard; O'Duffy Cup:60:oduffy cup|o duffy cup; Lory Meagher Cup:65:lory meagher; Brendan Martin Cup:65:brendan martin; Tommy Murphy Cup:80:tommy murphy"),
]))

D.append(("Green jerseys", "Ireland's rugby team: slams, skippers and World Cups.", [
    q(RUG, "Name a year Ireland won the Grand Slam",
      "2009:15; 2018:20; 2023:20; 1948:60"),
    q(RUG, "Name an Ireland head coach since 1998 (including interim)",
      "Andy Farrell:10:farrell; Joe Schmidt:12:schmidt; Declan Kidney:20:kidney; Eddie O'Sullivan:30:eddie osullivan|osullivan; Warren Gatland:35:gatland; Simon Easterby:55:easterby"),
    q(RUG, "Name a team Ireland have played in a Rugby World Cup quarter-final",
      "New Zealand:10:all blacks; Wales:25; Argentina:30; France:35; Australia:45:wallabies"),
    q(RUG, "Name a country that has won the men's Rugby World Cup",
      "New Zealand:10:all blacks; South Africa:10:springboks; England:25; Australia:30:wallabies"),
    q(RUG, "Name an Ireland captain who lifted the Six Nations trophy (2000 to 2025)",
      "Johnny Sexton:15:sexton|jonathan sexton; Brian O'Driscoll:20:brian odriscoll|bod|odriscoll; Paul O'Connell:25:paul oconnell|poc|oconnell; Rory Best:25:best; Peter O'Mahony:30:peter omahony|pom|omahony"),
    q(RUG, "Name a player who has won 100 or more Test caps for Ireland",
      "Brian O'Driscoll:10:brian odriscoll|bod|odriscoll; Johnny Sexton:15:sexton|jonathan sexton; Ronan O'Gara:20:ronan ogara|rog|ogara; Conor Murray:25:murray; Cian Healy:30:healy|church; Rory Best:30:best; Paul O'Connell:30:paul oconnell|poc|oconnell; Peter O'Mahony:35:peter omahony|pom|omahony; Keith Earls:45:earls; John Hayes:55:hayes|the bull"),
    q(RUG, "Name an Ireland player who won World Rugby Player of the Year",
      "Johnny Sexton:15:sexton|jonathan sexton; Josh van der Flier:30:van der flier|vdf; Keith Wood:40:wood"),
]))

D.append(("Gold rush", "Olympians, world champions and the green baize.", [
    q(OLY, "Name a sport Ireland won a medal in at Paris 2024",
      "Boxing:15; Swimming:15; Rowing:15; Gymnastics:30:pommel horse"),
    q(OLY, "Name an Irish Olympic boxing medallist since 1992",
      "Katie Taylor:10; Kellie Harrington:10:harrington; Michael Carruth:20:carruth; Paddy Barnes:25:barnes; Kenny Egan:30:egan; Michael Conlan:30:conlan; John Joe Nevin:35:nevin; Aidan Walsh:40:walsh; Wayne McCullough:50:mccullough; Darren Sutherland:50:sutherland"),
    q(OLY, "Name an Irish athlete who has won an outdoor World Athletics Championships gold (up to 2023)",
      "Sonia O'Sullivan:15:sonia osullivan|sonia; Rob Heffernan:30:heffernan; Eamonn Coghlan:35:coghlan"),
    q(OLY, "Name an athlete who has won an Olympic athletics medal for Ireland",
      "Sonia O'Sullivan:10:sonia osullivan|sonia; Ronnie Delany:15:delany; John Treacy:30:treacy; Rob Heffernan:35:heffernan; Pat O'Callaghan:50:pat ocallaghan|ocallaghan; Bob Tisdall:60:tisdall"),
    q(OLY, "Name a swimmer who has won an Olympic medal for Ireland",
      "Daniel Wiffen:10:wiffen; Michelle Smith:15:michelle de bruin|michelle smith de bruin; Mona McSharry:30:mcsharry"),
    q(OLY, "Name an Olympic host city where Ireland won a gold medal",
      "Paris:10; Tokyo:15; London:15; Barcelona:25; Atlanta:30; Melbourne:40; Los Angeles:55:la; Amsterdam:70"),
    q("Snooker", "Name a player from the island of Ireland who won the World Snooker Championship",
      "Ken Doherty:15:doherty; Alex Higgins:20:higgins|hurricane; Dennis Taylor:20:taylor"),
]))

D.append(("Fairways and flat caps", "Golf and the racing calendar.", [
    q(GOLF, "Name an Irish golfer who has captained Europe's Ryder Cup team",
      "Paul McGinley:20:mcginley; Padraig Harrington:20:harrington; Darren Clarke:25:clarke"),
    q(GOLF, "Name an Irish golf course that has hosted, or will host, the Ryder Cup or The Open",
      "Royal Portrush:15:portrush; The K Club:20:k club|kildare hotel; Adare Manor:25:adare"),
    q(GOLF, "Name a major Rory McIlroy has won",
      "The Masters:10:masters|us masters; The Open:15:open championship|british open; US Open:20; PGA Championship:25:us pga|pga"),
    q(RAC, "Name a racecourse on the island of Ireland",
      "Leopardstown:10; The Curragh:10:curragh; Punchestown:12; Fairyhouse:15; Galway:15:ballybrit; Listowel:25; Navan:35; Naas:35; Dundalk:40; Killarney:40; Down Royal:45; Limerick:45; Tipperary:50; Gowran Park:50:gowran; Tramore:50; Cork:50:mallow; Clonmel:55; Thurles:55; Wexford:55; Roscommon:55; Kilbeggan:55; Sligo:60; Downpatrick:60; Laytown:60; Bellewstown:65; Ballinrobe:65"),
    q(RAC, "Name a jockey who won the Grand National on an Irish-trained horse (2016 to 2025)",
      "Rachael Blackmore:10:blackmore; Davy Russell:20:russell; Paul Townend:30:townend; Patrick Mullins:45; Sam Waley-Cohen:50:waley cohen; David Mullins:55"),
    q(RAC, "Name one of the four championship races at the Cheltenham Festival",
      "Gold Cup:10:cheltenham gold cup; Champion Hurdle:20; Queen Mother Champion Chase:30:champion chase|queen mother; Stayers' Hurdle:40:stayers hurdle|world hurdle"),
    q(RAC, "Name an Irish Classic (flat racing)",
      "Irish Derby:10:derby; Irish Oaks:25:oaks; Irish 2,000 Guineas:25:irish 2000 guineas|2000 guineas|2 000 guineas; Irish 1,000 Guineas:30:irish 1000 guineas|1000 guineas|1 000 guineas; Irish St Leger:35:st leger"),
]))

D.append(("Championship summer", "Provincial titles and the counties that rule them.", [
    q(GAA, "Name a county that has won the Connacht senior football title since 2000",
      "Galway:10; Mayo:10; Roscommon:25; Sligo:60"),
    q(GAA, "Name a county that has won the Munster senior football title since 2000",
      "Kerry:10; Cork:20; Tipperary:60"),
    q(GAA, "Name a county that has won the Leinster senior football title since 2000",
      "Dublin:10; Meath:30; Kildare:40; Laois:50; Westmeath:60; Louth:70"),
    q(GAA, "Name a county that has won the Munster senior hurling title since 2000",
      "Tipperary:10; Limerick:10; Cork:15; Waterford:30"),
    q(GAA, "Name a county that has won the Leinster senior hurling title since 2000",
      "Kilkenny:10; Galway:20; Wexford:35; Dublin:40"),
    q(GAA, "Name a Munster county that has won Liam MacCarthy",
      "Cork:10; Tipperary:10; Limerick:12; Clare:20; Waterford:30; Kerry:80"),
    q(GAA, "Name a Leinster county that has won Liam MacCarthy",
      "Kilkenny:10; Wexford:20; Offaly:30; Dublin:40; Laois:70"),
]))

D.append(("Away days", "Ireland abroad: Lions, All Blacks, the Tour and the cricket.", [
    q(RUG, "Name a team Ireland played at the 2023 Rugby World Cup",
      "South Africa:10:springboks; New Zealand:10:all blacks; Scotland:15; Romania:35; Tonga:35"),
    q(RUG, "Name a city where Ireland have beaten the All Blacks",
      "Chicago:15; Dublin:15; Dunedin:35; Wellington:35"),
    q(RUG, "Name a country the British and Irish Lions have toured since 1997",
      "South Africa:15; New Zealand:15; Australia:15"),
    q(RUG, "Name an Irishman who has captained the British and Irish Lions on tour",
      "Brian O'Driscoll:10:brian odriscoll|bod|odriscoll; Paul O'Connell:15:paul oconnell|poc|oconnell; Willie John McBride:25:mcbride|willie john; Ciaran Fitzgerald:50:fitzgerald; Tom Kiernan:65:kiernan; Ronnie Dawson:75:dawson; Karl Mullen:80:mullen; Robin Thompson:90; Sam Walker:95"),
    q("Cycling", "Name an Irish rider who has won a stage of the Tour de France",
      "Sean Kelly:15:kelly; Stephen Roche:15:roche; Dan Martin:25; Sam Bennett:25:bennett; Ben Healy:30:healy; Shay Elliott:70:elliott; Martin Earley:80:earley"),
    q("Cycling", "Name an Irish rider who has won a Grand Tour (Tour, Giro or Vuelta)",
      "Stephen Roche:10:roche; Sean Kelly:25:kelly"),
    q("Cricket", "Name a Test-playing nation Ireland have beaten at a men's 50-over or T20 World Cup",
      "England:10; Pakistan:20; West Indies:35; Bangladesh:45; Zimbabwe:50"),
]))

D.append(("Local heroes", "Bainisteoirí, provinces and the League of Ireland.", [
    q(GAA, "Name an Ulster county that has won Sam Maguire",
      "Tyrone:10; Donegal:12; Armagh:12; Down:20; Derry:30; Cavan:35"),
    q(GAA, "Name a Connacht county that has won Sam Maguire",
      "Galway:10; Mayo:15; Roscommon:40"),
    q(GAA, "Name a Leinster county that has won Sam Maguire",
      "Dublin:10; Meath:15; Offaly:35; Kildare:40; Louth:60; Wexford:70"),
    q(GAA, "Name a Dublin senior football manager since 2000",
      "Jim Gavin:10:gavin; Dessie Farrell:15:farrell; Pat Gilroy:25:gilroy; Ger Brennan:30:brennan; Paul Caffrey:45:pillar caffrey|pillar|caffrey; Tommy Lyons:55:lyons; Tommy Carr:65:carr"),
    q(GAA, "Name a Kerry senior football manager since 2000",
      "Jack O'Connor:10:jack oconnor|oconnor; Eamonn Fitzmaurice:25:fitzmaurice; Peter Keane:30:keane; Paidi O Se:35:paidi|paidi o se|o se; Pat O'Shea:50:pat oshea|oshea"),
    q(SOC, "Name a club that won the FAI Cup from 2015 to 2024",
      "Dundalk:15; St Patrick's Athletic:15:st pats|pats|st patricks athletic; Derry City:25:derry; Shamrock Rovers:25:rovers|shams; Cork City:30; Drogheda United:40:drogheda"),
    q(SOC, "Name a Dublin club that has won the League of Ireland",
      "Shamrock Rovers:10:rovers|shams; Shelbourne:15:shels; Bohemians:15:bohs; St Patrick's Athletic:20:st pats|pats|st patricks athletic; Drumcondra:60; St James's Gate:70:st jamess gate|st james gate; Dolphin:85"),
]))

if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent.parent / "irish" / "days"
    out.mkdir(parents=True, exist_ok=True)
    start = datetime.date(2026, 12, 1)
    for i, (theme, blurb, qs) in enumerate(D):
        d = (start + datetime.timedelta(days=i)).isoformat()
        assert len(qs) == 7, (d, theme)
        (out / f"{d}.json").write_text(json.dumps({"date": d, "theme": theme, "blurb": blurb, "questions": qs}, ensure_ascii=False))
        print(d, theme)
