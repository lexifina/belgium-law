# Ministerieel besluit van 11 maart 2005 houdende goedkeuring van de GRB-specificaties in uitvoering van het decreet van 16 april 2004 houdende het Grootschalig Referentie Bestand

### Artikel 1.

De GRB-specificaties, vastgesteld door de stuurgroep GIS-Vlaanderen, in uitvoering van artikel 6 van het decreet van 16 april 2004 houdende het Grootschalig Referentie Bestand en gevoegd als bijlage I bij dit besluit, worden goedgekeurd.

### Artikel 2.

Dit besluit treedt in werking op de datum van de bekendmaking ervan in het Belgisch Staatsblad.

Index

1. Inleiding

2. GRB-terminologie

2.1. Objectgerichtheid

2.2. Identificatoren

2.3. GRB-specificaties

3. Het opmeten van grootschalige geografische gegevens

3.1. FLEPOS

3.2. Data-inwinning

3.2.1. aanmaakspecificaties

3.2.2. aanmaaktechnieken

3.2.3. GRB-skeletbestekken

4. De opname van grootschalige geografische gegevens in het GRB

4.1. Referentiegegevens

4.2. GRB-entiteiten volgens de GRB-terreinclassificatie

4.3. Overzicht thema's en entiteiten van GRB

4.4. Kwaliteitspecificaties

4.5. Databankspecificaties en beheer van de GRB-databank

5. De uitwisseling van gegevens met het GRB

5.1. Algemeen

5.2. Productspecificaties

5.2.1. productstructuur

5.2.2. update-versies

5.3. Bijhoudingsspecificaties

5.3.1. meldingsprocedure

5.3.2. opdrachtdefiniëring

5.3.3. data-inwinning

5.3.4. grafische integratie

5.3.5. integratie van gegevens in GRB-beheersdatabank

5.3.6. productverspreiding

5.4. Uitwisseling met andere databronnen

6. Lexicon

1. INLEIDING

Deze bijlage omvat de minimum technische bepalingen inzake

• Het opmeten van grootschalige gegevens.

• De opname van grootschalige geografische gegevens in het GRB.

• De uitwisseling van gegevens met het GRB.

Een eerste hoofdstuk is gewijd aan specifieke GRB-terminologie en definities.

2. GRB-TERMINOLOGIE

In tegenstelling tot de kaartgerichte initiatieven volgt het GRB een objectgerichte databank benadering.

2.1. Objectgerichtheid

De term objectgericht slaat in deze context op de aanwezigheid van gegevens die rechtstreeks verwijzen naar terreinobjecten (zie figuur 1).

Een object is een onafhankelijk en herkenbaar fenomeen van de werkelijkheid dat kan gelokaliseerd worden op het aardoppervlak. De beschrijvende waarneembare elementen van een object worden eigenschappen genoemd. De wezenlijke karakteristieke eigenschappen van een dergelijk object heten kenmerken. In het dagelijkse leven worden de kenmerken van de objecten aangegrepen om de veelheid van fenomenen te typeren en groeperen volgens min of meer conventionele definities. Objecten kunnen tot een zelfde definitie behoren, maar toch bepaalde afwijkende kenmerken bezitten. Een deel van een verzameling objecten waarvan minstens één

kenmerk niet in de definitie van het object is opgenomen, kunnen in de databank aanleiding geven tot het ontstaan van verschillende types.

De databank ordent de objecten volgens databankentiteiten. Dit zijn abstracties van objecten met gelijkaardige eigenschappen. De kenmerken en eigenschappen van de objecten worden naargelang de entiteit gemodeleerd in attributen, met een domein of bereik voor bijbehorende waarden. Een databankexemplaar omvat de voorkomende gegevens van een opgenomen object met een waarde voor elk attribuut. Bepaalde attributen zullen een verdere typering van de entiteit mogelijk maken, uitgaande van afwijkende kenmerken die niet in de definitie zijn opgenomen.

Een verband dat entiteiten samenbrengt volgens structurele relaties, noemt men conventioneel een thema. In beginsel gaat het om verbanden die een nevenschikkend of een beschrijvend karakter bezitten, zo zijn er bijvoorbeeld zowel wegknopen als tussenliggende wegverbindingen nodig om een operationeel wegnetwerk op te bouwen. Het thema schept een afgelijnd ontwikkelingskader dat toelaat de specificaties van de samengevoegde entiteiten fijner op elkaar af te stemmen. De entiteiten behouden evenwel hun zelfstandigheid bij inwinning, bijhouding en gebruik.

