# Besluit van de Vlaamse Regering van 7 juli 1998 tot regeling van de toezending van besluiten van de gemeenteraad betreffende de begrotingen en rekeningen naar de Vlaamse regering

### Artikel 1.

De besluiten van de gemeenteraad betreffende de begrotingen en de rekeningen, alsmede de daarin aangebrachte wijzigingen, worden binnen de termijn die is vastgesteld bij artikel 7 en artikel 15 van het decreet van 28 april 1993 houdende regeling, voor het Vlaamse Gewest, van het administratief toezicht op de gemeenten, naar de Vlaamse regering gestuurd in ingebonden vorm op papierdrager en in digitale vorm via een magnetische diskette, via het Internet, via het intranet Publilink of via elk ander netwerk dat verbonden is met het Internet of het intranet Publilink.

### Artikel 2.

De gegevens die in digitale vorm verstuurd worden, moeten voldoen aan de bestandsarchitectuur zoals die in dit besluit staat beschreven.

### Artikel 3.

De gemeente verstuurt twee bestanden in ASCII-code. Het eerste bestand bevat de gegevens uit de begrotingsboekhouding; het tweede bestand bevat de gegevens uit de proef- en saldibalans.

### Artikel 4.

Elk cijfergegeven met de daaraan gekoppelde identificatiegegevens vormt een lijn. De lijnen in elk bestand bestaan uit velden die gescheiden worden door een puntkomma. Lege velden kenmerken zich door twee puntkomma's na elkaar.

### Artikel 5.

De naam van het bestand met de gegevens uit de begrotingsboekhouding is BEG####.TXT, waarin #### staat voor het jaartal. Het bestand heeft de volgende architectuur:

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

|

|

|

00-48: begroting

|

00: oorspronkelijke begroting

|

01: eerste begrotingswijziging

|

02: tweede begrotingswijziging

|

… 15

|

16-48: andere begrotingsdocumenten

|

50-98: rekening

|

50: kredieten van het eigen jaar

|

51: overgedragen kredieten vorige dienstjaren

|

52: nieuwe kredieten vorige dienstjaren

|

70-98: andere documenten uit de rekening

|

4

|

1

|

Statuut

|

v: vastgesteld door de gemeenteraad

|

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

|

Gewone dienst:

|

00060: ontvangsten prestaties

|

00061: ontvangsten overdrachten

|

00062: ontvangsten schuld

|

00068: ontvangsten overboekingen

|

00070: uitgaven personeel

|

00071: uitgaven werking

|

00072: uitgaven overdrachten

|

0007x: uitgaven schuld

|

00078: uitgaven overboekingen

|

9990g: algemeen resultaat vorige dienstjaren

|

Buitengewone dienst:

|

00080: ontvangsten overdrachten

|

00081: ontvangsten investeringen

|

00082: ontvangsten schuld

|

00088: ontvangsten overboekingen

|

00090: uitgaven overdrachten

|

00091: uitgaven investeringen

|

00092: uitgaven schuld

|

00098: uitgaven overboekingen

|

9990b: algemeen resultaat vorige dienstjaren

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

### Artikel 6.

De naam van het bestand met de gegevens uit de proef- en saldibalans is BAL####.TXT, waarin #### staat voor het jaartal. Het bestand heeft de volgende architectuur:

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

|

60: balans en resultatenrekening

|

70-98: andere documenten uit de rekening

|

4

|

1

|

Statuut

|

|

|

v: vastgesteld door de gemeenteraad

|

|

|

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

Max. 17

|

Debetbedrag, waarvan de 2 laatste karakters decimalen (euro)

|

7

|

Max. 17

|

Creditbedrag, waarvan de 2 laatste karakters decimalen (euro)

|

### Artikel 7.

Dit besluit treedt in werking op 1 oktober 1998.

### Artikel 8.

De Vlaamse minister, bevoegd voor de binnenlandse aangelegenheden, is belast met de uitvoering van dit besluit.
