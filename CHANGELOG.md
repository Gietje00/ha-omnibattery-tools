# 1.1.7 – Live accuvermogen en doorvoer van zonne-energie

- Het overzicht en de Home-tegel tonen **Accu omzeild** bij zonneproductie en AC-doorvoer met stilstaande cellen, ook bij 97% lading. Tijdens echt laden en ontladen zie je het vermogen van de cellen.
- Drie nieuwe, alleen-lezen sensoren voor accustatus, laden en ontladen. Ontbrekende metingen blijven herkenbaar. De sensoren volgen wijzigingen van de ingestelde PV-bron.
- Nieuwe en bestaande dashboards gebruiken dezelfde logica. Kies na de herstart **Beheer → Dashboard bijwerken** als automatisch bijwerken uitstaat. De statusregel, de twee live accutegels en de weergave onder Stroomstoring zijn bijgewerkt. Een bestaande eigen cumulatieve ApexCharts-berekening blijft behouden.
- De optionele [Home-tegel](https://github.com/Gietje00/ha-omnibattery-tools/blob/v1.1.7/examples/OmniBattery-tegel.yaml) toont een bewegende balk. Tools wijzigt je telefoondashboard niet.
- De accuregeling, P1-meting, tarieven, planning, noodacties en historische meetgegevens blijven gelijk.

# 1.1.6 – OmniBattery 2.0.2 en cumulatieve kostenhistorie

- Nieuwe grafieksensoren voor de vier scenario’s vanaf de eerste archiefmeting: geen limiet van 90 dagen; historische dagen op dagbasis en vandaag per vijf minuten. Meetgaten blijven zichtbaar; bestaande rekenregels, database, brongegevens en entity-ID's blijven behouden.
- Bestaande ApexCharts-dashboards: beide vier-scenariografieken onder Cumulatieve stroomkosten vandaag. De all-history grafiek gebruikt Config Template Card voor automatisch meegroeiend bereik; installeer deze frontendkaart via HACS indien nodig. Geen automatische installatie van frontendkaarten.
- Bescherm de vernieuwde Vandaag/Morgen-grafieken tegen oudere dashboardpatches. Native dashboards blijven zonder extra frontend-afhankelijkheden.
- Read-only compatibiliteitsdiagnose voor OmniBattery 2.0.2: versie, kwartierschema, gebruikte tijdlijnvelden, veroudering en optionele prognosevelden; geen verandering aan echte accuregeling.
- Regressietests voor meer dan 90 dagen, meetgaten, dubbele dagtelling, cumulatieve totalen, dashboardvolgorde/idempotentie en HA-entiteitsregistratie. Live installatie en gebruikersdatabase zijn niet onderdeel van CI.

# 1.1.5 – Opstartreparatie Home Assistant

- Herstel TypeError bij import van GridOutage: gedeelde DeviceInfo-factory in plaats van het overnemen van de door HA gewrapte _attr_device_info-property van ToolsButton.
- Herstel een tweede runtime-conflict: de interne noodbedrijfsvlag heet _outage_enabled en overschrijft niet de ingebouwde alleen-lezen Entity.enabled-property.
- Behoud dezelfde apparaatidentificatie, 16 beheerknoppen, vier YAML-beheersensoren en stroomstoringsentiteit. Alle bestaande archive-sensor-ID's en unique IDs blijven gelijk.
- Releasecontrole voert aanvullend runtime-import- en entiteitsregistratietests uit met echte Home Assistant Core 2026.11.3 en Python 3.14, naast de bestaande regressietests. Geen publicatie bij mislukte tests.
- Geen wijziging van database-indeling, historische rekenregels, tariefhelpers, opgeslagen opties, dashboard of noodacties.

# 1.1.4 – Visuele installatieassistent en noodbedrijf

- Live status via het bestaande YAML-sensorplatform, inclusief blijvende installatiestatus.
- Native onboarding, bronselectie en validatie, expliciete tariefbevestiging, onderhoud en compacte terugknoppen. Eerste installatie kan veilige standaardpackages en een beheerd dashboard aanmaken.
- Beheerwachtrij, dubbele planverzoeken dedupliceren, status en geschiedenis; bestaande archief-ID’s en rekenmodel behouden.
- Optionele stroomstoringsdetectie via expliciet gekozen netstatussensor en scripts, drie SOC-niveaus, vertraagd herstel, lokale events, droge simulatie en historie. Geen hardware- of netomschakelcommando’s.
- Tariefcontrole onderscheidt ontbrekende morgenpublicatie; extra kosten-, zon- en PV-overschotdiagnose. Geen verzonnen historie, geen automatische Recorder-wijziging.
- Prerelease: native Home Assistant-runtime, bestaande persoonlijke database en daadwerkelijke noodstroominstallatie moeten afzonderlijk worden gevalideerd.

# 1.1.3 – Installatie- en onderhoudsassistent

- Native configuratiemenu met installatie, onderhoud, status, geschiedenis, dashboard/databeheer en bestaande tarief-, virtuele-accu- en zonnehelpers.
- Eén wachtrij voor beheerknoppen en bestaande archiefservices; dubbele aanvragen delen het bestaande resultaat. Installatie stopt bij fouten; voltooide stappen en echte resultaten worden opgeslagen.
- Drie diagnostische sensoren en resultaatattributen per knop. Herstart markeert onafgeronde acties als onderbroken; geen automatische hervatting.
- Optionele wekelijkse import en dashboardupdate per versie. Dagelijkse back-up blijft standaard aan; upgradeback-up blijft verplicht.
- Compacte native heading-badge voor Telefoon op Vandaag en Morgen; bestaande grafieken en persoonlijke kaarten blijven behouden.
- Geen wijziging van archive-engine, historisch rekenmodel, Recorder-configuratie of originele OmniBattery. Zonnefallback blijft indicatief, zonder automatische hardwareaansturing.
- Stappenplan herhaalt veilige stappen bij expliciete nieuwe start; voortgang is aantal afgeronde stappen, geen verzonnen percentage van een databasebewerking. Native optiesstatus vernieuwt op aanvraag; apparaatstatus is live.

# 1.1.2 – Beheerknoppen en integratietegel

- Optionele eenmalige config-flow voor een eigen apparaat en integratietegel met 11 beheerknoppen.
- Alle bestaande archiefacties blijven behouden. De nieuwe config-entry start uitsluitend knoppen; de YAML-sensoren blijven de enige eigenaar van de database.
- Beheerknoppen gebruiken de bestaande admin-acties met behoud van aanroepcontext; dubbele gelijktijdige knopverzoeken worden geweigerd.
- Oude bestanden archiveren gebruikt een afzonderlijke allowlist en hersteljournal; actieve packages en databases worden niet verplaatst.
- Geen wijziging van historische berekeningen, bestaande entiteits-ID's of upstream OmniBattery. Instellingen blijven via bestaande helpers. De knopstatus bevestigt afhandeling, niet noodzakelijk het resultaat van een achtergrondtaak.
- Praktijktest van de integratietegel op Home Assistant blijft nodig.

# 1.1.1 – dashboard en meetkwaliteit (releasekandidaat)

- Correcte projectievelden, SOC op einde kwartier, acties met onbekende perioden, dubbele reservekaarten en oude patchinstructies verwijderd.
- Beheertabblad en expliciete admin-acties voor dashboardupdate, herstel en bestandscontrole. Back-up vóór opslaan; herstel weigert gewijzigde configuratie.
- Tariefvalidatie van volledige lokale dag, inclusief 23/25-uurs dagen; extra onafhankelijke meetcontrole en meetgatenoverzicht.
- Optionele Open-Meteo GHI-schatting bij ontbrekende primaire prognose, alleen na inschakelen en PV-configuratie; geen wijziging van accusturing.
- Geen wijziging van historische berekeningsformules of ruwe records. Recorder-advies en minder grote diagnostische attributen; geen automatische Recorder-configuratie.
- Instellingen blijven bestaande YAML-helpers (geen config-flow). Kosten-/PV-verschillen worden gekwantificeerd maar niet automatisch gecorrigeerd. Historische meetgaten worden niet verzonnen of opgevuld. Praktijktest van nieuwe Lovelace-acties nodig.

# 1.1.0 – eerste HACS-kandidaat

- Bestaand domein en unieke sensor-ID's behouden.
- Archief: batch-inserts, aparte tariefblokken en geldige vermogensobservaties, een reset per meetgat, incrementele Recorder-import, dagelijkse rapportages, kosten- en zonneproductiediagnostiek.
- Eerste migratie: centrale map, optionele verplaatsing van archief bij start, hersteljournal en compatibiliteitsverwijzing, veilige allowlist voor oude bestanden.
- Beheerde YAML-packages kunnen via HACS mee-updaten; lokale wijzigingen worden niet overschreven.
- Dashboardvoorstel vanuit bestaande lokale dashboardconfiguratie, zonder wijziging van .storage; verouderde entiteiten, terugknoppen, uurcurve en voorlopige plangrafieken.
- Reguliere HACS-releases via GitHub-tag na geslaagde tests.

## Beperkingen

De adapter is niet live getest op HA OS. De oorspronkelijke volledige dashboard-YAML en live extensieschema ontbreken in de ontvangen bestanden; grafieken worden alleen gevuld bij herkenbare veldnamen. Historische ontbrekende tarieven en geldigheid van oude vermogensmetingen zijn niet onafhankelijk geverifieerd. Geen automatische herstelboeking, geen wijziging van upstream OmniBattery, geen automatische Recorder-aanpassing, geen nieuwe zonneprognosefallback of nieuwe config-flow. Initiële YAML-activatie en goedkeuring van dashboardwijzigingen blijven nodig.