Uit de objectgerichte databank is een product op de klassieke laaggerichte manier, bedoeld voor de CAD-systemen af te leiden. Een zogenaamde DXF-layer bevat gegevens van één of meerdere databankexemplaren terwijl gegevens van een databankexemplaar kunnen opgeslagen worden op verschillende DXF-layers.

figuur 1: niet opgenomen

2.2. Identificatoren

De herkenbaarheid van het terreinobject impliceert dat het exemplaar in de databank er éénduidig mee in verband kan gebracht worden. Daarom is het gebruik van een unieke identificator per exemplaar noodzakelijk. Hierbij worden de volgende regels gerespecteerd :

• de identificator is per definitie een volgnummer zonder betekenis of functie (een sleutel volgens de relationele theorie);

• de nummering geschiedt onafhankelijk per entiteit (of laag);

• er is slechts één instantie bevoegd voor de definitieve toekenning van identificatoren.

Objectidentificatie in GRB gebeurt aan de hand van 2 ID's : een objectID en een unieke ID.

De objectID (oidn) is de directe link naar een terreinobject. De waarde voor de ID blijft steeds dezelfde.

De unieke ID (uidn) is de directe link naar de « verschijningstoestand » van een terreinobject. Een terreinobject kan inderdaad veranderen van vorm of van eigenschappen. Wanneer deze wijziging ook in de databank wordt aangebracht, dan krijgt de record een nieuwe uidn.

Een identificator kan slechts één enkele maal gebruikt worden. Verdwijnt een terreinobject, dan verdwijnt het overeenkomstig exemplaar en wordt de bijbehorende identificator passief gemaakt. Dit passieve gegeven wordt als archief en voor historische reconstructie bewaard. Aan een nieuw databank exemplaar wordt steeds een nooit eerder gebruikte identificator toegekend.

2.3. GRB-specificaties

Er zijn een aantal specificaties ontwikkeld die aan een specifiek doel of gebruik tegemotkomen.

Volgende sets specificaties zijn vastgelegd :

• De aanmaakspecificaties : een specificatie in bestekvorm die gebruikt wordt om de aanmaak van GRB door externe aannemers mogelijk te maken.

• De databankspecificaties : een specificatie die de gegevens van het GRB beschrijft in het databanksysteem, bedoeld voor het beheer en de processen van bijhouding van de GRB-gegevens.

• De procutspecificaties : specificaties die de technische kenmerken van de GRB-producten beschrijven ten behoeve van de gebruikers.

• De skeletspecificaties : een specificatie voor GRB-compatibele terrestrische opmetingen.

• De bijhoudingsspecificaties : specificaties die moeten toelaten dat de gebruikers actief gegevens kunnen aanleveren in het kader van de GRB-bijhouding. De opmeting van de nieuwe data gebeurt op basis van de skeletspecificaties, variant bijhouding.

• De kwaliteitsspecificaties : het geheel van afspraken en normen omtrent de uitvoering van kwaliteitscontroles op de GRB-gegevens.

3. HET OPMETEN VAN GROOTSCHALIGE GEOGRAFISCHE GEGEVENS

3.1. FLEPOS

FLEPOS staat voor FLEmish POsition Service, een op satellietnavigatie-gebaseerd plaatsbepalingsysteem met centimeter nauwkeurigheid.

FLEPOS biedt als operationeel systeem voor uniforme en nauwkeurige plaatsbepaling de vereiste stabiliteit die nodig is om diverse metingen uit talrijke bronnen met elkaar te integreren, vandaar dat zij als grondslag wordt opgelegd voor de bepaling van de geografische coördinaten bij de GRB-specificaties (cfr. Art. 7). De opmeting van de data gebeurt in het Lambert-BD72/50 systeem en de hoogtes worden geregistreerd t.o.v. TAW.

3.2. Data-inwinning

3.2.1. aanmaakspecificaties

De aanmaakspecificaties worden opgemaakt t.b.v. de bestekken voor de aannemers. De aannemer dient de data volgens deze aanmaakspecificaties aan het Agentschap voor Geografische Informatie Vlaanderen te bezorgen. Hierbij wendt hij een aantal technieken aan.

Allereerst wordt van de betrokken projectzone een fotovlucht gerealiseerd. Deze grootschalige luchtopnames worden gebruikt voor de aanmaak van orthofoto's en de fotorestitutie. Aanvullend worden gegevens ingewonnen m.b.v. terrestrische technieken op het terrein. Eventueel dient de aannemer rekening te houden met recuperatie

