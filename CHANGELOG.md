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
