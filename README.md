# OmniBattery Tools 1.1.7 (releasekandidaat)

## Actueel accuvermogen en zonne-energie

De live weergave onderscheidt de accucellen van de uitgang van de omvormer. Bij 97% lading, 525 W zon, 525 W AC-uitgang, 0 W AC-ingang en 0 W celvermogen zie je **☀️ Accu omzeild · 525 W zon**. Beide accutegels tonen dan 0 W. Leveren de cellen 150 W extra, dan verschijnt **Ontladen · 150 W**.

1. Werk **OmniBattery Tools** bij en herstart Home Assistant. Controleer of de integratie onder **Apparaten & diensten** actief is. De beheersintegratie registreert de drie nieuwe sensoren automatisch. Je hoeft geen packages opnieuw te installeren.
2. Bij een nieuwe installatie maakt Tools een standaarddashboard met ingebouwde kaarten zodra de integratie start en er nog geen dashboard op dit pad bestaat. Bij een bestaand dashboard kies je **Beheer → Dashboard bijwerken**. De optie **Dashboard automatisch bijwerken per versie** doet dit automatisch bij de periodieke controle. Tools bewaart eerst een herstelkopie.
3. De update herkent het oorspronkelijke statusblok onder Zendure Energiecentrum en de tegels **Accu laden** en **Accu ontladen** onder **Live energiestromen**. Zelfgeschreven statuslogica blijft staan. **Dashboardvoorstel** geeft de mogelijkheid om de wijziging vooraf te bekijken.
4. De [losse Home-tegel](examples/OmniBattery-tegel.yaml) gebruikt dezelfde status via `custom:button-card`. Vervang desgewenst alleen de YAML van de bestaande tegel. Het lichtstreepje beweegt naar rechts bij laden en naar links bij ontladen. Bij rust, doorvoer, vasthouden of onbekende waarden staat de balk stil. Het telefoondashboard valt buiten het automatische beheer.

| Sensor | Weergave |
| --- | --- |
| `sensor.omni_tools_accustatus` | Laden, Ontladen, Accu omzeild, Vasthouden of In rust. Het attribuut `vermogen_w` toont bij doorvoer de zonopbrengst en bij laden of ontladen het accuvermogen. |
| `sensor.omni_tools_accu_laden` | Vermogen naar de cellen in W |
| `sensor.omni_tools_accu_ontladen` | Vermogen uit de cellen in W |

De weergave is afgestemd op één Zendure met direct aangesloten panelen. Tools gebruikt eerst `sensor.zendure_4000_battery_power` en anders `sensor.omnibattery_system_battery_cell_power`. Positief betekent laden. Tot en met 10 W in beide richtingen geldt als rust. Zonder geldige celmeting zijn de vermogens niet beschikbaar. De afzonderlijke Home-tegel en het dashboard leiden de omzeiling af uit dezelfde metingen. Er is geen vaste SOC-grens of direct uitgelezen bypass-vlag.

Bij een geldige SOC en een stilstaande accu telt een zonneproductie boven 10 W in combinatie met een AC-uitgang boven 10 W en 0–10 W AC-ingang als doorvoer. Tools gebruikt de ingestelde PV-bron en kan bij een ontbrekende meting terugvallen op de zonneproductie van Zendure. W en kW worden ondersteund. Als alle panelen via de PV-ingangen van de Zendure lopen, laat je in **OmniBattery** de optionele externe zonneproductiesensor leeg. In **Tools** kan de PV-bron voor dezelfde panelen ingevuld blijven. Het huisverbruik blijft afkomstig van OmniBattery. De regeling, noodacties, kosten en bestaande meetgeschiedenis blijven ongewijzigd.

De grafiek voor cumulatieve kosten behoudt een bestaande eigen berekening in ApexCharts. Alleen een dynamische kaart met `custom:config-template-card` vereist de hieronder genoemde extra frontendkaart.

## Update voor OmniBattery 2.0.2