van bestaand materiaal. Tenslotte dient hij via de methode van de herinterpretatie administratieve percelen op te bouwen.

3.2.2. aanmaaktechnieken

3.2.2.1. fotogrammetrie

luchtfoto's

De luchtfoto's worden genomen met een metrische camera op een fotoschaal die aan de vereisten van een grootschalige kartering beantwoordt. Na keuring worden deze luchtfoto's verwerkt tot digitale rasterbestanden met een minimale grondresolutie van 8 cm, RGB (24 bit).

orthofoto's

Voor aanmaak van orthofoto's en de verdere verwerking van de fotorestitutie wordt een aerotriangulatie en blokvereffening uitgevoerd. Daarnaast wordt een digitaal hoogtemodel gebruikt met een minimum grid van 50 x 50 meter voor de opbouw van de orthofoto.

Deze orthofoto's worden aangewend voor de controle van de gegevens en voor de aanmaak van de administratieve percelen.

fotorestitutie

Op basis van fotorestitutie worden de entiteiten in een 3-D zicht geïnventariseerd. De fotorestitutie biedt het voordeel de achterliggende gevels in afgesloten huizenblokken vlot te digitaliseren, daar waar een terrestrische, topografische meting niet evident is.

3.2.2.2. terrestrische opmetingen

Op het terrein dienen nog een aantal entiteiten aangevuld, gecorrigeerd of nieuw opgemeten.

Entiteiten die een hoge procisie vragen worden op het terrein met behulp van tachymetrische instrumenten en GPS-ontvangers opgemeten. Een bijzondere vorm van terrestrische opmeting betreft het skeletbestek, dat aangewend kan worden voor ad-hoc metingen. De kernbepalingen van het skeletbestek zijn opgesteld dat een

maximale recupereerbaarheid in het GRB kan worden gerealiseerd. Ze vormen tevens de basis voor de bijhoudingsmetingen voor het GRB. Voor entiteiten die een lagere precisie vragen, kunnen ook andere meettechnieken volstaan.

3.2.2.3. recuperatie

Indien er bestaand materiaal aanwezig is en dat voldot aan de kwaliteitsspecificaties van het GRB, kan dit geheel of gedeeltelijk gerecupereerd worden in het GRB. De aannemer dient deze gegevens, waar die nog actueel zijn, te integreren in het GRB.

3.2.2.4. methodiek herinterpretatie percelen

Op basis van de orthofoto's, de reeds gekarteerde exemplaren van het GRB en de KADSCAN/KADVEC bestanden, wordt een herinterpretatie uitgevoerd van de kadastrale percelen tot administratieve percelen. Het administratief perceel is een grafische voostelling van de vermoedelijke ligging van het kadastraal perceel, waarbij de perceelsgrenzen werden geïnterpreteerd rekening houdend met de terreinsituatie.

3.2.3. GRB-skeletbestekken

De GRB-skeletbestekken vormen een set van gestandaardiseerde technische bepalingen met het oog op de oplevering van GRB-compatibele gegevens via gangbare teerestrische opmetingen in gebieden waar geen GRB-producten beschikbaar zijn. Er bestaan verschillende varianten van het GRB-skeletbestek rekening houdende

met sectoriële « aanvullingen » en toepassingspecifieke « opties ». De modulaire aanpak bevordert het verwijzen naar gemeenschappelijke sets van GRB-speficiaties onder de vorm van kant en klare bestekken.

De gemeenschappelijke basis van elk van deze GRB-skeletvarianten wordt gevormd door de zogenaamde « kernbepalingen ».

De gegevens volgend uit de kernbepalingen bestaan onder de vorm van DXF-bestanden en zijn uitsluitend referentiegegevens die in aanmerking komen voor recuperatie bij de GRB-projectkarteringen. De kernbepalingen vormen tevens de basis voor de GRB-skeletmetingen ten behoeve van de bijhouding.

4. DE OPNAME VAN GROOTSCHALIGE GEOGRAFISCHE GEGEVENS IN HET GRB

4.1. Referentiegegevens

In eerste instantie is het GRB een grootschalige kartering. Terreingegevens worden met een precisie ingewonnen die een normaal gebruik toelaten in het schaalbereik 1/250 - 1/2500.

Het gebruik van de term grootschalig referentiebestaand duidt aan dat de opgenomen gegevens als referentie dienen voor bijkomende thematische gegevens. Als criterium voor opname in het hierna voorgestelde GRB-model worden enkele eenvoudige vuistregels gehanteerd. Een gegeven wordt weerhouden indien :

