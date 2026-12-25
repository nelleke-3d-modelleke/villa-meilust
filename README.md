# Villa Meilust, Bergen op Zoom – FreeCAD-model (staat ca. 1910)

<a href="https://nelleke-3d-modelleke.github.io/villa-meilust/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/villa-meilust/)**

![villa-meilust](renders/geheel.png)

Landhuis met jugendstilmotieven uit 1905 aan de Meilustweg 1, ontworpen door de architecten D. de Mol en Key. Later brigadegebouw van de Koninklijke Marechaussee, gesloopt rond 1992. Alleen het tegeltableau "MEILUST" is bewaard: het staat bij ontmoetingscentrum Lambertijnenhof. Het model toont de buitenkant rond 1910, met de open veranda en de houten erker.

![tegeltableau](renders/tableau.png)

- `model/Villa_Meilust.FCStd` – mm; x = langs de voorgevel naar rechts, y = het huis in, z = 0 = maaiveld voor de veranda, oorsprong = linkerhoek van de topgevel. De voorgevel kijkt naar het zuidoosten.
- `scripts/`: `bouw.sh` (ca. 20 s, FreeCAD moet draaien), `inkleuren.py`, `renders.sh`; `tableau.py` = het tegeltableau; `lokaal/teruggerekend.py` = het terugrekenen van de maten uit foto's.

## Bronnen
- [Beeldbank West-Brabants Archief](https://westbrabantsarchief.nl/collectie/beeldbank?q=villa%20meilust): ansichtkaarten van rond 1906 en 1910, kleurenfoto's van rond 1990 en van de sloop
- [S&L Zorg over het tegeltableau en de opdrachtgeefster](https://slzorg.nl/maylust-restauratie-originele-gevelsteen-meilust/)
- [Monumenten in Nederland, DBNL](https://www.dbnl.org/tekst/sten009monu02_01/sten009monu02_01_0019.php) en [M.I.P. Bergen op Zoom](https://020apps.nl/mip/beschrijvingen/Bergen%20op%20Zoom.pdf) (architecten, stijl)
- [Marechausseesporen](https://www.marechausseesporen.nl/pagina_brig_bergenopzoom.htm) en [NIMH-foto uit 1963](https://nimh-beeldbank.defensie.nl/memorix/3d35cb96-eb18-11df-a391-13966e870614)
- Topografische kaarten 1912-1995 (Topotijdreis)

## Maten
- Er zijn geen bouwtekeningen gevonden. Een ansichtkaart van rond 1910 en een kleurenfoto van rond 1990 zijn samen teruggerekend: ruim 100 punten, gemiddeld 2 beeldpunten afwijking. Onderling kloppen de maten van de voorgevel op ongeveer 5 cm.
- De schaal komt van de baksteenlagen (aangenomen 62 mm per laag) en is ongeveer 4% onzeker. Voorgevel ca. 16,5 m breed, hoogste nok ca. 15,1 m.
- Kleuren van de foto's van rond 1990.

## Aangenomen
- De achtergevel en de meeste vensters aan de rechterkant: daar zijn geen foto's van gevonden. Het trappenhuis en de zij-ingang met luifel staan wel op een sloopfoto; hun maten zijn geschat.
- De kleur van het houtwerk rond 1910: de foto's uit die tijd zijn zwart-wit. Bruin schilderwerk van deuren en ramen is gegist.
- De achterwand van de veranda: vensters en deur van een sloopfoto, de rest is op de ansichtkaart te donker.
- Dakpannen op de nokken, het platte dak in het midden en de hoogte van de schoorstenen.
- Tuin en grindpad: vrij getekend naar de ansichtkaarten. Bomen, struiken en grassprieten zitten alleen in de renders.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers of het archief liggen.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/villa-meilust/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
