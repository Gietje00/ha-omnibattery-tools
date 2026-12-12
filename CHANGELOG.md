# 1.1.0 – eerste HACS-kandidaat

- Bestaand domein en unieke sensor-ID's behouden.
- Archief: batch-inserts, aparte tariefblokken en geldige vermogensobservaties, een reset per meetgat, incrementele Recorder-import, dagelijkse rapportages, kosten- en zonneproductiediagnostiek.
- Eerste migratie: centrale map, optionele verplaatsing van archief bij start, hersteljournal en compatibiliteitsverwijzing, veilige allowlist voor oude bestanden.
- Beheerde YAML-packages kunnen via HACS mee-updaten; lokale wijzigingen worden niet overschreven.
- Dashboardvoorstel vanuit bestaande lokale dashboardconfiguratie, zonder wijziging van .storage; verouderde entiteiten, terugknoppen, uurcurve en voorlopige plangrafieken.
- Reguliere HACS-releases via GitHub-tag na geslaagde tests.

## Beperkingen

De adapter is niet live getest op HA OS. De oorspronkelijke volledige dashboard-YAML en live extensieschema ontbreken in de ontvangen bestanden; grafieken worden alleen gevuld bij herkenbare veldnamen. Historische ontbrekende tarieven en geldigheid van oude vermogensmetingen zijn niet onafhankelijk geverifieerd. Geen automatische herstelboeking, geen wijziging van upstream OmniBattery, geen automatische Recorder-aanpassing, geen nieuwe zonneprognosefallback of nieuwe config-flow. Initiële YAML-activatie en goedkeuring van dashboardwijzigingen blijven nodig.
