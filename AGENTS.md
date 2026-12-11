# Portrettbilder på kampplakater

Bruk spillerens originale utseende. Bevar ansikt, kropp, hudtone, hår, drakt, draktnummer og sponsormerker. Ingen retusj, generative endringer, speiling eller fargefiltre på bildene. Plakaten skal ha en mørk overgang nederst over draktene. Overgangen skal begynne nedenfor ansiktene, slik at ansiktene alltid vises i originalfarger.

Tilpass hjemme- og bortespilleren ved å flytte og skalere hele bildet med låst sideforhold i plakaten. Plasser øynene på omtrent samme høyde og bruk avstanden fra øynene til haken som mål for omtrent lik ansiktsstørrelse. La spillernes naturlige forskjeller i kroppsbygning stå. Utsnittet på plakaten kan skjule deler av bildet nederst.

Når et portrett byttes, kontroller utsnittet mot det nye bildet og se begge spillerne sammen i skjermformatet.

## Logoer på kampplakater

Hent alle klubb-, liga-, forbunds- og øvrige logoer fra FILs Logobank. Bruk bankens variant for mørk bakgrunn der den finnes. Vis klubblogoene stort, rett forfra og med gjennomsiktig bakgrunn.

Når en nødvendig logo mangler, bestill den hos Logobanken. Kontroller først om samme forespørsel allerede er registrert. Vis navnet som tekst til Logobanken leverer logoen. Kampdata, eksterne nettsteder og lokale filer fra andre prosjekter kan ikke brukes som logokilde.

## Kontroll før publisering til arenaskjermer

Bygg den ferdige kampplakatsiden og kjør `python3 check_screen.py docs/kampplakater.html /tmp/fil-arenakontroll.html` fra prosjektmappen. Åpne kontrollfilen i nettleseren. Den viser begge lag i 1920 × 960, 1280 × 720 og 1080 × 1440, også med begrenset CSS-støtte og uten nett. Kontroller bakgrunn, ligaball, kamptekst, portretter, logoer og mellomrommet mellom tid og dato. Når kamputvalget eller motivet endres, tilpass testens kampuke og forventede kampdata.

Etter publisering kontrolleres klubbens faste nettadresse. Oppgi hva som er testet i nettleseren, og om det finnes en egen bekreftelse fra den fysiske skjermen.