De vier nieuwe cumulatieve grafieksensoren lezen de volledige bestaande database. Oudere dagen worden per dag opgeteld, vandaag per vijf minuten. De dynamische grafiek op een bestaand ApexCharts-dashboard vereist daarnaast [Config Template Card](https://github.com/iantrich/config-template-card) (HACS → Dashboard). Installeer deze kaart vóór **Dashboard bijwerken**; herlaad de frontend. De native standaarddashboardinstallatie blijft zonder deze afhankelijkheid. Als automatisch dashboardbeheer aanstaat kan de grafiek al na een herstart verschijnen; installeer de kaart en herlaad de frontend als de custom card ontbreekt. De oude dag-, week- en maandgrafieken en historische gegevens blijven behouden. De diagnose controleert het gepubliceerde tijdlijncontract van OmniBattery 2.0.2, zonder de originele integratie te wijzigen.

Aanvulling op OmniBattery. Domein `omni_energy_archive` blijft behouden. Originele integratie en historische rekenregels blijven ongemoeid.

## Nieuwe installatie
1. Installeer en configureer de originele OmniBattery.
2. Voeg deze repository toe aan HACS → Custom repositories → Integration. Installeer de release en herstart HA.
3. Voeg **OmniBattery Tools** éénmalig toe via Instellingen → Apparaten & diensten → Integratie toevoegen.
4. De integratie maakt bij een eenvoudige standaardconfiguratie de vier actieve packages aan en registreert het eigen beheerde dashboard in de zijbalk. Bij bestaande of complexe YAML stopt de pakketinstaller zonder overschrijven; zie knopstatus. Controleer de HA-configuratie en herstart indien nieuwe packages zijn aangemaakt. Geen automatische Core-herstart.
5. Ga naar **OmniBattery Tools → Beheer**. Kies bronentiteiten (via Configureren → Bronentiteiten of op dashboard), controleer eigen contracttarieven, bevestig en start de installatieassistent. Bestaande tariefhelpers worden niet gereset. Koppel zo nodig zelf de afgeleide inkoop- en terugleverprijssensoren aan OmniBattery.
6. Volg echte afgeronde stappen en laatste resultaat. Een herstart onderbreekt openstaande acties; voer opnieuw uit na controle.

## Bestaande installatie
Maak een volledige HA-back-up, update via HACS, controleer de configuratie en herstart. Laat bestaande YAML-includes en database staan. Klik **Dashboard bijwerken** (of start de assistent nadat alle vereiste controles slagen). Er wordt geen tweede database aangemaakt. Een bestaand storage-dashboard wordt gepatcht met back-up; een nieuw beheerd dashboard gebruikt native kaarten en een eigen JSON/YAML-bestand onder `/config/omnibattery/dashboards/`. Handmatig geconfigureerde andere YAML-dashboards worden geweigerd. Geavanceerde bestaande ApexCharts-grafieken blijven behouden; voor een nieuw native dashboard is ApexCharts niet vereist.

## Stroomstoring (opt-in)
Maak in HA scripts met de gewenste acties (bijvoorbeeld airco uit, geselecteerde lampen uit, melding versturen). Kies in OmniBattery Tools → Configureren → Stroomstoring een **lokale, betrouwbare binary_sensor** die werkelijk netstroom detecteert, de polariteit, bevestigingstijden, drie SOC-niveaus en de gewenste scripts bij begin, SOC-niveau en herstel. Geen bron gekozen of uitgeschakeld = geen noodacties. 0 W, unknown of unavailable worden nooit als bevestigde netstoring behandeld. Bij verlies van de bron tijdens een actieve storing worden geen nieuwe noodacties gestart en is herstel niet bevestigd. Simulatie is droog. Bij iedere bevestigde gebeurtenis wordt het lokale event `omni_tools_outage` met `phase` (start, level1, level2, level3, recovery) gepubliceerd; de binaire sensor is ook als automatiseringstrigger bruikbaar. Historie en afgeronde niveaus blijven behouden in HA Store, maximaal 100 gebeurtenissen. Scripts zijn expliciet door de gebruiker gekozen. Geen automatische snapshots of impliciete herinschakeling. Gebruik alleen veilige scripts; vermijd lange waits, bescherm essentiële apparaten en test met echte stroomvoorziening onder gecontroleerde omstandigheden. De geschatte noodduur is indicatief, niet gegarandeerd. Hardware, beveiliging en netomschakeling worden niet aangestuurd. HA, netwerk en detectiesensor moeten noodstroom hebben.

## Kosten, historie en beperkingen
De historische rekenregels zijn ongewijzigd. Meetgaten blijven zichtbaar; kosten/PV-verschillen worden gerapporteerd, niet automatisch gecorrigeerd. Virtueel PV-overschot vandaag is diagnostiek. Morgen nog niet gepubliceerd is anders dan een onvolledige prijslijst. Open-Meteo is indicatief en opt-in. Geen automatische Recorder-configuratie of verwijdering van historie. Native HA-runtime en echte noodstroomsituatie moeten nog in een installatie worden getest. Geen persoonlijke databases in GitHub.

<details><summary>Oude installatie- en migratiehandleiding (1.1.0–1.1.3)</summary>

# OmniBattery Tools

Onafhankelijke aanvullende integratie voor Home Assistant met bestaand domein `omni_energy_archive`. Geen wijziging aan accusturing, originele OmniBattery HACS-integratie, .storage, P1- of Zendure-instellingen. Deze 1.1.0 is een releasekandidaat; eerst testen op de eigen installatie. Installatie blijft via bestaande YAML-sensorplatform (geen dubbele config-entry).

## 1. Voor publicatie

Plaats de **inhoud** van deze repository (README, `hacs.json`, `custom_components`, `tests`, `.github`) in de hoofdmap van `Gietje00/ha-omnibattery-tools`. Maak een commit op `main`, laat Tests and release slagen en maak daarna tag `v1.1.0`. De workflow maakt na de tests een GitHub-release. Alleen broncode uploaden; nooit de persoonlijke database, diagnostiek of secrets. De meegeleverde packages bevatten de bestaande installatie-specifieke entity-ID's en standaardtariefparameters: controleer deze vóór publicatie. Voor een openbare repository is dit zichtbaar. Gebruik een door HACS ondersteunde repositoryconfiguratie.

## 2. Eenmalige installatie op bestaande HA

Maak eerst een volledige Home Assistant-back-up. Maak daarnaast een lokale codeback-up vóór HACS het bestaande domein vervangt (geen databasebestanden live kopiëren):

```sh
mkdir -p /config/omnibattery/migration_backups
cd /config && tar -czf omnibattery/migration_backups/legacy-code-1.0.0.tar.gz custom_components/omni_energy_archive
```

Voeg de repository toe aan HACS → Custom repositories → Integration. Installeer `1.1.0` en herstart nog niet. Laat de huidige YAML-packages actief. De codeback-up is voor een eventuele rollback naar de oude, handmatig geïnstalleerde versie. Als HACS de repository of versie nog niet toont, stop hier en controleer publicatie.

In Terminal (add-on), maak een overzicht zonder wijzigingen:

```sh
python3 /config/custom_components/omni_energy_archive/maintenance.py plan > /config/omnibattery/migration-plan.txt
```

Controleer `migration-plan.txt`. Na goedkeuring, éénmalig:

```sh
python3 /config/custom_components/omni_energy_archive/maintenance.py migrate > /config/omnibattery/migration-result.txt
ha core check
```

Controleer beide uitkomsten. Alleen bij succes Home Assistant handmatig herstarten via Instellingen. Geen stop van Core vanuit een remote sessie nodig. De database wordt pas tijdens de volgende start verplaatst, vóór het archief wordt geopend. De migratie maakt een consistente SQLite-back-up en verplaatst de volledige bestaande map. Het oude pad is daarna een symlink naar de centrale gegevensmap, zodat ook oude code dezelfde actuele database gebruikt. Als twee afzonderlijke datamappen bestaan, stopt de migratie met een fout; nooit automatisch overschrijven of samenvoegen. Indien een nieuwe start faalt, controleer de log en herstel de code/ YAML zoals hieronder.

Het bestaande `homeassistant: packages: !include_dir_named packages` blijft ongemoeid. Elk package krijgt een kleine include-verwijzing. Exact herkenbare ongewijzigde bestanden verwijzen vervolgens naar de door HACS beheerde versie; lokaal aangepaste bestanden blijven inhoudelijk identiek in de centrale map. HACS kan dus alleen beheerde packages automatisch vervangen. Laat de YAML includes staan. Behoud de reservehelpers totdat de dashboardverwijzingen zijn verwijderd.

## 3. Dashboard

Voer actie `omni_energy_archive.prepare_dashboard` uit in Ontwikkelaarstools → Acties. Als alternatief: `python3 /config/custom_components/omni_energy_archive/maintenance.py dashboard`.

In `/config/omnibattery/dashboards/` komen origineel, voorstel (JSON, tevens geldig YAML) en controleverslag. Open het **voorstel**, kopieer de volledige inhoud naar het raw-configuratiescherm van het bestaande OmniBattery-dashboard en controleer vóór opslaan. Als de grafieken leeg zijn, lees `projection_fields` van `sensor.omni_archief_compatibiliteit`; OmniBattery kan zijn uitgebreide tijdlijn beperken tot de volgende 12 uur. Onbekende waarden worden niet verzonnen. Het voorstel bewaart persoonlijke kaarten en views, maar markeert complexe verouderde verwijzingen voor handmatige controle. De terugknop wordt als eerste kaart toegevoegd, niet in de markdown-kop. Controleer het daadwerkelijke Telefoon-pad. Voor de telefoonkaart zelf kan de navigatie naar `/dashboard-omnibattery/vandaag` worden ingesteld (controleer het werkelijke dashboardpad).

Bij updates maak je alleen opnieuw een dashboardvoorstel als je nieuwe grafieken wilt overnemen; HACS overschrijft nooit automatisch je dashboard in storage mode. ApexCharts Card blijft vereist voor de toegevoegde grafieken.

Na toepassing van de dashboardwijzigingen kan het verouderde reservepackage gecontroleerd worden:

```sh
python3 /config/custom_components/omni_energy_archive/maintenance.py retire-reserve
```

Alleen indien geen verwijzingen gevonden zijn en de helpers niet meer nodig zijn, voer dezelfde opdracht uit met `--apply`, controleer `ha core check` en herstart. Er wordt uitsluitend het package gearchiveerd, geen entiteitenregister of geschiedenis gewist. De originele Python-integratie blijft ongemoeid.

## 4. Data, kosten en acties

- `sensor.omni_archief_status`: meetdekking, resets, back-up, tariefblokken en onafhankelijke vermogensobservaties.
- `sensor.omni_archief_compatibiliteit`: beschikbaarheid vereiste sensoren, evaluatietijd, schema en veldnamen projectie, verschillen in kosten en zonneproductie, dekking.
- `omni_energy_archive.backup`, `import_history`, `recalculate`, `export_csv`, `prepare_dashboard`: admin-acties. Bestaande entiteits-ID's en helper-ID's blijven behouden (behalve bewust uitgefaseerde reservehelpers).
- De vier kostenvarianten blijven ongewijzigd gedefinieerd. Bij een meetgat wordt een conservatieve virtuele SOC-ondergrens gebruikt; een gecorrigeerde virtuele uitkomst wordt niet als zeker gerapporteerd als gaten aanwezig zijn.
- Onafhankelijk archief van prijsblokken en valide vermogensobservaties; geen automatische retroactieve correctie van oude, onvoldoende geverifieerde metingen. Historische tarieven van 10–11 december zijn niet meegeleverd. Geen prijs- of meetgegevens verzinnen. Standaard OmniBattery-kosten en zonneproductie worden vergeleken, niet gewijzigd.
- Oude kostenlogboek blijft de databron en dient tevens als compatibiliteitslaag voor bestaande dashboards. Niet uitsluiten uit Recorder voordat migratie en herstelstrategie getest zijn. Geen aanpassing aan `configuration.yaml`/Recorder automatisch.

## 5. Rollback

Gebruik het exacte journalpad uit `migration-result.txt` (of de uitvoer van reserve-uitfasering):

```sh
python3 /config/custom_components/omni_energy_archive/maintenance.py rollback --journal /config/omnibattery/migration_backups/<map>/journal.json
ha core check
```

Dit herstelt oude packagebestanden en gearchiveerde mappen; bij gewijzigde bestanden wordt geweigerd die blind te overschrijven. De actuele database blijft behouden (oude padverwijzing blijft bruikbaar). Wil je ook terug naar de oude code, herstel de vóór HACS gemaakte `legacy-code-1.0.0.tar.gz` na een volledige HA-back-up; de oude integratie leest dezelfde database via de symlink. Verwijder geen centrale database of SQLite WAL/SHM-bestanden. Herstel een oude databaseback-up alleen bewust, offline, aangezien latere metingen anders verloren kunnen gaan. Gebruik bij dashboardrollback het geëxporteerde originele dashboard. Geen automatische restart.

## 6. Vervolgupdates

HACS vervangt alleen `custom_components/omni_energy_archive`; database, exports, back-ups, lokale YAML en dashboards blijven buiten de codefolder. De beheerde YAML includes gebruiken de nieuwe meegeleverde bestanden na herstart. Voor nieuwe release: tests draaien, manifestversie verhogen, commit, tag. Geen losse patchmappen meer.

## 7. Tests

`python -m pip install PyYAML Jinja2` en `python -m unittest discover -s tests -v`. Node 22 controleert grafiek-JavaScript. De lokale echte-database-regressie is optioneel via `OMNI_TEST_DB=/absoluut/pad/energy.sqlite3`; de database hoort niet in Git. HA Core-configuratiecheck en praktijktest zijn nog vereist. Zie CHANGELOG voor resterende grenzen.

## 1.1.1
Na HACS-update en herstart: maak eerst een dashboardvoorstel via de bestaande actie. Na controle kan een beheerder `omni_energy_archive.apply_dashboard` uitvoeren; `restore_dashboard` herstelt alleen als de huidige configuratie overeenkomt met de laatst toegepaste versie. Bij incompatibele HA-versies: gebruik de handmatige voorstelroute. Geen rechtstreekse .storage-wijziging. Open-Meteo is opt-in en gebruikt HA-locatie; stel PV-capaciteit en modelrendement in. De fallback is indicatief en wordt niet automatisch aan upstream accusturing gekoppeld. De bestaande instellingen blijven via het dashboard beheersbaar. Meetcontrole toont onafhankelijke meetdekking en de timeline-waarden, niet een automatisch gerepareerde factuur. Recorder-configuratie wordt niet automatisch aangepast.

## 1.1.2 – Beheer via Apparaten & diensten

Werk bij via HACS, controleer de configuratie en herstart. Voeg vervolgens via Instellingen → Apparaten & diensten → Integratie toevoegen → OmniBattery Tools eenmalig de beheer-entry toe. Open het apparaat OmniBattery Tools voor 11 knoppen. Laat de bestaande YAML-packages staan: deze entry start geen tweede archief. Verwijderen van de beheer-entry verwijdert alleen de beheerknoppen. De bestaande acties blijven beschikbaar. Beheeracties via gebruikers vereisen administratorrechten. De knopstatus toont de afhandeling; controleer voor dashboard, laadplanning en prognose de betreffende statussensor. Oude bestanden archiveren verplaatst uitsluitend bekende bestanden met hersteljournal, niet de actieve configuratie.

## 1.1.3 – Installatie en onderhoud

Update via HACS, controleer configuratie en herstart. De bestaande beheer-entry blijft behouden. Open Apparaten & diensten → OmniBattery Tools → Configureren. Start het installatieplan alleen wanneer je de dashboardupdate wilt toepassen; onderhoud verandert het dashboard niet. De apparaatpagina toont live actiestatus en de laatste resultaten, en het optiesmenu heeft een statusverversing. Dubbele verzoeken worden samengevoegd en andere acties wachten op elkaar. Dashboard herstellen en oude bestanden archiveren via de fysieke knop vereisen tweemaal drukken binnen 30 seconden. In het optiesmenu bevestig je de actie via het formulier. Bestaande YAML-packages niet verwijderen. Centrale instellingen schrijven uitsluitend bestaande helpers; geen tweede bron van tarieven. Automatische import en dashboardupdate zijn opt-in. Na een onderbreking worden acties niet automatisch opnieuw gestart. Gebruik de compacte Telefoon-badge na Dashboard bijwerken. De persoonlijke HA-weergave en live apparaatcontrole blijven nodig.

</details>