• het mogelijk is een volledige en ondubbelzinnige specificatie op te maken;

• de opgenomen informatie aangesproken wordt door verscheidene gebruikers;

• verschillende processen of applicaties de opgeslagen gegevens verwerken;

• de informatie noodzakelijk is voor de uitbouw van andere, externe gegevensbanken.

De entiteit « gebouw » illustreert op duidelijke wijze het voorkomen van een harde definitie van meerdere gebruikers (nutsbedrijven en administraties), van meerdere toepassingsmogelijkheden (leidingregistratie en vergunningenbeleid) evenals mogelijke koppelingen naar een extern gegevensbestand (bewoners).

Indien een gegeven niet aan de vuistregels beantwoordt, dan wordt het in beginsel niet als referentiegegeven weerhouden.

Tenslotte worden de gegevens beheerd als een bestand en niet langer als een snel verouderende kaart. De belangrijkste voordelen ten opzichte van een puur cartografische benadering zijn de beheersbaarheid van een grote hoeveelheid geografische informatie, de integratie van de gegevens in een GIS-omgeving, de reproduceerbaarheid in verschillende vormen en het inzetten van uitgebreide controletools voor de kwaliteitsbeheersing. Daarenboven biedt ene databankomgeving meer mogelijkheden voor een gecontroleerde bijhouding.

4.2. GRB-entiteiten volgens de GRB-terreinclassificatie

Bij de inventarisatie wordt het terrein beschouwd als een verzameling van onafhankelijke fenomenen (« objecten ») die volgens entiteiten worden gegroepeerd. Voor elke entiteit is een beschrijvende fiche met o.a. de definitie, de types, selectiecriteria, voorwaarden, kwaliteitsacpecten en attributen. Entiteiten worden gegroepeerd tot

een thema. Enkel die terreingegevens die duidelijk te specificeren zijn en waarvoor de referentiewaarde ontegensprekelijk vaststaat, worden opgenomen in de databank.

De GRB-producten bevatten gegevens afgeleid uit de GRB-databank, de zogenaamde productentiteiten. Deze productentiteiten zijn te onderscheiden via de naamgeving van de bestanden. Er wordt hierbij gebruik gemaakt van handige en goed herkenbare acroniemen.

4.3. Overzicht thema's en entiteiten van GRB

Thema

|

Entiteit

|

Beschrijving

|

Type

|

Mkr - meetkundige referentie

|

mkp

|

planimetrisch geodetisch punt

|

|

|

mkv

|

GPS-verdichtingspunt

|

|

Inr - inrichtingselementen

|

gbg

|

gebouw aan de grond

|

1: hoofdgebouw

2: bijgebouw

3: gebouw afgezoomd met virtuele gevels

|

adr

|

deelcomponent adres

|

|

gvl

|

gevellijn van een gebouw

|

1: terrestrisch gemeten gevellijn

2: fotogrammetrische gevellijn (dakoversteek met terugzetting)

3: fotogrammetrische gevellijn (dakrand)

4: fotogrammetrische gevellijn (dakoversteek)

5: gerecupereerde gevellijn uit bestaand kaartmateriaal

6: geconstrueerde gevellijn

7: niet-duurzame gemene gevellijn

8: kadastrale gevellijn

9: fictieve gevellijn

10: gedeeltelijke terrestrisch gemeten gevellijn (gevelstuk)

|

gvp

|

gevelpunt van een gebouw

|

1: terrestrisch gemeten gevelpunt

2: fotogrammetrisch gevelpunt (dakoversteek met terugzetting)

3: fotogrammetrisch gevelpunt (dakrand)

4: fotogrammetrisch gevelpunt (dakoversteek)

5: gerecupereerd gevelpunt uit bestaand kaartmateriaal

6: geconstrueerd gevelpunt

7: niet-duurzame gemeen gevelpunt

8: kadastrale gevelpunt

9: fictieve gevelpunt

10: gevelstukpunt

|

gba

|

gebouwaanhorigheid

|

1: verdieping

2: afdak

3: loopbrug

4: trap

5: zichtbare onderkeldering

6: ingezonken geragetoegang

7: uitbreiding

10: dakoversteek

11: verheven garagetoegang

|

knw

|

kunstwerk

|

1: overbrugging

2: waterbouwkundige constructie

3: cultuur-historisch monument

4: hoogspanningsmast/openbare TV-mast

