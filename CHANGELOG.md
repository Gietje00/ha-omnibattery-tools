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
