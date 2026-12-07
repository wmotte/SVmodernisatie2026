# input.grondtekst

De grondtekst per vers (`source_text`): Hebreeuws voor het Oude Testament en Grieks voor het Nieuwe, in dezelfde indeling als `input.sv/` (`<BOEK>/<BOEK>.<hoofdstuk>.json`, met per vers `verse_number` en `source_text`).

De 1657-tekst zelf staat niet in de repo. `scripts/sv1657_xml2json/bouw_input_sv.py` bouwt `input.sv/` op uit de XML van DBNL en neemt de grondtekst uit deze map over. Zie [scripts/sv1657_xml2json/README.md](../scripts/sv1657_xml2json/README.md).

Bij 93 verzen is `source_text` leeg, vooral door een andere versnummering (Psalmen, Job).