5: pijler

6: rooster

7: schoorsteen

8: koeltoren

9: silo, opslagtank

10: cabine

11: watertoren

12: tunnelmond

13: chemische installatie

22: golfbreker

23: havenpier

24: staketsel

|

wga

|

wegaanhorigheid

|

1: bushok

2: telefooncabine

3: overdekte fietsstalling

5: bergplaats

|

Wbn - wegbaan

|

wbn

|

wegbaan

|

1: kruispuntzone

2: wegsegment

|

Trn - terrein

|

trn

|

terrein

|

|

Sbn - spoorbaan

|

sbn

|

spoorbaan

|

|

Wgo - wegopdeling

|

wgo

|

wegopdeling

|

1: grens circulatiezone zwakke weggebruiker (wcz)

2: grens onverharde zone (woz)

3 : rand van de rijbaan (wrb)

|

Wgi - weginrichting

|

wpi

|

puntvormige weginrichting

|

1: paal

2: meerpaal

4: brandkraan

5: grenspaal

6: paal waarop een publieke telefoon is gemonteerd, praatpaal

|

wli

|

longitudinale weginrichting

|

1: verhoogde boord- of kantsteen

2: muur, stootband

3: vangrail

9: niet-afgeboorde verhoging

|

wti

|

transversale weginrichting

|

1: verhoogde drempel

2: verlaging

|

wrl

|

spoorrail

|

|

Wtr - oppervlaktewater

|

wtz

|

watergangzone

|

|

wgl

|

rand van watergang

|

1: reële grenslijn

2: benaderde grenslijn

3: virtuele grenslijn

|

wgr

|

gracht

|

|

wri

|

zichtbaar putdeksel

|

1: crikelvorming putdeksel

2: vierkant putdeksel

|

Kad - kadastrale indeling

|

adp

|

adp administratieve percelen

|

|

prp

|

zichtbare grenspaal

|

|

Grb - grb-ondersteunende entiteiten

|

inv

|

zone van inventarisatieopdracht

|

1: GRB initiële kartering

2: GRB-skeletmeting

3: GRB-bijhoudingsproject

4: GRB-skeletmeting in het kader van de bijhouding

5: CARDIB-kartering

6: Netmanagement-kartering

7: Interelectra-kartering

8: HAVI-kartering

9: Alfanumerieke inventarisatie

10: adp-opdracht

|

ano

|

zone van anomalie

|

|

Wegennetwerk

|

wvb

|

wegverbinding

|

|

wkn

|

wegknoop

|

|

Waterwegennetwerk VHA

|

vhag

|

vha-gewestcode

|

|

vhas

|

vha-segmentcode

|

|

4.4. Kwaliteitspecificaties

De kwaliteit van gegevens is sterk bepalend voor het gewenste gebruik, vooral in relatie met themalagen die zelf door een eigen kwaliteit gekenmerkt worden. Kwaliteit wordt beschreven door alle kenmerken en eigenschappen van de verzamelde gegevens die bijdragen tot het vermogen te voldoen aan uitdrukkelijke of impliciete noden. De kwaliteit wordt dus vooral benaderd vanuit de gebruiksverwachtingen. Zo wordt bijvoorbeeld een gebeidsdekkende inventaris verwacht van het GRB die bovendien direct bruikbaar is binnen een geografisch informatie systeem (GIS). Dit vraagt specifieke aandacht naar volledigheid enerzijds en digitale en grafische

consistentie anderzijds. De behoeft naar de volledigheid van GRB- gegevens varieert afhankelijk van de interessegebieden van de gebruikers. Zo worden gegevens in het binnengebied doorgaans minder streng gecontroleerd dan gegevens met betrekking tot het openbaar domein. Dit komt overeen met de verwachtingen van de gebruikers.

Ook de positionele precisie is functie van kwaliteit. Zo willen landmeters gebruik maken van zeer precieze GRB-grondslaggegevens voor de aansluiting van bijhoudingsmetingen terwijl de tekenkamers van de nutsbedrijven een zekere precisie vragen met het oog op het gebruik van GRB-gegevens voor leidingregistratie.

De kwaliteit wordt in het geval van de GRB-gegevens gemeten aan de hand van de kwaliteitsindicator AQL. Dit is het percentage fouten in GRB dat omzeggens steeds zal aanvaard worden tijdens controle. Het is immers onmogelijk om in deze context een foutloos bestand te eisen van de uitvoerder. Fouten die in de databank gekend

