# Omzendbrief van 15 oktober 1998 RO/98/01 betreffende toezending van besluiten van de gemeenteraad betreffende de begrotingen en rekeningen naar de Vlaamse regering

Het besluit van de Vlaamse regering van 7 juli 1998 tot regeling van de toezending van besluiten van de gemeenteraad betreffende de begrotingen en rekeningen naar de Vlaamse regering bepaalt dat de besluiten van de gemeenteraad betreffende de begrotingen en de rekeningen, alsmede de daarin aangebrachte wijzigingen, binnen de termijn die is vastgesteld bij artikel 7 en artikel 15 van het decreet van 28 april 1993 houdende regeling, voor het Vlaamse Gewest, van het administratief toezicht op de gemeenten, naar de Vlaamse regering worden gestuurd in ingebonden vorm op papierdrager EN in digitale vorm via een magnetische diskette, via het Internet, via het intranet Publilink of via elk ander netwerk dat verbonden is met het Internet of het intranet Publilink.

Om welke gegevens gaat het?

De gemeentebesturen worden dus verplicht bepaalde gegevens uit de budgettaire en algemene boekhouding in de vorm van computerbestanden naar de Vlaamse regering te sturen.

Het betreft meer bepaald de integrale begroting en begrotingsrekening (netto vastgestelde rechten en vastgelegde uitgaven) en de proef- en saldibalans. Ook elke begrotingswijziging moet doorgestuurd worden. Samenvattingstabellen en verplichte bijlagen worden niet meegestuurd.

Bestandsarchitectuur

De bestanden moeten opgemaakt worden in ASCII-code conform onderstaande tabel.

Begroting en begrotingsrekening

Benaming: BEG####.TXT (#### = jaartal)

Veld

|

Lengte

|

Omschrijving

|

1

|

4

|

Jaartal

|

2

|

5

|

NIS-code van de gemeente

|

3

|

2

|

Aard van de gegevens

00-48: begroting

00: oorspronkelijke begroting

01: eerste begrotingswijziging

02: tweede begrotingswijziging

… 15

16-48: andere begrotingsdocumenten

50-98: rekening

50: kredieten van het eigen jaar

51: overgedragen kredieten vorige dienstjaren

52: nieuwe kredieten vorige dienstjaren

70-98: andere documenten uit de rekening

|

4

|

1

|

Statuut

v: vastgesteld door de gemeenteraad

g: goedgekeurd door de bestendige deputatie of de gouverneur

|

5

|

4

|

Jaartal waarop de gegevens betrekking hebben (onderscheid tussen tabel vorige jaren en tabel eigen dienstjaar)

|

6

|

5

|

Economische groep

Gewone dienst:

00060: ontvangsten prestaties

00061: ontvangsten overdrachten

00062: ontvangsten schuld

00068: ontvangsten overboekingen

9990g: algemeen resultaat vorige dienstjaren

Buitengewone dienst:

00080: ontvangsten overdrachten

00081: ontvangsten investeringen

00082: ontvangsten schuld

00088: ontvangsten overboekingen

9990b: algemeen resultaat vorige dienstjaren

|

00070: uitgaven personeel

00071: uitgaven werking

00072: uitgaven overdrachten

0007x: uitgaven schuld

00078: uitgaven overboekingen

00090: uitgaven overdrachten

00091: uitgaven investeringen

00092: uitgaven schuld

00098: uitgaven overboekingen

|

7

|

5

|

Functionele code

|

8

|

5

|

Economische code

|

9

|

Max. 17

|

Bedrag, waarvan de 2 laatste karakters decimalen (euro)

|

10

|

Max. 17

|

Bedrag van de aanrekening (alleen voor uitgaven uit de rekening), waarvan de 2 laatste karakters decimalen (euro)

|

11

|

Max. 17

|

Over te dragen kredieten (alleen voor uitgaven uit de rekening), waarvan de 2 laatste karakters decimalen (euro)

|

Proef- en saldibalans

Benaming: BAL####, Txt (####= jaartal)

Veld

|

Lengte

|

Omschrijving

|

1

|

4

|

Jaartal

|

2

|

5

|

NIS-code van de gemeente

|

3

|

2

|

Aard van de gegevens

60: balans en resultatenrekening

70-98: andere documenten uit de rekening

|

4

|

1

|

Statuut

v: vastgesteld door de gemeenteraad

g: goedgekeurd door de gouverneur

|

5

|

5

|

Code algemene rekening

|

6

|

Max.17

|

Debetbedrag, waarvan de 2 laatste karakters decimalen (euro)

|

7

|

Max. 17

|

Creditbedrag, waarvan de 2 laatste karakters decimalen (euro)

|

Hoe worden de bestanden aangemaakt?

Het is de bedoeling dat het gemeentelijk computersysteem deze bestanden automatisch genereert op basis van de reeds bestaande databanken van het boekhoudsysteem. De softwarehuizen en subregionale informatiecentra werden van deze nieuwe evolutie op de hoogte gebracht en bekomen alle technische details om de nodige scripts en routines aan te maken.

Hoe kunnen deze bestanden doorgestuurd worden?

De gemeente is in principe vrij het medium te kiezen waarmee zij de bestanden doorstuurt naar de Vlaamse Gemeenschap.

De eenvoudigste, veiligste en betrouwbaarste methode is gebruik maken van het intranet Publilink. Via de homepage van dit intranet zal in de rubriek Software Upgrades de juiste applicatiesoftware kunnen gekozen en geïnstalleerd worden waarmee deze bestanden op een uiterst eenvoudige wijze naar de administratie Binnenlandse Aangelegenheden kunnen verstuurd worden. Het volstaat de door het gemeentelijk computersysteem aangemaakte bestanden samen te brengen in een bepaalde map (directory) op een pc met publilink e-mail aansluiting en een icoon aan te klikken. Uitgebreide instructies volgen in een later rondschrijven.

De gemeenten die geen gebruik kunnen maken van dit medium, kunnen de bestanden op een andere wijze naar de administratie sturen (diskette, e-mail internet, ...).

Ik verzoek de gemeenten de nodige voorbereidingen te treffen om met de nieuwe regeling van kracht te kunnen gaan in 1999 (begrotingsrekening van 1998). Met een aantal pilootgemeenten zal nog dit jaar met het nieuw systeem gewerkt worden ter gelegenheid van de gemeentebegroting voor 1999.

Mijn administratie voor Binnenlandse Aangelegenheden staat reeds ter beschikking voor verdere toelichting in verband met deze omzendbrief.

Voor vragen kan u terecht bij de heer Tom Doesselaere, tel. 02/553.39.84, e-mail: tom.doesselare@vlaanderen.be, fax: 02/553.39.52 of e-mail Publilink (rubriek "Vlaamse Gemeenschap" in de Publilink directory browser).
