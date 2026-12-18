# Archief

Deze map bevat oude hulpmiddelen die niet door de huidige FastAPI-app worden gebruikt. Ze zijn verplaatst om de werkende code overzichtelijk te houden. De app importeert niets uit deze map.

- pdf_lezer/: oude losse terminalversie van de PDF-lezer.
- database/rapport.py: oude rapportfuncties zonder verwijzingen in de actieve code.
- database/pdf_upload.py: oude losse upload-opslagfunctie; rapport en extracties worden nu samen opgeslagen door Backend/database/rapportdata.py.
- database/extractie_pdf_schrijven.py: oude losse extractie-insertfunctie; de actieve opslag gebeurt binnen sla_rapport_op.
- database/dummy.sql: voorbeeldgegevens voor een ontwikkelomgeving.
- database/migratie_gebruikers_naam.sql en database/migratie_tma_normalisatie.sql: eenmalige migraties voor oudere databases. De huidige FastAPI-app voert ze niet uit.