zijn worden in het product aangegeven via de afgeleide entiteit anomalie (ano).

De AQL-waarden (en dus de kwaliteit van de GRB-gegevens) variëren in functie van :

• de verwachtingen en interessegebied van gebruikers;

• de specificaties van entiteiten : waar worden moeilijkheden verwacht ?;

• de karteringstechniek die gebruik werd voor de inwinning;

• de kostprijs om de kwaliteit van de gegevens ter verzekeren;

• de precisie waarmee het object in het terrein aan te meten is, onafhankelijk van de gebruikte karteringstechniek.

In een karteringsproject kan de uitvoerder gebruik maken van drie karterings-technieken :

• terrestrische metingen;

• restitutie via luchtfotogrammetrie;

• conversie van bestaand grootschalig kaartmateriaal.

Dit betekend dat de positionele precisie van GRB-gegevens als volgt kan beschreven worden :

• terrestrische metingen leveren doorgaans de meest precieze resultaten op. Deze gegevens worden gebruikt om bijhoudingsmetingen aan te sluien aan Lambert BD72/50. Er wordt gemiddeld slechts 2,5 % overschrijdingen boven 15 cm toegestaan binnen een stukje GRB;

• de inspanningen die gebeuren via luchtfotogrammetrie zijn minder precies. Doorgaans worden deze gebruikt in functie van :

• leidingregistratie : er wordt gemiddeld slechts 2,5 % overschrijdingen boven 30 cm toegestaan;

• cartografische visualisatie : er wordt gemiddeld slechts 2,5 % overschrijdingen boven 50 cm toegestaan.

De drempelwaarden die hierboven vermeld worden zijn van toepassing op een puntsgewijze evaluatie binnen een steekproef. De kwaliteitsindicator voor het volledige punten- of lijnenveld is vanzelfsprekend strenger en kan hiervan afgeleid worden.

Bij de aanmaak van de GRB-data refereert de actualiteit naar de leveringsdatum van de deellevering door de aannemer. Voor de percelen verwijst die naar de kadastrale toestand van de op dat moment beschikbare KADSCAN-KADVEC bestanden.

Fouten die in de databank gekend maar nog niet verbeterd zijn worden in het product aangegeven via de afgeleide entiteit anomalie (ano). Deze entiteit wordt algemeen genomen gebruikt voor het aankondigen van veranderingen in de GRB-gegevens, bijvoorbeeld naar aanleiding van terreinmutaties (heraanleg van een weg, nieuw gebouw, ...) en/of vastgestelde fouten tijdens de kwaliteitscontrole.

4.5. Databankspecificaties en beheer van de GRB-databank

De databankspecificaties regelen de opname en het beheer van de GRB-gegevens in de databank.

Bij invoeren van de data in de GRB-databank worden nog een aantal extra controles uitgevoerd naar topologische regels (bv. aansluiting tussen 2 GRB-projectzones, ...), consistentieregels tussen de verschillende entiteiten, opbouw historiek en toekenning unieke identificatoren. Aan ieder exemplaar wordt volgens de

databankspecificaties een objectidentificator (oidn) en een unieke identificator (uidn) toegekend. Ieder exemplaar in de databank heeft een levensloop (ontstaan, eventueel wijzigen, verdwijnen). Op deze manier kan historiek in de databank opgebouwd worden en deze vormen ook de basis voor de bijhouding.

De anomalieën, dit zijn geverifieerde GRB-afwijkingen, worden eveneens in de databank beheerd en opgevolgd.

5. DE UITWISSELING VAN GEGEVENS MET HET GRB

5.1. Algemeen

Eenmaal de gegevens van de aannemers goedgekeurd zijn, worden de GRB-data in de GRB-databank gebracht. Er worden unieke udentificatoren toegekend. De uitwisseling met de GRB-databank start bij de aanmaak van een product van het GRB. Dit product kan ofwel een databank ofwel een klassieke kaartvoorstelling inhouden. Op basis van dit product zal een communicatie ontstaan met de GRB-databank, onder vorm van melding van wijzigingen. De bijhouding vormt de belangrijkste wisselwerking van data met het GRB.

Het GRB biedt een aantal sleutels aan (perceelsidentificatie, adres, wegregistratie, ...) waardoor een koppeling mogelijk gemaakt wordt met andere externe databronnen. Zo levert het GRB de geografische referentie aan voor thematische gegevens. Een Ruimtelijk Uitvoeringsplan (RUP) kan gebaseerd zijn op de geografische referentie van het GRB. Dit wordt schematisch voorgesteld in onderstaande figuur :

Figuur 2 : GRB-uitwisseling (niet opgenomen)

Centraal staat de GRB-databank met zijn referentiegegevens. Koppeling via sleutelvelden is mogelijk met andere informatiesystemen (bv. het adres). Het GRB-kader omvat het breder draagvlak van het GRB, met de omschrijving van het decretaal kader, de organisatie van het GRB, de ondersteuning en modelijke toepassingen van GRB, de methodiek van gegevensuitwisseling en in het bijzonder de bijhouding.

5.2. Productspecificaties

5.2.1. productstructuur

De GRB-gegevens worden naar inhoud in entiteiten of geografische lagen ingedeeld. Voorbeelden van entiteiten zijn gbg (gebouw aan de grond) en wbn (wegbaan). De gegevens met betrekking tot deze entiteiten kunnen in verschillende producten van het Agentschap voor Geografische Informatie Vlaanderen opgenomen worden. Een aantal entiteiten in GRB worden afgestemd op basis van andere beheersdatabanken (VHA, CRAB, A.A.P.D.) en verzekeren de comptabiliteit met de entiteiten uit deze beheersdatabanken. Zo bestaat het waterlopennetwerk in GRB uit een extract van de VHA. Waar dit relevant is wordt adresinformatie uit het CRAB in de producten opgenomen. Zo bevat de entiteit gbg (gebouw aand e grond) straatnaam- en huisnummergegevens; de entiteit wvb (wegverbinding) bevat straatnaaminformatie. De administratieve percelen (adp) verwijzen via de perceelsidentificatie naar de kadastrale percelen, beheer door de A.A.P.D.

Met betrekking tot het GRB worden producten aangemaakt volgens 2 verschillence types formaten : enerzijds als een set van GIS-bestanden, anderzijds als een digitale kaart. De GIS-bestanden stellen de individuele GIS-gebruikers in staat om de referentiegegevens te integreren in hun eigen GIS-omgeving. Ze kunnen zonderproblemen gecombineerd worden met gebruikerseigen thematische bestanden.

De digitale kaart van het GRB is gestructureerd in verschillende DXF-lagen. Dit product is in eerste instantie bedoeld voor ontwerpers en tekenaars in alle segmenten van AM/FM. Daarnaast vormt dit product tevens een belangrijke schakel in het GRB-bijhoudingsproces.

In deze digitale kaart zijn de gegevens verwerkt van alle GRB-entiteiten zoals vermeld in tabel 1. Straatnaam- en huisnummergegevens uit het CRAB en de naam van waterlopen uit het VHA-product zijn als tekst geïntegreerd.

De opname van de GRB-gegevens in zogenaamde GRB-karteringsprojecten gebeurt hoofdzakelijk in 2D. Nochtans zijn er reeds lange tijd mogelijkheden voor het aanleveren van 3D-informatie, zowel via terrestrische metingen als via fotogrammatrische methodes. Het Agentschap voor Geografische Informatie Vlaanderen heeft ervoor geopteerd in het

GRB-model enkel hoogtegegevens op te slaan voor volgende entiteiten :

• meetkundig verdichtingspunt van het planimetrisch geodetisch (mkp);

• meetkundig verdichtingspunt (mkv);

• putdeksels (wri).

Alle overige entiteiten hebben enkel een x,y-coördinaat binnen Lambert BD72/50.

5.2.2. update-versies

5.2.2.1. delta-versies

Delta-versies leveren de verschillen aan t.o.v. de vorige versie van de GIS-bestanden van GRB. Het voordeel is dat ze beperkt in omvang en vrij snel aan te leveren zijn.

5.2.2.2. complete dataset updates (per jaar)

Minimaal 1 maal per jaar zal een nieuwe versie uitgebracht worden met de bijgewerkte GRB-data; dit is steeds het startbestand om verder met delta versies te werken.

In principe zal het digitale kaart product steeds een volledig nieuwe datset inhouden.

5.3. Bijhoudingsspecificaties

De bijhouding is een organisatie-overschrijdend proces waarbij oa. gegevensuitwisseling plaatsvindt. Er bestaan specificaties voor melding, opdrachtdefiniëring, data-inwinning, data-verwerking, kwaliteitscontrole, gegevensuitwisseling en distributie.

5.3.1. meldingsprocedure

Een afwijking definiëren we als elke situatie waarbij het GRB niet overeenkomt met de terreinsituatie. Dit kan zowel een terreinmutatie als een fout/onvolledigheid van de bestaande GRB-data inhouden. De melding van een afwijking wordt op een gestructureerde manier aan het Agentschap voor Geografische Informatie Vlaanderen overgemaakt. Zoals in het GRB-decreet, art. 13 gestipuleerd dienen gebruikers van het GRB afwijkingen te melden aan het Agentschap voor Geografische Informatie Vlaanderen.

Het Agentschap voor Geografische Informatie Vlaanderen controleert de afwijking en de anomalie wordt in de databank opgenomen, todat er een nieuwe gegevens voor die afwijking beschikbaar komen.

5.3.2. opdrachtdefiniëring

Het definiëren van terrestrische meetopdrachten in het scenario van bijhouding steunt op een aantal richtlijnen omtrent de aan te leveren basisgegevens (het zogenaamde « GRB-extract ») en de ruimtelijke en inhoudelijke beschrijving van de karteringsopdracht. Ook de verwijzing naar de relevante GRB-skeletspecificaties wordt in deze fase verzorgd.

5.3.3. data-inwinning

In de meeste gevallen zal de inwinning gebeuren aan de hand van terrestrische metingen. Hiervoor wordt gebruik gemaakt van de GRB-skeletvariant bijhouding als set van minimale bepalingen voor de oplevering van GRB-compatibele gegevens. Doorgaans zullen deze specificaties toegepast worden op as-built plannen, bijvoorbeeld

horende bij een wegenisdossier. De kwaliteitsspecificaties die deel uitmaken van de GRB-skeletvariante bijhouding zorgen ervoor dat de recuperatie van de aangeboden gegevens de kwaliteit van de GRB-databank niet doet afnemen na verloop van tijd.

Voor andere afwijkingen is de recuperatie van bestaande karteringsprocessen niet mogelijk. De specificaties voor data-uitwisseling met externe databanken van diverse partners zorgen ervoor dat de bijhouding in de private ruimte zo goed als mogelijk wordt uitgevoerd. Waar nodig zal getracht worden de overige anomalieën

weg te werken via gerichte bijhoudingsprojecten.

5.3.4. grafische integratie

Vooraleer een unieke en éénduidige geometrie kan aangeboden worden, dient een grafische integratie uitgevoerd te worden. Hiertoe worden een aantal principes en richtlijnen gehanteerd zodat de kwaliteit van de oplossing niet wordt aangetast.

5.3.5. integratie van gegevens in GRB-beheersdatabank

De goedgekeurde leveringen in het kader van de bijhouding worden ingelezen in de databank. Hierbij vindt de objectvorming plaats waarbij het historiekmodel van de databank de wijziging van de objectidentificatoren regelt en de verdwenen of gewijzigde exemplaren opslaat.

De anomaliemelding wordt eveneens als historisch gegeven opgeslagen.

5.3.6. productverspreiding

De nieuwe, geactualiseerde data komen terug ter beschikking onder vorm van de hierboven beschreven productspecificaties.

5.4. Uitwisseling met andere databronnen

De uitwisseling en terugkoppeling met andere databronnen levert extra controles en mogelijkheden om afwijkingen te detecteren en mogelijk te corrigeren.

Zo kan de koppeling via de perceelsinformatie met de kadastrale legger aanduiding geven waar zich wijzigingen op het private domein hebben voorgedaan of kan de koppelingen met het plannen- en vergunningenregister indicaties geven waar in de toekomst mutaties zullen gebeuren.

6. LEXICON

2-D : twee dimensioneel

3-D : drie dimensioneel

A.A.P.D. : FOD Financiën, Algemene Administratie van de Patrimoniumdocumentatie

AM/FM : Automated mapping/Facility Management

AQL : Acceptable Quality level

BD72/50 : Belgian Datum 72/50

CAD-systemen : Computer Aided Drafting systemen

CRAB : Centraal Referentie Adressen Bestand

DXF : Drawing eXchange format

GIS : Geografisch Informatie Systeem

GPS : Global Positioning System

GRB : Grootschalig Referentie Bestand

ID : identifier

FLEPOS : Flemish Positioning Service

KADSCAN : gescande, gegeorefereerde kopie van de kadastrale perceelsplans met perceelsindentificatie

KADVEC : plangetrouwe vectorisering van de KADSCAN-bestaan

RGB : Red-Green-Blue

RUP : Ruimtelijk Uitvoeringsplan

TAW : Tweede Algemen Waterpassing

VHA : Vlaams Hydrografische Atlas
