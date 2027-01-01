# -*- coding: utf-8 -*-
"""Per-language reel scripts (35–45 s, voiced). Each scene:
(kicker, title_html, big(bool: logo card), [(narration, bullet_or_None), ...])
tts: ("kokoro", voice, espeak_lang) or ("espeak", espeak_voice)
"""
WA = "WhatsApp +44 7868 737497"
SITE = "cosmeticsafetypro.com"

LANGS = {
 "fr": {
  "name": "French", "flag": "FR", "tts": ("kokoro", "ff_siwis", "fr-fr"),
  "scenes": [
   ("Conformité UE &amp; Royaume-Uni", "Vous vendez des <em>cosmétiques</em> en Europe&nbsp;?", True, [
     ("Vous vendez des soins, des parfums ou des autobronzants en Europe ? Voici votre liste de contrôle.", None)]),
   ("Union européenne", "Ce qu'il vous <em>faut</em> dans l'UE", False, [
     ("Dans l'Union européenne, chaque produit a besoin de :", None),
     ("une personne responsable établie dans l'UE,", "Personne responsable UE"),
     ("un rapport sur la sécurité, signé par un évaluateur qualifié,", "Rapport de sécurité (CPSR)"),
     ("un dossier d'information sur le produit,", "Dossier d'information (PIF)"),
     ("et une notification sur le portail européen avant la mise en vente.", "Notification CPNP")]),
   ("Royaume-Uni", "Vous vendez en <em>Grande-Bretagne</em>&nbsp;?", False, [
     ("Pour la Grande-Bretagne, il vous faut aussi une personne responsable au Royaume-Uni", "Personne responsable UK"),
     ("et une notification britannique.", "Notification SCPN"),
     ("Et attention aux allergènes des parfums, au rétinol et au facteur de protection solaire.", "Allergènes · rétinol · FPS")]),
   ("Cosmetic Safety Pro", "Analyse <em>gratuite</em> de votre formule", True, [
     ("Nous nous occupons de tout. Envoyez-nous votre formule pour une analyse gratuite sur WhatsApp,", WA),
     ("ou rendez-vous sur notre site.", SITE)]),
  ]},
 "de": {
  "name": "German", "flag": "DE", "tts": ("piper", "de_DE-thorsten-high"),
  "scenes": [
   ("EU- &amp; UK-Konformität", "Sie verkaufen <em>Kosmetik</em> in Europa?", True, [
     ("Sie verkaufen Hautpflege, Parfüm oder Selbstbräuner in Europa? Hier ist Ihre Checkliste.", None)]),
   ("Europäische Union", "Das brauchen Sie in der <em>EU</em>", False, [
     ("In der Europäischen Union braucht jedes Produkt:", None),
     ("eine verantwortliche Person mit Sitz in der EU,", "Verantwortliche Person EU"),
     ("einen Sicherheitsbericht, unterzeichnet von einem qualifizierten Sicherheitsbewerter,", "Sicherheitsbericht (CPSR)"),
     ("eine Produktinformationsdatei,", "Produktinformationsdatei (PIF)"),
     ("und eine Notifizierung im EU-Portal vor dem Verkauf.", "CPNP-Notifizierung")]),
   ("Großbritannien", "Sie verkaufen in <em>Großbritannien</em>?", False, [
     ("Für Großbritannien brauchen Sie zusätzlich eine verantwortliche Person im Vereinigten Königreich", "Verantwortliche Person UK"),
     ("und eine britische Notifizierung.", "SCPN-Notifizierung"),
     ("Und achten Sie auf Duftstoff-Allergene, Retinol und den Lichtschutzfaktor.", "Allergene · Retinol · LSF")]),
   ("Cosmetic Safety Pro", "<em>Kostenlose</em> Rezepturprüfung", True, [
     ("Wir kümmern uns um alles. Senden Sie uns Ihre Rezeptur für eine kostenlose Prüfung per WhatsApp,", WA),
     ("oder besuchen Sie unsere Website.", SITE)]),
  ]},
 "it": {
  "name": "Italian", "flag": "IT", "tts": ("kokoro", "if_sara", "it"),
  "scenes": [
   ("Conformità UE e Regno Unito", "Vendete <em>cosmetici</em> in Europa?", True, [
     ("Vendete prodotti per la pelle, profumi o autoabbronzanti in Europa? Ecco la vostra lista di controllo.", None)]),
   ("Unione europea", "Cosa serve nell'<em>UE</em>", False, [
     ("Nell'Unione europea, ogni prodotto ha bisogno di:", None),
     ("una persona responsabile con sede nell'UE,", "Persona responsabile UE"),
     ("una relazione sulla sicurezza, firmata da un valutatore qualificato,", "Relazione sulla sicurezza (CPSR)"),
     ("un fascicolo informativo sul prodotto,", "Fascicolo informativo (PIF)"),
     ("e una notifica sul portale europeo prima della vendita.", "Notifica CPNP")]),
   ("Regno Unito", "Vendete in <em>Gran Bretagna</em>?", False, [
     ("Per la Gran Bretagna serve anche una persona responsabile nel Regno Unito", "Persona responsabile UK"),
     ("e una notifica britannica.", "Notifica SCPN"),
     ("E attenzione agli allergeni dei profumi, al retinolo e al fattore di protezione solare.", "Allergeni · retinolo · SPF")]),
   ("Cosmetic Safety Pro", "Analisi <em>gratuita</em> della formula", True, [
     ("Pensiamo a tutto noi. Inviateci la vostra formula per un'analisi gratuita su WhatsApp,", WA),
     ("oppure visitate il nostro sito.", SITE)]),
  ]},
 "es": {
  "name": "Spanish", "flag": "ES", "tts": ("kokoro", "ef_dora", "es"),
  "scenes": [
   ("Cumplimiento UE y Reino Unido", "¿Vende <em>cosméticos</em> en Europa?", True, [
     ("¿Vende cuidado de la piel, perfumes o autobronceadores en Europa? Esta es su lista de control.", None)]),
   ("Unión Europea", "Lo que necesita en la <em>UE</em>", False, [
     ("En la Unión Europea, cada producto necesita:", None),
     ("una persona responsable establecida en la UE,", "Persona responsable UE"),
     ("un informe de seguridad, firmado por un evaluador cualificado,", "Informe de seguridad (CPSR)"),
     ("un expediente de información del producto,", "Expediente de información (PIF)"),
     ("y una notificación en el portal europeo antes de la venta.", "Notificación CPNP")]),
   ("Reino Unido", "¿Vende en <em>Gran Bretaña</em>?", False, [
     ("Para Gran Bretaña también necesita una persona responsable en el Reino Unido", "Persona responsable UK"),
     ("y una notificación británica.", "Notificación SCPN"),
     ("Y cuidado con los alérgenos de perfumes, el retinol y el factor de protección solar.", "Alérgenos · retinol · FPS")]),
   ("Cosmetic Safety Pro", "Revisión <em>gratuita</em> de su fórmula", True, [
     ("Nosotros nos encargamos de todo. Envíenos su fórmula para una revisión gratuita por WhatsApp,", WA),
     ("o visite nuestra web.", SITE)]),
  ]},
 "nl": {
  "name": "Dutch", "flag": "NL", "tts": ("piper", "nl_BE-nathalie-medium"),
  "scenes": [
   ("EU- &amp; VK-naleving", "Verkoopt u <em>cosmetica</em> in Europa?", True, [
     ("Verkoopt u huidverzorging, parfum of zelfbruiners in Europa? Dit is uw checklist.", None)]),
   ("Europese Unie", "Wat u nodig hebt in de <em>EU</em>", False, [
     ("In de Europese Unie heeft elk product nodig:", None),
     ("een verantwoordelijke persoon in de EU,", "Verantwoordelijke persoon EU"),
     ("een veiligheidsrapport, ondertekend door een gekwalificeerde veiligheidsbeoordelaar,", "Veiligheidsrapport (CPSR)"),
     ("een productinformatiedossier,", "Productinformatiedossier (PIF)"),
     ("en een notificatie op het Europese portaal vóór de verkoop.", "CPNP-notificatie")]),
   ("Verenigd Koninkrijk", "Verkoopt u in <em>Groot-Brittannië</em>?", False, [
     ("Voor Groot-Brittannië hebt u ook een verantwoordelijke persoon in het Verenigd Koninkrijk nodig", "Verantwoordelijke persoon VK"),
     ("en een Britse notificatie.", "SCPN-notificatie"),
     ("En let op allergenen in parfum, retinol en de zonbeschermingsfactor.", "Allergenen · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Gratis</em> formulecheck", True, [
     ("Wij regelen alles. Stuur ons uw formule voor een gratis check via WhatsApp,", WA),
     ("of bezoek onze website.", SITE)]),
  ]},
 "pt": {
  "name": "Portuguese", "flag": "PT", "tts": ("kokoro", "pf_dora", "pt"),
  "scenes": [
   ("Conformidade UE e Reino Unido", "Vende <em>cosméticos</em> na Europa?", True, [
     ("Vende cuidados de pele, perfumes ou autobronzeadores na Europa? Esta é a sua lista de verificação.", None)]),
   ("União Europeia", "O que precisa na <em>UE</em>", False, [
     ("Na União Europeia, cada produto precisa de:", None),
     ("uma pessoa responsável estabelecida na UE,", "Pessoa responsável UE"),
     ("um relatório de segurança, assinado por um avaliador qualificado,", "Relatório de segurança (CPSR)"),
     ("um ficheiro de informações do produto,", "Ficheiro de informações (PIF)"),
     ("e uma notificação no portal europeu antes da venda.", "Notificação CPNP")]),
   ("Reino Unido", "Vende na <em>Grã-Bretanha</em>?", False, [
     ("Para a Grã-Bretanha, precisa também de uma pessoa responsável no Reino Unido", "Pessoa responsável UK"),
     ("e de uma notificação britânica.", "Notificação SCPN"),
     ("E atenção aos alergénios dos perfumes, ao retinol e ao fator de proteção solar.", "Alergénios · retinol · FPS")]),
   ("Cosmetic Safety Pro", "Análise <em>gratuita</em> da sua fórmula", True, [
     ("Nós tratamos de tudo. Envie-nos a sua fórmula para uma análise gratuita pelo WhatsApp,", WA),
     ("ou visite o nosso site.", SITE)]),
  ]},
 "pl": {
  "name": "Polish", "flag": "PL", "tts": ("piper", "pl_PL-gosia-medium"),
  "scenes": [
   ("Zgodność UE i Wielka Brytania", "Sprzedajesz <em>kosmetyki</em> w Europie?", True, [
     ("Sprzedajesz kosmetyki, perfumy lub samoopalacze w Europie? Oto Twoja lista kontrolna.", None)]),
   ("Unia Europejska", "Czego potrzebujesz w <em>UE</em>", False, [
     ("W Unii Europejskiej każdy produkt potrzebuje:", None),
     ("osoby odpowiedzialnej z siedzibą w UE,", "Osoba odpowiedzialna UE"),
     ("raportu bezpieczeństwa, podpisanego przez wykwalifikowanego oceniającego,", "Raport bezpieczeństwa (CPSR)"),
     ("dokumentacji informacyjnej produktu,", "Dokumentacja produktu (PIF)"),
     ("oraz zgłoszenia w europejskim portalu przed sprzedażą.", "Zgłoszenie CPNP")]),
   ("Wielka Brytania", "Sprzedajesz w <em>Wielkiej Brytanii</em>?", False, [
     ("W Wielkiej Brytanii potrzebujesz też osoby odpowiedzialnej w Zjednoczonym Królestwie", "Osoba odpowiedzialna UK"),
     ("i brytyjskiego zgłoszenia.", "Zgłoszenie SCPN"),
     ("Uważaj też na alergeny zapachowe, retinol i filtr przeciwsłoneczny.", "Alergeny · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Bezpłatna</em> analiza receptury", True, [
     ("Zajmiemy się wszystkim. Wyślij nam recepturę do bezpłatnej analizy przez WhatsApp,", WA),
     ("lub odwiedź naszą stronę.", SITE)]),
  ]},
 "sv": {
  "name": "Swedish", "flag": "SE", "tts": ("piper", "sv_SE-alma-medium"),
  "scenes": [
   ("EU och Storbritannien", "Säljer du <em>kosmetika</em> i Europa?", True, [
     ("Säljer du kosmetika, parfym eller brun utan sol i Europa? Här är din checklista.", None)]),
   ("Europeiska unionen", "Det här behöver du i <em>EU</em>", False, [
     ("I EU behöver varje produkt:", None),
     ("en ansvarig person i EU,", "Ansvarig person i EU"),
     ("en säkerhetsrapport, signerad av en behörig bedömare,", "Säkerhetsrapport (CPSR)"),
     ("en produktinformationsfil,", "Produktinformationsfil (PIF)"),
     ("och en anmälan i den europeiska portalen innan försäljning.", "CPNP-anmälan")]),
   ("Storbritannien", "Säljer du i <em>Storbritannien</em>?", False, [
     ("I Storbritannien behöver du dessutom en ansvarig person i Storbritannien", "Ansvarig person i UK"),
     ("och en brittisk anmälan.", "SCPN-anmälan"),
     ("Var också uppmärksam på doftallergener, retinol och solskydd.", "Allergener · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Kostnadsfri</em> granskning av receptet", True, [
     ("Vi tar hand om allt. Skicka ditt recept för en kostnadsfri granskning via WhatsApp,", WA),
     ("eller besök vår webbplats.", SITE)]),
  ]},
 "da": {
  "name": "Danish", "flag": "DK", "tts": ("piper", "da_DK-talesyntese-medium"),
  "scenes": [
   ("EU og Storbritannien", "Sælger du <em>kosmetik</em> i Europa?", True, [
     ("Sælger du hudpleje, parfume eller selvbruner i Europa? Her er din tjekliste.", None)]),
   ("Den Europæiske Union", "Det skal du have i <em>EU</em>", False, [
     ("I EU skal hvert produkt have:", None),
     ("en ansvarlig person med base i EU,", "Ansvarlig person i EU"),
     ("en sikkerhedsrapport, underskrevet af en kvalificeret vurderingsekspert,", "Sikkerhedsrapport (CPSR)"),
     ("en produktinformationsfil,", "Produktinformationsfil (PIF)"),
     ("og en anmeldelse i den europæiske portal, før salget starter.", "CPNP-anmeldelse")]),
   ("Storbritannien", "Sælger du i <em>Storbritannien</em>?", False, [
     ("I Storbritannien skal du desuden have en ansvarlig person i Storbritannien", "Ansvarlig person i UK"),
     ("og en britisk anmeldelse.", "SCPN-anmeldelse"),
     ("Hold også øje med duftallergener, retinol og solbeskyttelse.", "Allergener · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Gratis</em> gennemgang af din formel", True, [
     ("Vi klarer det hele. Send os din formel til en gratis gennemgang via WhatsApp,", WA),
     ("eller besøg vores hjemmeside.", SITE)]),
  ]},
 "fi": {
  "name": "Finnish", "flag": "FI", "tts": ("piper", "fi_FI-harri-medium", 0.83),
  "scenes": [
   ("EU- ja UK-vaatimukset", "Myytkö <em>kosmetiikkaa</em> Euroopassa?", True, [
     ("Myytkö ihonhoitotuotteita, hajusteita tai itseruskettavia tuotteita Euroopassa? Tässä on tarkistuslistasi.", None)]),
   ("Euroopan unioni", "Mitä tarvitset <em>EU:ssa</em>", False, [
     ("Euroopan unionissa jokainen tuote tarvitsee:", None),
     ("EU:hun sijoittautuneen vastuuhenkilön,", "Vastuuhenkilö EU"),
     ("pätevän arvioijan allekirjoittaman turvallisuusraportin,", "Turvallisuusraportti (CPSR)"),
     ("tuotetietoasiakirjan,", "Tuotetietoasiakirja (PIF)"),
     ("ja ilmoituksen EU:n portaaliin ennen myyntiä.", "CPNP-ilmoitus")]),
   ("Iso-Britannia", "Myytkö <em>Isossa-Britanniassa</em>?", False, [
     ("Isoon-Britanniaan tarvitset lisäksi vastuuhenkilön Yhdistyneessä kuningaskunnassa", "Vastuuhenkilö UK"),
     ("ja brittiläisen ilmoituksen.", "SCPN-ilmoitus"),
     ("Huomioi myös hajusteallergeenit, retinoli ja aurinkosuojakerroin.", "Allergeenit · retinoli · SPF")]),
   ("Cosmetic Safety Pro", "<em>Maksuton</em> reseptin tarkistus", True, [
     ("Hoidamme kaiken puolestasi. Lähetä reseptisi maksuttomaan tarkistukseen WhatsAppilla,", WA),
     ("tai käy verkkosivuillamme.", SITE)]),
  ]},
 "cs": {
  "name": "Czech", "flag": "CZ", "tts": ("piper", "cs_CZ-jirka-medium", 0.74),
  "scenes": [
   ("EU a Spojené království", "Prodáváte <em>kosmetiku</em> v Evropě?", True, [
     ("Prodáváte kosmetiku nebo parfémy v Evropě? Tady je váš kontrolní seznam.", None)]),
   ("Evropská unie", "Co potřebujete v <em>EU</em>", False, [
     ("V Evropské unii potřebuje každý výrobek:", None),
     ("odpovědnou osobu se sídlem v EU,", "Odpovědná osoba v EU"),
     ("zprávu o bezpečnosti, podepsanou kvalifikovaným hodnotitelem,", "Zpráva o bezpečnosti (CPSR)"),
     ("informační dokumentaci o výrobku,", "Informační dokumentace (PIF)"),
     ("a oznámení na evropském portálu ještě před zahájením prodeje.", "Oznámení CPNP")]),
   ("Spojené království", "Prodáváte i ve <em>Velké Británii</em>?", False, [
     ("Ve Velké Británii navíc potřebujete britskou odpovědnou osobu", "Odpovědná osoba v UK"),
     ("a britské oznámení.", "Oznámení SCPN"),
     ("Pozor také na alergeny ve vůních, retinol a ochranu před sluncem.", "Alergeny · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Bezplatná</em> kontrola vaší receptury", True, [
     ("Pošlete nám recepturu na bezplatnou kontrolu přes WhatsApp,", WA),
     ("nebo navštivte náš web.", SITE)]),
  ]},
 "sk": {
  "name": "Slovak", "flag": "SK", "tts": ("piper", "sk_SK-lili-medium", 0.8),
  "scenes": [
   ("EÚ a Spojené kráľovstvo", "Predávate <em>kozmetiku</em> v Európe?", True, [
     ("Predávate kozmetiku alebo parfumy v Európe? Tu je váš kontrolný zoznam.", None)]),
   ("Európska únia", "Čo potrebujete v <em>EÚ</em>", False, [
     ("V Európskej únii potrebuje každý výrobok:", None),
     ("zodpovednú osobu so sídlom v EÚ,", "Zodpovedná osoba v EÚ"),
     ("správu o bezpečnosti, podpísanú kvalifikovaným posudzovateľom,", "Správa o bezpečnosti (CPSR)"),
     ("informačnú dokumentáciu o výrobku,", "Informačná dokumentácia (PIF)"),
     ("a oznámenie na európskom portáli ešte pred začatím predaja.", "Oznámenie CPNP")]),
   ("Spojené kráľovstvo", "Predávate aj vo <em>Veľkej Británii</em>?", False, [
     ("Vo Veľkej Británii navyše potrebujete britskú zodpovednú osobu", "Zodpovedná osoba v UK"),
     ("a britské oznámenie.", "Oznámenie SCPN"),
     ("Pozor aj na alergény vo vôňach, retinol a ochranu pred slnkom.", "Alergény · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Bezplatná</em> kontrola vašej receptúry", True, [
     ("Pošlite nám receptúru na bezplatnú kontrolu cez WhatsApp,", WA),
     ("alebo navštívte náš web.", SITE)]),
  ]},
 "hu": {
  "name": "Hungarian", "flag": "HU", "tts": ("piper", "hu_HU-anna-medium", 0.85),
  "scenes": [
   ("EU és Egyesült Királyság", "Kozmetikumot <em>árul</em> Európában?", True, [
     ("Kozmetikumot vagy parfümöt árul Európában? Itt az ellenőrzőlistája.", None)]),
   ("Európai Unió", "Ami kell az <em>EU-ban</em>", False, [
     ("Az Európai Unióban minden terméknek kell:", None),
     ("egy EU-ban székhellyel rendelkező felelős személy,", "Felelős személy az EU-ban"),
     ("egy biztonsági értékelés, amelyet képesített értékelő ír alá,", "Biztonsági jelentés (CPSR)"),
     ("egy termékinformációs dokumentáció,", "Termékinformációs dosszié (PIF)"),
     ("és bejelentés az európai portálon még a forgalmazás előtt.", "CPNP bejelentés")]),
   ("Egyesült Királyság", "Nagy-Britanniában <em>is</em> árul?", False, [
     ("Nagy-Britanniában ezen felül brit felelős személy kell", "Felelős személy az UK-ban"),
     ("és brit bejelentés.", "SCPN bejelentés")
     ,("Figyeljen az illatanyag-allergénekre, a retinolra és a fényvédelemre is.", "Allergének · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Ingyenes</em> receptúra-ellenőrzés", True, [
     ("Küldje el receptúráját ingyenes ellenőrzésre WhatsAppon,", WA),
     ("vagy látogasson el weboldalunkra.", SITE)]),
  ]},
 "ro": {
  "name": "Romanian", "flag": "RO", "tts": ("piper", "ro_RO-mihai-medium", 0.9),
  "scenes": [
   ("Conformitate UE și Marea Britanie", "Vindeți <em>cosmetice</em> în Europa?", True, [
     ("Vindeți cosmetice sau parfumuri în Europa? Iată lista dumneavoastră de verificare.", None)]),
   ("Uniunea Europeană", "Ce vă trebuie în <em>UE</em>", False, [
     ("În Uniunea Europeană, fiecare produs are nevoie de:", None),
     ("o persoană responsabilă cu sediul în UE,", "Persoană responsabilă în UE"),
     ("un raport de siguranță semnat de un evaluator calificat,", "Raport de siguranță (CPSR)"),
     ("un dosar cu informații despre produs,", "Dosarul produsului (PIF)"),
     ("și notificarea pe portalul european înainte de vânzare.", "Notificare CPNP")]),
   ("Marea Britanie", "Vindeți și în <em>Marea Britanie</em>?", False, [
     ("Pentru Marea Britanie aveți nevoie și de o persoană responsabilă britanică", "Persoană responsabilă în UK"),
     ("și de notificarea britanică.", "Notificare SCPN"),
     ("Atenție și la alergenii din parfumuri, la retinol și la protecția solară.", "Alergeni · retinol · SPF")]),
   ("Cosmetic Safety Pro", "Verificare <em>gratuită</em> a formulei", True, [
     ("Trimiteți-ne formula pentru o verificare gratuită pe WhatsApp", WA),
     ("sau vizitați site-ul nostru.", SITE)]),
  ]},
 "hr": {
  "name": "Croatian", "flag": "HR", "tts": ("file", "reels/lang/hr-voice-ttsmaker.mp3"),
  "scenes": [
   ("Usklađenost EU i UK", "Prodajete <em>kozmetiku</em> u Europi?", True, [
     ("Prodajete kozmetiku, parfeme ili samopotamnjivače u Europi? Evo vašeg popisa za provjeru.", None)]),
   ("Europska unija", "Što vam treba u <em>EU</em>", False, [
     ("U Europskoj uniji svaki proizvod treba:", None),
     ("odgovornu osobu sa sjedištem u EU,", "Odgovorna osoba EU"),
     ("izvješće o sigurnosti koje potpisuje kvalificirani procjenitelj,", "Izvješće o sigurnosti (CPSR)"),
     ("dokumentaciju s informacijama o proizvodu,", "Dokumentacija proizvoda (PIF)"),
     ("i prijavu na europskom portalu prije prodaje.", "Prijava CPNP")]),
   ("Velika Britanija", "Prodajete u <em>Velikoj Britaniji</em>?", False, [
     ("Za Veliku Britaniju trebate i odgovornu osobu u Ujedinjenom Kraljevstvu", "Odgovorna osoba UK"),
     ("i britansku prijavu.", "Prijava SCPN"),
     ("I pazite na alergene u mirisima, retinol i zaštitni faktor.", "Alergeni · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Besplatna</em> provjera formulacije", True, [
     ("Mi se brinemo o svemu. Pošaljite nam svoju formulaciju na besplatnu provjeru putem WhatsAppa", WA),
     ("ili posjetite našu web stranicu.", SITE)]),
  ]},
 "bg": {
  "name": "Bulgarian", "flag": "BG", "tts": ("piper", "bg_BG-dimitar-medium", 0.9),
  "scenes": [
   ("ЕС и Обединеното кралство", "Продавате ли <em>козметика</em> в Европа?", True, [
     ("Продавате козметика, парфюми или автотан в Европа? Ето вашия списък за проверка.", None)]),
   ("Европейският съюз", "Какво ви трябва в <em>ЕС</em>", False, [
     ("В ЕС всеки продукт се нуждае от:", None),
     ("отговорно лице, установено в ЕС,", "Отговорно лице в ЕС"),
     ("доклад за безопасност, подписан от квалифициран оценител,", "Доклад за безопасност (CPSR)"),
     ("досие на продукта,", "Досие на продукта (PIF)"),
     ("и нотификация в европейския портал преди продажбата.", "Нотификация CPNP")]),
   ("Обединено кралство", "Продавате ли във <em>Великобритания</em>?", False, [
     ("За Великобритания ви трябва и отговорно лице във Великобритания", "Отговорно лице в UK"),
     ("и британска нотификация.", "Нотификация SCPN"),
     ("Внимавайте и с алергените в парфюмите, ретинола и слънцезащитния фактор.", "Алергени · ретинол · SPF")]),
   ("Cosmetic Safety Pro", "<em>Безплатен</em> преглед на формулата", True, [
     ("Ние се грижим за всичко. Изпратете формулата си за безплатен преглед през WhatsApp,", WA),
     ("или посетете нашия уебсайт.", SITE)]),
  ]},
 "el": {
  "name": "Greek", "flag": "GR", "tts": ("piper", "el_GR-rapunzelina-medium", 0.9),
  "scenes": [
   ("ΕΕ και Ηνωμένο Βασίλειο", "Πουλάτε <em>καλλυντικά</em> στην Ευρώπη;", True, [
     ("Πουλάτε καλλυντικά, αρώματα ή αυτομαυριστικά στην Ευρώπη; Ορίστε η λίστα ελέγχου σας.", None)]),
   ("Ευρωπαϊκή Ένωση", "Τι χρειάζεστε στην <em>ΕΕ</em>", False, [
     ("Στην ΕΕ κάθε προϊόν χρειάζεται:", None),
     ("ένα Υπεύθυνο Πρόσωπο εγκατεστημένο στην ΕΕ,", "Υπεύθυνο Πρόσωπο ΕΕ"),
     ("έκθεση ασφάλειας, υπογεγραμμένη από πιστοποιημένο αξιολογητή,", "Έκθεση ασφάλειας (CPSR)"),
     ("φάκελο πληροφοριών προϊόντος,", "Φάκελος προϊόντος (PIF)"),
     ("και κοινοποίηση στην ευρωπαϊκή πύλη πριν από την πώληση.", "Κοινοποίηση CPNP")]),
   ("Ηνωμένο Βασίλειο", "Πουλάτε στο <em>Ηνωμένο Βασίλειο</em>;", False, [
     ("Για το Ηνωμένο Βασίλειο χρειάζεστε επιπλέον Υπεύθυνο Πρόσωπο στη Βρετανία", "Υπεύθυνο Πρόσωπο UK"),
     ("και βρετανική κοινοποίηση.", "Κοινοποίηση SCPN"),
     ("Προσέξτε επίσης τα αλλεργιογόνα αρωμάτων, τη ρετινόλη και τον δείκτη αντηλιακού.", "Αλλεργιογόνα · ρετινόλη · SPF")]),
   ("Cosmetic Safety Pro", "<em>Δωρεάν</em> έλεγχος της σύνθεσής σας", True, [
     ("Αναλαμβάνουμε τα πάντα. Στείλτε μας τη σύνθεσή σας για δωρεάν έλεγχο στο WhatsApp,", WA),
     ("ή επισκεφθείτε την ιστοσελίδα μας.", SITE)]),
  ]},
 "sl": {
  "name": "Slovenian", "flag": "SI", "tts": ("piper", "sl_SI-artur-medium", 0.9),
  "scenes": [
   ("EU in Združeno kraljestvo", "Prodajate <em>kozmetiko</em> v Evropi?", True, [
     ("Prodajate kozmetiko ali parfume v Evropi? Brez teh štirih stvari izdelka ne smete prodajati.", None)]),
   ("Evropska unija", "Kaj potrebujete v <em>EU</em>", False, [
     ("V EU vsak izdelek potrebuje:", None),
     ("odgovorno osebo s sedežem v EU,", "Odgovorna oseba v EU"),
     ("poročilo o varnosti, ki ga podpiše usposobljen ocenjevalec,", "Poročilo o varnosti (CPSR)"),
     ("dokumentacijo z informacijami o izdelku,", "Dokumentacija izdelka (PIF)"),
     ("in priglasitev na evropskem portalu pred prodajo.", "Priglasitev CPNP")]),
   ("Združeno kraljestvo", "Prodajate v <em>Veliki Britaniji</em>?", False, [
     ("Za Veliko Britanijo potrebujete še odgovorno osebo v Združenem kraljestvu", "Odgovorna oseba v UK"),
     ("in britansko priglasitev.", "Priglasitev SCPN"),
     ("Bodite pozorni tudi na alergene v dišavah, retinol in zaščitni faktor.", "Alergeni · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Brezplačen</em> pregled formulacije", True, [
     ("Za vse poskrbimo mi. Pošljite nam svojo formulacijo v brezplačen pregled prek WhatsAppa", WA),
     ("ali obiščite našo spletno stran.", SITE)]),
  ]},
 "lt": {
  "name": "Lithuanian", "flag": "LT", "tts": ("piper", "lt_LT-ingute-medium", 0.9),
  "scenes": [
   ("ES ir Jungtinė Karalystė", "Parduodate <em>kosmetiką</em> Europoje?", True, [
     ("Parduodate kosmetiką ar kvepalus Europoje? Be šių keturių dalykų savo produkto parduoti negalite.", None)]),
   ("Europos Sąjunga", "Ko reikia <em>ES</em>", False, [
     ("Europos Sąjungoje kiekvienam produktui reikia:", None),
     ("atsakingojo asmens, įsisteigusio ES,", "Atsakingasis asmuo ES"),
     ("saugos ataskaitos, kurią pasirašo kvalifikuotas vertintojas,", "Saugos ataskaita (CPSR)"),
     ("produkto informacinės bylos,", "Produkto informacinė byla (PIF)"),
     ("ir pranešimo Europos portale prieš pradedant prekybą.", "Pranešimas CPNP")]),
   ("Jungtinė Karalystė", "Parduodate <em>Didžiojoje Britanijoje</em>?", False, [
     ("Didžiajai Britanijai dar reikia atsakingojo asmens Jungtinėje Karalystėje", "Atsakingasis asmuo JK"),
     ("ir britiško pranešimo.", "Pranešimas SCPN"),
     ("Atkreipkite dėmesį ir į kvapiųjų medžiagų alergenus, retinolį ir apsaugos nuo saulės faktorių.", "Alergenai · retinolis · SPF")]),
   ("Cosmetic Safety Pro", "<em>Nemokama</em> formulės peržiūra", True, [
     ("Viskuo pasirūpinsime mes. Atsiųskite savo formulę nemokamai peržiūrai per WhatsApp", WA),
     ("arba apsilankykite mūsų svetainėje.", SITE)]),
  ]},
 "lv": {
  "name": "Latvian", "flag": "LV", "tts": ("piper", "lv_LV-aivars-medium", 0.8),
  "scenes": [
   ("ES un Lielbritānija", "Pārdodat <em>kosmētiku</em> Eiropā?", True, [
     ("Pārdodat kosmētiku vai smaržas Eiropā? Bez šīm četrām lietām savu produktu pārdot nedrīkstat.", None)]),
   ("Eiropas Savienība", "Kas nepieciešams <em>ES</em>", False, [
     ("Eiropas Savienībā katram produktam ir nepieciešama:", None),
     ("atbildīgā persona, kas reģistrēta ES,", "Atbildīgā persona ES"),
     ("drošuma ziņojums, ko parakstījis kvalificēts vērtētājs,", "Drošuma ziņojums (CPSR)"),
     ("produkta informācijas dokumentācija,", "Produkta dokumentācija (PIF)"),
     ("un paziņojums Eiropas portālā pirms pārdošanas.", "CPNP paziņojums")]),
   ("Apvienotā Karaliste", "Pārdodat <em>Lielbritānijā</em>?", False, [
     ("Lielbritānijai papildus nepieciešama atbildīgā persona Apvienotajā Karalistē", "Atbildīgā persona AK"),
     ("un britu paziņojums.", "SCPN paziņojums"),
     ("Pievērsiet uzmanību arī smaržvielu alergēniem, retinolam un saules aizsardzības faktoram.", "Alergēni · retinols · SPF")]),
   ("Cosmetic Safety Pro", "<em>Bezmaksas</em> receptūras pārbaude", True, [
     ("Mēs parūpēsimies par visu. Atsūtiet savu receptūru bezmaksas pārbaudei WhatsApp", WA),
     ("vai apmeklējiet mūsu tīmekļa vietni.", SITE)]),
  ]},

 "et": {
  "name": "Estonian", "flag": "EE", "tts": ("piper", "et_EE-news-medium", 0.9),
  "scenes": [
   ("EL ja Ühendkuningriik", "Müüte <em>kosmeetikat</em> Euroopas?", True, [
     ("Müüte kosmeetikat või parfüümi Euroopas? Ilma nende nelja asjata ei tohi te oma toodet müüa.", None)]),
   ("Euroopa Liit", "Mida vajate <em>ELis</em>", False, [
     ("Euroopa Liidus vajab iga toode:", None),
     ("ELis asuvat vastutavat isikut,", "Vastutav isik ELis"),
     ("ohutusaruannet, mille allkirjastab kvalifitseeritud hindaja,", "Ohutusaruanne (CPSR)"),
     ("tooteteabe toimikut,", "Tooteteabe toimik (PIF)"),
     ("ja teavitust Euroopa portaalis enne müüki.", "CPNP teavitus")]),
   ("Ühendkuningriik", "Müüte <em>Suurbritannias</em>?", False, [
     ("Suurbritannia jaoks on lisaks vaja Ühendkuningriigis asuvat vastutavat isikut", "Vastutav isik UKs"),
     ("ja Briti teavitust.", "SCPN teavitus"),
     ("Pöörake tähelepanu ka lõhnaallergeenidele, retinoolile ja päikesekaitsefaktorile.", "Allergeenid · retinool · SPF")]),
   ("Cosmetic Safety Pro", "<em>Tasuta</em> valemi ülevaatus", True, [
     ("Me hoolitseme kõige eest. Saatke oma valem tasuta ülevaatuseks WhatsAppi kaudu", WA),
     ("või külastage meie veebilehte.", SITE)]),
  ]},
 "no": {
  "name": "Norwegian", "flag": "NO", "tts": ("piper", "no_NO-talesyntese-medium", 0.9),
  "scenes": [
   ("EU og Storbritannia", "Selger du <em>kosmetikk</em> i Europa?", True, [
     ("Selger du kosmetikk eller parfyme i Europa? Uten disse fire tingene kan du ikke selge produktet ditt.", None)]),
   ("Den europeiske union", "Dette trenger du i <em>EU</em>", False, [
     ("I EU trenger hvert produkt:", None),
     ("en ansvarlig person etablert i EU,", "Ansvarlig person i EU"),
     ("en sikkerhetsrapport signert av en kvalifisert vurderer,", "Sikkerhetsrapport (CPSR)"),
     ("en produktinformasjonsfil,", "Produktfil (PIF)"),
     ("og en varsling i det europeiske portalen før salg.", "CPNP-varsling")]),
   ("Storbritannia", "Selger du i <em>Storbritannia</em>?", False, [
     ("For Storbritannia trenger du i tillegg en ansvarlig person i Storbritannia", "Ansvarlig person i UK"),
     ("og en britisk varsling.", "SCPN-varsling"),
     ("Vær også oppmerksom på parfymeallergener, retinol og solfaktor.", "Allergener · retinol · SPF")]),
   ("Cosmetic Safety Pro", "<em>Gratis</em> gjennomgang av formelen din", True, [
     ("Vi tar oss av alt. Send oss formelen din til gratis gjennomgang på WhatsApp", WA),
     ("eller besøk nettsiden vår.", SITE)]),
  ]},
}

# Topic reels (own script, not the checklist). Key = "<code>-<slug>"; "base" = language code (CTA/flag).
TOPICS = {
 "cs-salon": {
  "base": "cs", "out": "cs-salon-professional-products",
  "name": "Czech", "flag": "CZ", "tts": ("piper", "cs_CZ-jirka-medium", 0.75),
  "scenes": [
   ("Salonní produkty \u00b7 EU", "Jen pro <em>salony</em>? Pravidla platí stejně", True, [
     ("Prodáváte produkty jen pro salony? Pravidla platí úplně stejně.", None)]),
   ("Pravidlo", "Profesionální = <em>kosmetika</em>", False, [
     ("Barvy na vlasy nebo gely na nehty pro salony jsou podle práva EU kosmetika.", "Salonní produkty = kosmetika"),
     ("Musí být bezpečné i při běžné práci v salonu.", "Bezpečné i při práci v salonu"),
     ("Nápis pro profesionály vás povinností nezbaví.", "„Pro profesionály“ nic neruší")]),
   ("Co potřebujete", "Stejné <em>dokumenty</em>", False, [
     ("Potřebujete odpovědnou osobu v EU,", "Odpovědná osoba v EU"),
     ("zprávu o bezpečnosti a PIF,", "Zpráva o bezpečnosti (CPSR) + PIF"),
     ("oznámení v CPNP před prodejem,", "Oznámení CPNP před prodejem"),
     ("a na etiketě upozornění pro profesionály.", "Upozornění pro profesionály na etiketě")]),
   ("Cosmetic Safety Pro", "<em>Bezplatná</em> kontrola salonní řady", True, [
     ("Máte salonní řadu? Pošlete ji na bezplatnou kontrolu přes WhatsApp,", WA),
     ("nebo navštivte náš web.", SITE)]),
  ]},
 "sv-influencer": {
  "base": "sv", "out": "sv-influencer-collab-responsible-person",
  "name": "Swedish", "flag": "SE", "tts": ("piper", "sv_SE-alma-medium", 0.8),
  "scenes": [
   ("Influencer-samarbete \u00b7 EU", "Egen produkt med en <em>influencer</em>? Vem ansvarar?", True, [
     ("Lanserar du en kosmetisk produkt tillsammans med en influencer? Vem är egentligen ansvarig enligt lagen?", None)]),
   ("Regeln", "Namnet på förpackningen <em>avgör</em>", False, [
     ("Enligt EU:s kosmetikaförordning räknas den som säljer produkten under sitt eget namn eller varumärke som tillverkare.", "Eget namn eller varumärke = tillverkare"),
     ("Tillverkaren är ansvarig person, om inte någon annan har utsetts skriftligt.", "Ansvarig person, om inget skriftligt mandat"),
     ("Bestäm därför i avtalet vem som är ansvarig person.", "Skriv in det i avtalet")]),
   ("Ansvarig person", "Det här måste <em>finnas</em>", False, [
     ("Den ansvariga personen ser till att det finns en säkerhetsrapport och en produktinformationsfil,", "Säkerhetsrapport (CPSR) + PIF"),
     ("en anmälan i CPNP innan försäljning,", "CPNP-anmälan före försäljning"),
     ("och svensk text för innehåll, hållbarhet, varningar och funktion.", "Svenska på etiketten"),
     ("Och tänk på att influencerns inlägg också räknas som påståenden om produkten.", "Inlägg = produktpåståenden")]),
   ("Cosmetic Safety Pro", "<em>Gratis</em> koll av ert samarbete", True, [
     ("Planerar ni ett samarbete? Skicka oss produkten för en kostnadsfri kontroll via WhatsApp,", WA),
     ("eller besök vår webbplats.", SITE)]),
  ]},
 "pt-shades": {
  "base": "pt", "out": "pt-shades-and-variants",
  "name": "Portuguese", "flag": "PT", "tts": ("piper", "pt_PT-tug\u00e3o-medium", 0.9),
  "scenes": [
   ("Cores e variantes \u00b7 UE", "Batom em <em>10 tons</em>? E a papelada?", True, [
     ("Vai lançar um batom em dez tons? Cada tom precisa da sua própria papelada?", None)]),
   ("A regra", "Cada tom é um <em>produto</em>", False, [
     ("Para a lei europeia, cada tom que coloca no mercado é um produto cosmético.", None),
     ("A avaliação de segurança precisa da fórmula exata de cada tom,", "Fórmula exata de cada tom"),
     ("e cada corante tem de ser permitido, dentro dos limites do anexo quatro.", "Corantes do anexo IV"),
     ("Confirme também que a notificação no portal CPNP cobre todos os tons.", "Todos os tons notificados no CPNP")]),
   ("Um relatório para todos?", "Quando um <em>relatório</em> chega", False, [
     ("Um único relatório de segurança para toda a gama é possível,", "Um relatório para a gama"),
     ("mas só se os tons diferirem apenas nos corantes, sem impacto na segurança,", "Só muda o corante, sem impacto"),
     ("e o avaliador tem de o justificar por escrito.", "Justificado pelo avaliador")]),
   ("Cosmetic Safety Pro", "Verificação <em>gratuita</em> da sua gama", True, [
     ("Tem uma gama com vários tons? Envie-nos as fórmulas para uma verificação gratuita pelo WhatsApp,", WA),
     ("ou visite o nosso site.", SITE)]),
  ]},
 "nl-borderline": {
  "base": "nl", "out": "nl-cosmetic-or-medicine",
  "name": "Dutch", "flag": "NL", "tts": ("piper", "nl_BE-nathalie-medium", 0.9),
  "scenes": [
   ("Cosmetica of geneesmiddel?", "Belooft uw crème <em>acne te genezen</em>?", True, [
     ("Belooft uw crème acne of eczeem te genezen? Dan verkoopt u misschien geen cosmetica, maar een geneesmiddel.", None)]),
   ("Hoe wordt het beoordeeld?", "Vier <em>vragen</em>", False, [
     ("Toezichthouders kijken naar het hele product:", None),
     ("de functie: verzorgt het, of behandelt het?", "Functie: verzorgen of behandelen?"),
     ("de presentatie en de claims, op het etiket, de website en sociale media,", "Presentatie &amp; claims"),
     ("de samenstelling,", "Samenstelling"),
     ("en waar het wordt aangebracht.", "Plaats van aanbrengen")]),
   ("Grensgevallen", "Let op deze <em>claims</em>", False, [
     ("Belooft u dat het een ziekte behandelt, geneest of voorkomt? Dan geldt het als geneesmiddel.", "“Geneest acne of eczeem” = geneesmiddel"),
     ("Een handgel die bacteriën doodt, valt onder de biocidenverordening.", "“Doodt bacteriën” = biocide"),
     ("En bij twijfel gaat de geneesmiddelenwetgeving voor.", "Bij twijfel: geneesmiddelenwet")]),
   ("Cosmetic Safety Pro", "<em>Gratis</em> claimcheck", True, [
     ("Twijfelt u over uw claims? Stuur ons uw etiket voor een gratis check via WhatsApp,", WA),
     ("of bezoek onze website.", SITE)]),
  ]},
 "de-perfume": {
  "base": "de", "out": "de-perfume-safety-assessment",
  "name": "German", "flag": "DE", "tts": ("piper", "de_DE-thorsten-medium", 0.9),
  "scenes": [
   ("Parfüm &amp; EU-Recht", "Verkaufen Sie <em>Parfüm</em> in der EU?", True, [
     ("Verkaufen Sie Parfüm in der EU? Dann brauchen Sie eine Sicherheitsbewertung, bevor die erste Flasche verkauft wird.", None)]),
   ("Kosmetikverordnung", "Parfüm ist <em>Kosmetik</em>", False, [
     ("Parfüm gilt rechtlich als Kosmetikum. Deshalb braucht jedes Produkt:", None),
     ("einen Sicherheitsbericht mit Teil A, den Sicherheitsinformationen,", "Sicherheitsbericht Teil A"),
     ("und Teil B, die Bewertung durch einen qualifizierten Sicherheitsbewerter,", "Teil B: Bewertung"),
     ("sowie eine Meldung im europäischen Portal CPNP.", "CPNP-Meldung")]),
   ("Duftstoffe", "Was bei <em>Parfüm</em> dazukommt", False, [
     ("Bei Parfüm kommen noch zwei Dinge dazu.", None),
     ("Das IFRA-Zertifikat Ihres Duftstofflieferanten ersetzt die Sicherheitsbewertung nicht.", "IFRA-Zertifikat ≠ Bewertung"),
     ("Und über achtzig Duftallergene müssen ab bestimmten Mengen auf dem Etikett stehen.", "80+ Allergene aufs Etikett")]),
   ("Cosmetic Safety Pro", "<em>Kostenlose</em> Prüfung Ihrer Formel", True, [
     ("Wir kümmern uns um alles. Schicken Sie uns Ihre Duftformel zur kostenlosen Prüfung per WhatsApp", WA),
     ("oder besuchen Sie unsere Website.", SITE)]),
  ]},
 "fr-preservatives": {
  "base": "fr", "out": "fr-preservatives-annex-v",
  "name": "French", "flag": "FR", "tts": ("piper", "fr_FR-siwis-medium", 0.9),
  "scenes": [
   ("Conformité UE", "Votre <em>conservateur</em> est-il autorisé&nbsp;?", True, [
     ("Vous vendez des cosmétiques en Europe ? Votre conservateur est-il vraiment autorisé ?", None)]),
   ("Annexe V", "La liste des <em>conservateurs</em>", False, [
     ("Dans l'Union européenne, un cosmétique ne peut contenir que les conservateurs de l'annexe V du règlement cosmétique.", None),
     ("Seuls les conservateurs de la liste sont permis,", "Liste de l'annexe V"),
     ("dans les limites et conditions fixées,", "Limites et conditions"),
     ("et tous figurent dans la liste des ingrédients.", "Liste des ingrédients")]),
   ("Pour votre dossier", "Que faire <em>concrètement</em>&nbsp;?", False, [
     ("Vérifiez chaque conservateur dans l'annexe V,", "Vérifier l'annexe V"),
     ("prouvez son efficacité avec un test de conservation,", "Test de conservation"),
     ("et intégrez le tout dans votre rapport de sécurité.", "Rapport de sécurité (CPSR)")]),
   ("Cosmetic Safety Pro", "Analyse <em>gratuite</em> de votre formule", True, [
     ("Nous nous occupons de tout. Envoyez-nous votre formule pour une analyse gratuite sur WhatsApp,", WA),
     ("ou rendez-vous sur notre site.", SITE)]),
  ]},
 "es-uv": {
  "base": "es", "out": "es-uv-filters-annex-vi",
  "name": "Spanish", "flag": "ES", "tts": ("piper", "es_ES-davefx-medium", 0.9),
  "scenes": [
   ("Normativa UE", "¿Sus <em>filtros UV</em> son legales?", True, [
     ("¿Su producto lleva filtros UV? En Europa solo se permiten los de una lista oficial.", None)]),
   ("Anexo VI", "La lista de <em>filtros UV</em>", False, [
     ("En la Unión Europea, un cosmético solo puede llevar los filtros UV del anexo VI del Reglamento de cosméticos.", None),
     ("Solo los filtros de la lista oficial,", "Lista del anexo VI"),
     ("dentro de los límites y condiciones fijados,", "Límites y condiciones"),
     ("y cualquier otro filtro está prohibido.", "Los demás, prohibidos")]),
   ("Antes de lanzar", "Qué debe <em>revisar</em>", False, [
     ("Compruebe cada filtro en el anexo VI,", "Revisar el anexo VI"),
     ("respete la concentración máxima permitida,", "Concentración máxima"),
     ("y refléjelo en su informe de seguridad.", "Informe de seguridad (CPSR)")]),
   ("Cosmetic Safety Pro", "Revisión <em>gratuita</em> de su fórmula", True, [
     ("Nosotros nos encargamos de todo. Envíenos su fórmula para una revisión gratuita por WhatsApp", WA),
     ("o visite nuestra web.", SITE)]),
  ]},
 "it-cmr": {
  "base": "it", "out": "it-cmr-substances-art15",
  "name": "Italian", "flag": "IT", "tts": ("piper", "it_IT-paola-medium", 0.9),
  "scenes": [
   ("Conformità UE", "Sostanze <em>CMR</em> nei cosmetici?", True, [
     ("Vendi cosmetici in Europa? Alcune sostanze sono vietate perché cancerogene o tossiche per la riproduzione.", None)]),
   ("Articolo 15", "Le sostanze <em>CMR</em>", False, [
     ("Il regolamento cosmetico vieta le sostanze CMR: cancerogene, mutagene o tossiche per la riproduzione.", None),
     ("Categoria 2: vietata, salvo parere positivo del comitato scientifico SCCS,", "Categoria 2: vietata"),
     ("categorie 1A e 1B: vietate, con eccezioni molto rigorose,", "1A e 1B: eccezioni limitate"),
     ("per esempio quando non esistono alternative adatte.", "Nessuna alternativa")]),
   ("Cosa fare", "Cosa <em>controllare</em>", False, [
     ("Verifica la classificazione CMR di ogni ingrediente.", "Classificazione CMR"),
     ("Le classificazioni cambiano nel tempo,", "Classificazioni in evoluzione"),
     ("quindi rivedi regolarmente le tue formule.", "Rivedi le formule")]),
   ("Cosmetic Safety Pro", "Analisi <em>gratuita</em> della tua formula", True, [
     ("Ci occupiamo noi di tutto. Inviaci la tua formula per un controllo gratuito su WhatsApp", WA),
     ("oppure visita il nostro sito.", SITE)]),
  ]},
 "pl-poison": {
  "base": "pl", "out": "pl-frame-formulation-poison-centres",
  "name": "Polish", "flag": "PL", "tts": ("piper", "pl_PL-gosia-medium", 0.9),
  "scenes": [
   ("Zgodność UE", "Co jeśli ktoś połknie Twój <em>kosmetyk</em>?", True, [
     ("Co się stanie, jeśli ktoś połknie Twój kosmetyk? Lekarze muszą wiedzieć, co jest w środku.", None)]),
   ("Zgłoszenie CPNP", "Formuła <em>ramowa</em> w CPNP", False, [
     ("Przed wprowadzeniem produktu na rynek UE przekazujesz w portalu CPNP formułę ramową.", None),
     ("Podaje ona kategorie składników i ich maksymalne stężenia,", "Kategorie i maksymalne stężenia"),
     ("ma umożliwić szybkie leczenie w razie zatrucia,", "Szybka pomoc medyczna"),
     ("a korzystają z niej ośrodki toksykologiczne.", "Ośrodki toksykologiczne")]),
   ("Twoja rola", "Co <em>musisz</em> zrobić", False, [
     ("Przygotuj formułę ramową dla każdego produktu,", "Formuła ramowa"),
     ("zgłoś produkt w CPNP przed sprzedażą,", "Zgłoszenie CPNP"),
     ("i miej pełny skład w dokumentacji PIF.", "Skład w dokumentacji PIF")]),
   ("Cosmetic Safety Pro", "<em>Bezpłatna</em> analiza Twojej formuły", True, [
     ("Zajmiemy się wszystkim. Wyślij nam swoją formułę do bezpłatnej analizy przez WhatsApp", WA),
     ("albo odwiedź naszą stronę.", SITE)]),
  ]},
 "en-hexyl": {
  "base": "en", "out": "../2026-12-02-hexyl-salicylate-voiced",
  "name": "English", "flag": "⚡", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.95),
  "scenes": [
   ("⚡ Regulatory update · EU &amp; UK", "Selling perfume? <em>Hexyl salicylate</em> now has a legal limit", True, [
     ("Selling perfume in the UK or EU? Hexyl salicylate, a common fragrance ingredient, now has a legal limit.", None)]),
   ("The new limits", "How much is <em>allowed</em>?", False, [
     ("Alcohol-based perfumes can contain at most two percent.", "Perfumes: max 2%"),
     ("Most leave-on products are capped at zero point three percent, rinse-off at zero point five.", "Leave-on 0.3% · rinse-off 0.5%"),
     ("Products for children under three have much lower limits.", "Lower limits for under-3s")]),
   ("Key dates", "When it <em>applies</em>", False, [
     ("In the EU, the limits have applied since the first of May, twenty twenty-six.", "EU: since 1 May 2026"),
     ("In Great Britain, new products must comply since the fifteenth of August,", "GB: new products since 15 Aug 2026"),
     ("and older stock can only be sold until the fourteenth of February, twenty twenty-seven.", "GB older stock: until 14 Feb 2027")]),
   ("Cosmetic Safety Pro", "<em>Free</em> check of your perfume formula", True, [
     ("Not sure your perfume is within the limit? Send us your formula on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},
 "en-shipping": {
  "base": "en", "out": "../2026-12-04-shipping-perfume-dangerous-goods-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.95),
  "scenes": [
   ("Perfume shipping · UK &amp; EU", "Shipping <em>perfume</em> abroad? It's dangerous goods", True, [
     ("Shipping perfume abroad? To couriers and airlines, your perfume counts as dangerous goods.", None)]),
   ("Why", "Perfume is a <em>flammable liquid</em>", False, [
     ("Alcohol-based perfume is classed as U N twelve sixty-six, perfumery products.", "UN1266 · Perfumery products"),
     ("That makes it a class three flammable liquid.", "Class 3 flammable liquid"),
     ("Check the flash point and transport section of your safety data sheet.", "Check your SDS: flash point")]),
   ("Before you ship", "What you <em>need</em>", False, [
     ("International post does not accept flammable liquids like perfume.", "No perfume in international post"),
     ("Use a courier with a dangerous goods service, and get their approval first.", "Courier with a DG service"),
     ("Packages need the right marks, labels and quantity limits, especially by air.", "Marks, labels &amp; quantity limits")]),
   ("Cosmetic Safety Pro", "<em>Free</em> check before you launch", True, [
     ("Selling perfume in the UK or EU? Message us on WhatsApp for a free compliance check,", WA),
     ("or visit our website.", SITE)]),
  ]},
 "ro-labels": {
  "base": "ro", "out": "ro-label-language-rules",
  "name": "Romanian", "flag": "RO", "tts": ("piper", "ro_RO-mihai-medium", 0.84),
  "scenes": [
   ("Etichetare UE", "Eticheta e în <em>limba română</em>?", True, [
     ("Vindeți cosmetice în România? Este eticheta dumneavoastră în limba română?", None)]),
   ("Articolul 19 alineatul 5", "Cine decide <em>limba</em>?", False, [
     ("Regulamentul european al cosmeticelor lasă fiecare stat membru să decidă limba pentru câteva informații de pe etichetă:", None),
     ("conținutul nominal,", "Conținutul nominal"),
     ("data de valabilitate sau perioada după deschidere,", "Data de valabilitate / PAO"),
     ("precauțiile de utilizare", "Precauții de utilizare"),
     ("și funcția produsului.", "Funcția produsului")]),
   ("În România", "Ce trebuie să <em>știți</em>", False, [
     ("În România, aceste informații trebuie să fie în limba română.", "Informații în limba română"),
     ("Lista ingredientelor rămâne cu denumirile INCI, fără traducere.", "Ingrediente INCI: fără traducere"),
     ("Vindeți în mai multe țări? Verificați limba cerută pe fiecare piață.", "O limbă pentru fiecare piață")]),
   ("Cosmetic Safety Pro", "Verificare <em>gratuită</em> a etichetei", True, [
     ("Ne ocupăm noi de tot. Trimiteți-ne eticheta pentru o verificare gratuită pe WhatsApp", WA),
     ("sau vizitați site-ul nostru.", SITE)]),
  ]},
 "en-clp": {
  "base": "en", "out": "../2026-12-05-clp-label-deadline-2030-voiced",
  "name": "English", "flag": "⚡", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.78),
  "scenes": [
   ("⚡ Regulatory update · EU", "Selling <em>candles or diffusers</em>? Your CLP label deadline moved", True, [
     ("Selling candles, reed diffusers or fragrance oils in the EU? Your new C L P label deadline just moved.", None)]),
   ("What changed", "New label format rules: <em>2030</em>", False, [
     ("The twenty twenty-four C L P revision brings new label format rules, like minimum font sizes.", "Reg (EU) 2024/2865: new label format"),
     ("A first delay pushed them to January twenty twenty-eight.", "First delay: 1 Jan 2028"),
     ("Omnibus six, adopted by the Council on nineteen November, moves them to the first of January twenty thirty.", "Omnibus VI: 1 Jan 2030")]),
   ("What it means", "What to <em>do</em> now", False, [
     ("Your current C L P label rules still apply today: pictograms, hazard statements and supplier details.", "Today's CLP label still applies"),
     ("The new law is not yet in the Official Journal, so watch for the final text.", "Watch for the Official Journal"),
     ("Selling in Great Britain? G B C L P is separate and is not changed by this.", "GB CLP is separate")]),
   ("Cosmetic Safety Pro", "<em>Free</em> label check", True, [
     ("Selling candles, diffusers or perfume? Message us on WhatsApp for a free label check,", WA),
     ("or visit our website.", SITE)]),
  ]},
 "en-labelcheck": {
  "base": "en", "out": "../2026-12-06-free-label-check-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("💬 Free label check · UK &amp; EU", "Is your cosmetic label <em>legal</em>? Check these 8 things", True, [
     ("Is your cosmetic label legal in the UK and EU? Check these eight things before you launch.", None)]),
   ("On every label", "The <em>must-haves</em>", False, [
     ("The name and address of your Responsible Person.", "Responsible Person name &amp; address"),
     ("The nominal content, by weight or volume.", "Nominal content (g or ml)"),
     ("A best-before date, or the period after opening symbol.", "Best-before date or PAO"),
     ("And any precautions for use.", "Precautions for use")]),
   ("Also needed", "Don't <em>forget</em>", False, [
     ("A batch number, so the product can be traced.", "Batch number"),
     ("The product's function, unless it's clear from how it looks.", "Function, if not obvious"),
     ("The full ingredient list, using INCI names.", "Ingredient list (INCI)"),
     ("And the country of origin for imported products.", "Country of origin (imports)")]),
   ("Cosmetic Safety Pro", "<em>Free</em> label check", True, [
     ("Not sure your label passes? Send us a photo on WhatsApp for a free label check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-rebrand": {
  "base": "en", "out": "../2026-12-08-rebranding-makes-you-responsible-person-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("White label · UK &amp; EU", "Putting <em>your brand</em> on someone else's product?", True, [
     ("Putting your brand on someone else's cosmetic product? Under UK and EU law, you may now be the Responsible Person.", None)]),
   ("The rule", "When a seller <em>becomes</em> responsible", False, [
     ("A distributor becomes the Responsible Person when it sells a product under its own name or trademark.", "Sold under your name or trademark"),
     ("Or when it changes a product already on the market,", "You change the product or its label"),
     ("in a way that could affect compliance.", "…in a way that could affect compliance")]),
   ("Then you need", "Your own <em>paperwork</em>", False, [
     ("Then the duties are yours: a product information file with a safety report,", "Your PIF + safety report (CPSR)"),
     ("a notification on CPNP for the EU or SCPN for Great Britain,", "CPNP (EU) or SCPN (GB) notification"),
     ("and a label with your name and address as the Responsible Person.", "Your name &amp; address on the label")]),
   ("Cosmetic Safety Pro", "Rebranding? <em>Check first</em>", True, [
     ("Planning a private label or rebrand? Message us on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-omnibus9": {
  "base": "en", "out": "../2026-12-09-omnibus-ix-draft-bans-voiced",
  "name": "English", "flag": "⚡", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.82),
  "scenes": [
   ("⚡ Regulatory update · EU", "Using <em>CBD or BHA</em>? New EU limits are coming", True, [
     ("Using C B D or B H A in your cosmetics? The EU has drafted new limits.", None)]),
   ("The draft: Omnibus IX", "What the EU <em>plans</em>", False, [
     ("A draft called Omnibus nine was notified to the W T O in July twenty twenty-six.", "Draft notified to WTO: July 2026"),
     ("It adds sixteen substances to the banned list, Annex two.", "16 new bans (Annex II)"),
     ("C B D: maximum zero point one nine percent. B H A: maximum zero point zero seven percent, and not in oral care or sprays you inhale.", "CBD max 0.19% · BHA max 0.07%")]),
   ("Timing", "Draft, <em>not law</em> yet", False, [
     ("Eleven bans linked to C M R classification are planned from the first of February twenty twenty-seven.", "CMR-linked bans: planned 1 Feb 2027"),
     ("The others would follow twelve months after entry into force, with twenty-four months to sell old stock.", "Others: +12 months, sell-out +24"),
     ("It is still a draft, and it does not apply in Great Britain.", "Still a draft · EU only, not GB")]),
   ("Cosmetic Safety Pro", "<em>Free</em> formula check", True, [
     ("Not sure if your formula is affected? Message us on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-foodlook": {
  "base": "en", "out": "../2026-12-11-cosmetics-that-look-like-food-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("Product safety · UK &amp; EU", "Bath bomb shaped like a <em>donut</em>?", True, [
     ("Does your bath bomb or soap look like a donut, a cupcake or a sweet? It could be pulled from sale.", None)]),
   ("The rule", "Looks like <em>food</em> = risk", False, [
     ("A cosmetic must be safe, and that includes how it is presented.", "Safety includes presentation"),
     ("If its shape, smell, colour or packaging could make a child think it is food,", "Shape, smell, colour, packaging"),
     ("they may bite it, choke or swallow it. In Great Britain, the Food Imitations Safety Regulations also apply.", "Choking or poisoning risk")]),
   ("Real case · GB 2026", "A donut bath bomb, <em>withdrawn</em>", False, [
     ("In February twenty twenty-six, a donut shaped bath bomb with sugar strands was rated high risk in Great Britain,", "Donut bath bomb: HIGH risk"),
     ("because children could mistake it for food and choke.", "Children could choke"),
     ("It was withdrawn from the market. Your safety assessor should check the look of the product, not only the formula.", "Withdrawn from the market")]),
   ("Cosmetic Safety Pro", "<em>Free</em> design check", True, [
     ("Making novelty soaps or bath bombs? Message us on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},


 "en-eudrsoap": {
  "base": "en", "out": "../2026-12-12-eudr-palm-soap-voiced",
  "name": "English", "flag": "⚡", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("⚡ Regulatory update · EU", "Selling <em>palm oil soap</em> in the EU?", True, [
     ("Selling soap made with palm oil in the EU? Deforestation rules now cover it.", None)]),
   ("New: Reg (EU) 2026/2102", "Soap joins the <em>EUDR</em>", False, [
     ("The EU deforestation regulation now lists soap that contains, or was made using, oil palm.", "Palm-based soap now in scope"),
     ("That covers bar soap, other soaps, and some palm-derived fatty acids.", "Bars, other soaps, fatty acids"),
     ("For these products, the rules apply from the thirtieth of December twenty twenty-seven.", "Applies from 30 Dec 2027")]),
   ("What you will need", "Prove it's <em>deforestation-free</em>", False, [
     ("The business placing it on the EU market must submit a due diligence statement.", "Due diligence statement"),
     ("The palm oil must come from land not deforested after the thirty-first of December twenty twenty, and be produced legally.", "No deforestation after 31 Dec 2020"),
     ("Start asking your suppliers for origin data now.", "Ask suppliers for origin data now")]),
   ("Cosmetic Safety Pro", "<em>Free</em> compliance check", True, [
     ("Making or importing palm oil soap? Message us on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-pifcheck": {
  "base": "en", "out": "../2026-12-13-free-pif-gap-check-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("💬 Free PIF check · UK &amp; EU", "Would your PIF pass an <em>inspection</em> today?", True, [
     ("Would your product information file pass an inspection today? Check these five parts.", None)]),
   ("The law: Article 11", "What your PIF <em>must</em> contain", False, [
     ("A description that clearly links the file to your product.", "Product description"),
     ("Your cosmetic product safety report, the C P S R.", "CPSR (safety report)"),
     ("The manufacturing method, and a good manufacturing practice statement.", "Manufacturing method + GMP"),
     ("Proof of the effects you claim, where needed.", "Proof of claimed effects"),
     ("And data on any animal testing.", "Animal testing data")]),
   ("Gap check", "Where files <em>fall short</em>", False, [
     ("Does your safety report match today's formula and packaging?", "CPSR matches today's formula"),
     ("Is it signed by a qualified safety assessor?", "Signed by a qualified assessor"),
     ("Is the file kept up to date, and kept for ten years after the last batch?", "Updated · kept 10 years")]),
   ("Cosmetic Safety Pro", "<em>Free</em> PIF gap check", True, [
     ("Not sure? Message us on WhatsApp for a free P I F and C P S R gap check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-madeabroad": {
  "base": "en", "out": "../2026-12-15-made-in-pakistan-india-selling-uk-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.85),
  "scenes": [
   ("Made abroad · Selling in the UK", "Made in Pakistan or India? <em>4 steps</em> to sell in the UK", True, [
     ("Made in Pakistan or India, and selling in the UK? Do these four steps before your first sale.", None)]),
   ("Steps 1 and 2", "Who is <em>responsible</em>?", False, [
     ("Step one: a Responsible Person with a real UK address. No P O box, no mail forwarding.", "UK Responsible Person · real UK address"),
     ("If you import the products, you are that person, unless you appoint one in writing.", "Importer = RP, unless appointed in writing"),
     ("Step two: a safety report by a qualified safety assessor, before you sell.", "Safety report by a qualified assessor")]),
   ("Steps 3 and 4", "Before the <em>first sale</em>", False, [
     ("Step three: notify every product to the Office for Product Safety and Standards, through S C P N.", "SCPN notification to OPSS"),
     ("Step four: the label shows the UK Responsible Person's name and address, and the country of origin.", "Label: UK RP address + country of origin"),
     ("And keep a product information file in English, for ten years after the last batch.", "PIF in English · kept 10 years")]),
   ("Cosmetic Safety Pro", "<em>Free</em> UK import check", True, [
     ("Making products abroad? Message us on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-silvernano": {
  "base": "en", "out": "../2026-12-16-uk-nano-silver-cmr-ban-voiced",
  "name": "English", "flag": "⚡", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("⚡ Regulatory update · UK", "Nano <em>silver</em> in your formula? The UK is banning it", True, [
     ("Nano silver in your formula? Great Britain is banning it in cosmetics.", None)]),
   ("New UK law: SI 2026/109", "<em>13</em> more CMR bans", False, [
     ("A new UK law adds thirteen more C M R substances to the banned list.", "13 CMR substances added to Annex II"),
     ("They include silver, in nano and massive forms.", "Includes silver (nano + massive)"),
     ("Others can hide in raw materials, as impurities or residues.", "Some hide in raw materials")]),
   ("The deadlines", "Two dates to <em>save</em>", False, [
     ("From the twenty third of March twenty twenty-seven, no new products with them on the GB market.", "23 Mar 2027: no new placing"),
     ("Products already on the market can be sold until the twenty second of September twenty twenty-seven.", "22 Sep 2027: last day to sell"),
     ("Ask your suppliers now, and update your safety report if you reformulate.", "Check suppliers · update your CPSR")]),
   ("Cosmetic Safety Pro", "<em>Free</em> ingredient check", True, [
     ("Not sure if your formula is affected? Message us on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},


 "en-organic": {
  "base": "en", "out": "../2026-12-18-organic-cosmos-not-legal-compliance-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("Organic brands · UK &amp; EU", "Certified organic? That doesn't make it <em>legal</em> to sell", True, [
     ("Your product is certified organic. Does that mean it is legal to sell in the UK or the EU? No.", None)]),
   ("What COSMOS is", "A <em>private</em> standard", False, [
     ("COSMOS is a private standard, owned by a non-profit association in Belgium.", "Private standard, not law"),
     ("It checks where your ingredients come from, and how they are processed.", "Ingredient origin + processing"),
     ("For the organic label, it also sets minimum organic content.", "Minimum organic content"),
     ("And the standard itself says you must still comply with the cosmetics regulation.", "Says: comply with the law too")]),
   ("What the law still needs", "The certificate <em>doesn't replace</em>", False, [
     ("A Responsible Person, and a safety report signed by a qualified assessor.", "Responsible Person + CPSR"),
     ("A product information file, and notification before you sell.", "PIF + CPNP / SCPN"),
     ("A compliant label, and organic claims backed by evidence.", "Label + evidenced claims")]),
   ("Cosmetic Safety Pro", "<em>Free</em> compliance check", True, [
     ("Selling organic or natural cosmetics? Message us on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-k1oxide": {
  "base": "en", "out": "../2026-12-19-vitamin-k1-oxide-sccs-not-safe-voiced",
  "name": "English", "flag": "⚡", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("⚡ Regulatory update · EU", "Vitamin K1 oxide in your eye cream? EU experts say <em>not safe</em>", True, [
     ("Vitamin K one oxide in your eye cream? The E U's safety experts just said: not safe.", None)]),
   ("SCCS preliminary opinion", "<em>Not safe</em> at up to 1%", False, [
     ("The E U's Scientific Committee on Consumer Safety looked at phytonadione epoxide, vitamin K one oxide.", "Opinion SCCS/1690/26 (Nov 2026)"),
     ("It found it not safe in cosmetics at concentrations up to one percent.", "Not safe at up to 1%"),
     ("The reasons: severe allergic skin reactions, and not enough data to set a safe level.", "Skin allergy · no safe level set")]),
   ("What happens next", "Not a ban <em>yet</em>", False, [
     ("This is a preliminary opinion, open for comments until the eleventh of January twenty twenty-seven.", "Comments until 11 Jan 2027"),
     ("After the final opinion, the Commission can change the annexes and restrict it.", "Then: possible EU restriction"),
     ("Check your eye creams and redness serums now, and review your safety report.", "Check formulas · review your CPSR")]),
   ("Cosmetic Safety Pro", "<em>Free</em> ingredient check", True, [
     ("Using vitamin K one oxide? Message us on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "da-custom": {
  "base": "da", "out": "da-custom-blends-safety-assessment",
  "name": "Danish", "flag": "DK", "tts": ("piper", "da_DK-talesyntese-medium", 0.9),
  "scenes": [
   ("Skræddersyet kosmetik \u00b7 EU", "Blander du efter ordre? Det skal <em>stadig</em> vurderes", True, [
     ("Blander du parfume eller hudpleje efter kundens ønske? Hver blanding skal stadig sikkerhedsvurderes.", None)]),
   ("Reglen", "Hver blanding er <em>kosmetik</em>", False, [
     ("En skræddersyet blanding er et kosmetisk produkt efter EU-reglerne.", "Skræddersyet blanding = kosmetik"),
     ("Sikkerhedsvurderingen skal være klar, før kunden får produktet.", "Sikkerhedsvurdering før salg"),
     ("Den skal dække hver ingrediens i den færdige formel.", "Hver ingrediens i den færdige formel")]),
   ("Sådan gør du", "Planlæg <em>alle</em> kombinationer", False, [
     ("Fastlæg på forhånd, hvilke ingredienser og mængder kunden kan vælge.", "Faste ingredienser og grænser"),
     ("Lad sikkerhedsvurderingen dække alle mulige kombinationer.", "Vurdering af alle kombinationer"),
     ("Og husk ansvarlig person, CPNP-anmeldelse, batchnummer og en fuld etiket.", "Ansvarlig person · CPNP · batchnr. · etiket")]),
   ("Cosmetic Safety Pro", "<em>Gratis</em> tjek af dit koncept", True, [
     ("Laver du skræddersyede produkter? Send os dit koncept til et gratis tjek via WhatsApp,", WA),
     ("eller besøg vores hjemmeside.", SITE)]),
  ]},
 "en-perfumelabel": {
  "base": "en", "out": "../2026-12-20-send-us-your-perfume-label-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("💬 Free perfume label check", "Selling perfume? Your label may be <em>missing</em> something", True, [
     ("Selling perfume in the UK or EU? Your label may be missing something. Here's what we check first.", None)]),
   ("What we check first", "The <em>basics</em>", False, [
     ("The name and address of your Responsible Person, in the UK or EU. Not your factory.", "Responsible Person in UK / EU"),
     ("The nominal content, in millilitres.", "Nominal content in ml"),
     ("And a batch number on every pack.", "Batch number on every pack")]),
   ("The perfume trap", "Fragrance <em>allergens</em>", False, [
     ("Your fragrance goes in the ingredient list as parfum.", "Fragrance = \u201cparfum\u201d"),
     ("In the E U, allergens above zero point zero zero one percent in leave-on products must be named one by one.", "Allergens &gt; 0.001% named (leave-on)"),
     ("Since the thirty-first of July twenty twenty-six, new stock must follow the longer E U list, with fifty-six more allergens.", "EU: 56 more allergens since 31 Jul 2026")]),
   ("Cosmetic Safety Pro", "<em>Free</em> perfume label check", True, [
     ("Send us a photo of your perfume label on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-edpedt": {
  "base": "en", "out": "../2026-12-22-edp-edt-not-legal-categories-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.84),
  "scenes": [
   ("Perfume brands \u00b7 UK &amp; EU", "EDP or EDT? The law <em>doesn't</em> define them", True, [
     ("E D P or E D T? The cosmetics law doesn't define either. Here's what your safety report needs instead.", None)]),
   ("The names", "Marketing <em>terms</em>, not law", False, [
     ("Eau de parfum, eau de toilette and parfum have no legal definition in the U K or E U cosmetics rules.", "No legal definition"),
     ("There is no legal percentage for each name, and brands use different ranges.", "No legal % \u00b7 ranges vary"),
     ("So two products called eau de parfum can have very different strengths.", "Same name \u2260 same strength")]),
   ("What your CPSR needs", "The <em>real</em> percentage", False, [
     ("Your safety assessor needs the exact formula, including the percentage of fragrance oil.", "Exact % of fragrance oil"),
     ("IFRA limits are set as the maximum level in the finished product, so your dose decides if you comply.", "IFRA limits = level in the finished product"),
     ("And fragrance allergens above zero point zero zero one percent in the finished perfume must be named on the label.", "Allergens &gt; 0.001% named on label")]),
   ("Cosmetic Safety Pro", "<em>Free</em> perfume formula check", True, [
     ("Launching a perfume? Message us on WhatsApp for a free check,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-mpsreport": {
  "base": "en", "out": "../2026-12-23-uk-mps-beauty-regulation-gaps-voiced",
  "name": "English", "flag": "⚡", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.8),
  "scenes": [
   ("⚡ Regulatory update · UK", "Selling beauty in the UK? MPs say the rules have <em>gaps</em>", True, [
     ("Selling beauty products in the U K? M Ps say the rules have gaps. Here's what could change.", None)]),
   ("Commons committee report", "4 Nov 2026: <em>what MPs found</em>", False, [
     ("In November, the Commons Science and Technology Committee reported on hair and beauty products.", "Report published 4 Nov 2026"),
     ("The committee heard that ballpoint pens are more regulated than some beauty products.", "“Ballpoint pens are more regulated”"),
     ("The Government has two months to respond. No law has changed yet.", "Government reply due · law unchanged")]),
   ("What MPs want", "Possible <em>changes</em>", False, [
     ("Bring injectable and inhalable beauty products, like fat dissolvers and tanning nasal sprays, into U K cosmetics law.", "Injectables &amp; inhalables into UK cosmetics law"),
     ("Bring online marketplace safety duties into force within twelve months.", "Marketplace duties within 12 months"),
     ("And create one single route to report harm.", "One route to report harm")]),
   ("Your duties today", "Same rules <em>right now</em>", True, [
     ("Today your duties stay the same: a U K Responsible Person, a safety report, a product file and S C P N notification. Want a free check? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-filters": {
  "base": "en", "out": "../2026-12-24-filters-before-after-photos-asa-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.9),
  "scenes": [
   ("Beauty ads \u00b7 UK", "Filter on your beauty ad? It can be <em>misleading</em>", True, [
     ("Using a beauty filter on your product video? In the U K, that ad can be ruled misleading.", None)]),
   ("ASA rulings", "Filters <em>exaggerate</em> results", False, [
     ("The A S A ruled against two tanning ads on Instagram, because filters made the skin look darker.", "2 tan ads ruled misleading"),
     ("Its advice: don't use filters on photos or videos that show what the product does.", "No filter on the result you promise"),
     ("The brand must prove the ad is not misleading, so agree this with your influencers.", "Put it in influencer contracts")]),
   ("Before &amp; after photos", "They must be <em>genuine</em>", False, [
     ("Keep signed and dated proof that before and after photos are real and not manipulated.", "Signed, dated proof they're real"),
     ("Don't retouch anything linked to how the product works, like lashes in a mascara ad.", "No retouching of the result"),
     ("And a small disclaimer does not fix a misleading image.", "A disclaimer won't fix it")]),
   ("Your claims", "Show results <em>honestly</em>", True, [
     ("Cosmetic claims must be truthful and backed by evidence. Want a free check of your ads and claims? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-12rules": {
  "base": "en", "out": "../2026-12-25-12-quick-cosmetic-rules-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.78),
  "scenes": [
   ("12 rules \u00b7 UK &amp; EU", "Selling cosmetics in 2027? <em>12 rules</em> in 40 seconds", True, [
     ("Selling cosmetics in the U K or E U? Twelve quick rules.", None)]),
   ("Rules 1\u20134", "Before you <em>sell</em>", False, [
     ("One. Perfume, soap and beard oil are cosmetics.", "Perfume, soap, beard oil = cosmetics"),
     ("Two. A safety report before sale.", "Safety report (CPSR) before sale"),
     ("Three. A U K or E U Responsible Person.", "UK/EU Responsible Person"),
     ("Four. Notify on C P N P or S C P N.", "Notify: CPNP (EU) \u00b7 SCPN (GB)")]),
   ("Rules 5\u20138", "On your <em>label</em>", False, [
     ("Five. A batch number on every pack.", "Batch number on every pack"),
     ("Six. Ingredients, even on testers.", "Ingredients, even on testers"),
     ("Seven. Name allergens above zero point zero zero one percent in leave-on.", "Allergens &gt;0.001% leave-on"),
     ("Eight. Key details in the local language.", "Local language where you sell")]),
   ("Rules 9\u201312", "Stay <em>compliant</em>", False, [
     ("Nine. Keep the P I F ten years.", "Keep the PIF 10 years"),
     ("Ten. Captions count as claims.", "Captions = product claims"),
     ("Eleven. Your brand, your responsibility.", "Your brand = your responsibility"),
     ("Twelve. New formula? Update everything.", "New formula = update everything")]),
   ("Free check", "Ready for <em>2027</em>?", True, [
     ("Free check before your launch? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

 "en-henna": {
  "base": "en", "out": "../2026-12-26-black-henna-ppd-not-allowed-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.78),
  "scenes": [
   ("Henna &amp; mehndi \u00b7 UK &amp; EU", "Selling \u201cblack henna\u201d? It can be <em>illegal</em>", True, [
     ("Selling black henna or mehndi cones in the U K or E U? Check for P P D first.", None)]),
   ("What is black henna?", "Often it\u2019s <em>not henna</em>", False, [
     ("Most black henna is not henna at all. It contains P P D, a chemical used in hair dyes.", "PPD = a hair dye chemical"),
     ("Real henna stains the skin orange to brown, not black.", "Real henna = orange-brown"),
     ("P P D on skin can cause blisters, burns, scars and a lifelong allergy.", "Blisters, burns, lifelong allergy")]),
   ("The rule", "PPD is <em>not for skin</em>", False, [
     ("Under the cosmetics rules, P P D is allowed only in oxidative hair dyes and professional eyelash tints.", "Only hair dye &amp; pro lash tint"),
     ("Using it on skin, like temporary tattoos, is illegal in the U K and E U.", "On skin = illegal (UK &amp; EU)"),
     ("Hair dyes with P P D must even warn that black henna tattoos may increase your risk of allergy.", "Hair dye warning names black henna")]),
   ("Henna cones", "Sell henna <em>safely</em>", True, [
     ("Henna for skin is a cosmetic: check every ingredient and get a safety report before you sell. Want a free check? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

"en-tattoo": {
  "base": "en", "out": "../2026-12-27-tattoo-pmu-inks-not-cosmetics-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.78),
  "scenes": [
   ("Tattoo &amp; PMU inks \u00b7 EU", "Selling tattoo or PMU ink? It\u2019s <em>not</em> a cosmetic", True, [
     ("Selling tattoo ink or permanent make-up pigments in the E U? Different rules apply.", None)]),
   ("Which law?", "Not the <em>cosmetics</em> rules", False, [
     ("Tattoo and P M U inks are not cosmetics. In the E U they fall under the chemicals law, REACH.", "Chemicals law: REACH"),
     ("The rule is Annex seventeen, entry seventy-five, from Regulation 2020 slash 2081.", "Annex XVII entry 75 \u00b7 Reg (EU) 2020/2081"),
     ("It has applied since 4 January 2022, and to Pigment Blue fifteen three and Pigment Green seven since 4 January 2023.", "Since 4 Jan 2022 \u00b7 Blue 15:3 &amp; Green 7: 2023")]),
   ("The label", "Every ink must <em>say</em>", False, [
     ("Mixture for use in tattoos or permanent make-up.", "\u201cMixture for use in tattoos or permanent make-up\u201d"),
     ("A batch number, and the ingredient list in descending order.", "Batch number + ingredient list"),
     ("Plus safety instructions, in the language of each country where you sell. Ink without the statement must not be used.", "Safety instructions, local language")]),
   ("PMU &amp; tattoo brands", "Get your ink <em>checked</em>", True, [
     ("Great Britain has separate rules, so check both markets. Want a free check? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

"en-perfumemistakes": {
  "base": "en", "out": "../2026-12-28-3-perfume-compliance-mistakes-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.8),
  "scenes": [
   ("Perfume brands \u00b7 UK &amp; EU", "Selling perfume? Avoid these 3 <em>mistakes</em>", True, [
     ("Selling perfume in the UK or E U? Here are three mistakes perfume brands make.", None)]),
   ("Mistake 1", "New oil, old <em>paperwork</em>", False, [
     ("One: your supplier changed the fragrance oil, and you kept selling with the old safety report.", "Supplier changed the oil? New formula"),
     ("A new oil needs its own IFRA certificate and allergen data for your safety assessor.", "New IFRA certificate + allergen data"),
     ("Update the safety report, and update your notification without delay.", "Update CPSR + CPNP/SCPN \u00b7 Art 13(7)")]),
   ("Mistakes 2 &amp; 3", "Claims and <em>decants</em>", False, [
     ("Two: mood claims. Calms anxiety is a medicinal claim, and every claim needs evidence.", "\u201cCalms anxiety\u201d = medicinal claim \u00b7 claims need evidence"),
     ("Three: selling decants in your own vials. Repacking and relabelling can make you the Responsible Person.", "Own vials &amp; label? You may be the RP \u00b7 Art 4(6)"),
     ("Then you need your own label, safety report and notification.", "Own label, CPSR &amp; notification")]),
   ("Perfume brands", "Get a free <em>check</em>", True, [
     ("Not sure your perfume is covered? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

"en-glyoxylic": {
  "base": "en", "out": "../2026-12-29-glyoxylic-acid-hair-straighteners-sccs-voiced",
  "name": "English", "flag": "\u26a1", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.82),
  "scenes": [
   ("\u26a1 Regulatory update \u00b7 EU", "Selling hair <em>straighteners</em>? EU experts just said: not safe", True, [
     ("Selling keratin or acid hair straighteners in the E U? E U safety experts just said one key ingredient is not safe.", None)]),
   ("SCCS \u00b7 16 Dec 2026", "Glyoxylic acid: <em>not safe</em> in straighteners", False, [
     ("On the sixteenth of December, the S C C S published a preliminary opinion on glyoxylic acid.", "SCCS/1691/26 \u00b7 preliminary opinion"),
     ("Its conclusion: use in hair straightening products is not safe.", "\u201cNot safe\u201d in hair-straightening products"),
     ("The concern is acute kidney injury. More data are needed to rule out the link.", "Concern: acute kidney injury")]),
   ("What it means", "Not law <em>yet</em>, but act now", False, [
     ("This is a preliminary opinion, not a ban yet. Comments are open until the twenty second of February twenty twenty seven.", "Comments until 22 Feb 2027 \u00b7 not a ban yet"),
     ("S C C S opinions usually lead to changes in the cosmetics annexes.", "Opinions feed EU annex changes"),
     ("Check your formulas, ask your safety assessor, and plan a reformulation.", "Check formulas \u00b7 talk to your assessor")]),
   ("Hair brands", "Get a free <em>formula check</em>", True, [
     ("Sell hair straighteners? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

"en-resolution": {
  "base": "en", "out": "../2026-12-30-2027-compliance-resolution-3-things-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.85),
  "scenes": [
   ("New year \u00b7 UK & EU", "Selling cosmetics in 2027? Make <em>3 resolutions</em>", True, [
     ("Selling cosmetics or perfume in twenty twenty seven? Make these three compliance resolutions now.", None)]),
   ("Resolution 1", "Match your <em>safety report</em> to today\u2019s product", False, [
     ("One. Changed a supplier, a fragrance oil or the packaging this year? Your safety report must match the product you sell today.", "Safety report = current formula + packaging"),
     ("And update your C P N P or S C P N notification without delay.", "Update CPNP / SCPN without delay")]),
   ("Resolutions 2 & 3", "Fresh <em>supplier papers</em> + a label check", False, [
     ("Two. Ask suppliers for current IFRA certificates, allergen data and safety data sheets.", "Current IFRA certificates + allergen data"),
     ("Three. Re check every label and every claim, including your social media captions.", "Labels + captions count as claims"),
     ("And keep your product information file ready for the authorities.", "PIF ready for inspection, kept 10 years")]),
   ("Start 2027 right", "Get a free <em>compliance check</em>", True, [
     ("Want a second pair of eyes? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

"en-sagcs": {
  "base": "en", "out": "../2026-12-31-uk-sagcs-benzyl-salicylate-allergens-voiced",
  "name": "English", "flag": "\u26a1", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.85),
  "scenes": [
   ("\u26a1 Regulatory update \u00b7 UK", "Selling perfume in the <em>UK</em>? 2 new expert opinions", True, [
     ("Selling perfume or fragranced cosmetics in Great Britain? U K safety experts just published two opinions you need to know.", None)]),
   ("SAG-CS \u00b7 Dec 2026", "Benzyl salicylate: safe <em>limits</em> set", False, [
     ("First, the U K Scientific Advisory Group on Chemical Safety published its final opinion on benzyl salicylate.", "SAG-CS final Opinion 29"),
     ("It is considered safe up to four percent in hydroalcoholic fragrances,", "Fragrances: up to 4%"),
     ("zero point seven percent in leave on body products, and zero point two percent in face make up.", "Leave-on body 0.7% \u00b7 face make-up 0.2%")]),
   ("Fragrance allergens \u00b7 GB", "56 more allergens on <em>UK</em> labels?", False, [
     ("Second, the experts recommend the same allergen labelling as the E U: fifty six more fragrance allergens.", "Recommended: the EU\u2019s 56 extra allergens"),
     ("Today, Great Britain still uses the list of twenty six.", "GB law today: 26 allergens"),
     ("These are expert opinions, not law yet. Check your fragrance oils and labels now.", "Advice, not law yet \u00b7 check oils + labels")]),
   ("Perfume brands", "Get a free <em>label check</em>", True, [
     ("Selling perfume in the U K? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

"en-omnibus6": {
  "base": "en", "out": "../2027-01-01-omnibus-vi-now-law-cmr-grace-periods-voiced",
  "name": "English", "flag": "\u26a1", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.74),
  "scenes": [
   ("\u26a1 Regulatory update \u00b7 EU", "Selling in the <em>EU</em>? Omnibus VI is now law", True, [
     ("Selling cosmetics in the E U? Omnibus six is now law. Regulation twenty twenty six, twenty six fifty five, was published on the twenty ninth of December.", None)]),
   ("Reg (EU) 2026/2655", "CMR ban stays, new <em>grace periods</em>", False, [
     ("The ban on C M R substances stays. What changes is how long you get to sell old stock.", "CMR ban kept \u00b7 in force 20 days after publication"),
     ("No exemption requested: six months to stop placing on the market, twelve months to withdraw.", "No exemption: 6 months / 12 months"),
     ("Exemption refused for safety: three and nine months. Refused because a safe alternative exists: two and three years.", "Unsafe: 3 / 9 months \u00b7 alternative: 24 / 36 months")]),
   ("Also changing", "Nano + <em>online</em> shops", False, [
     ("Nanomaterial notification must be made before the product is placed on the market.", "Nano notification before placing"),
     ("And online sales must show key label information, such as the ingredient list and precautions, clearly.", "Online: ingredients + precautions shown clearly"),
     ("This is E U law, not Great Britain. Check your formulas against the C M R lists now.", "EU only, not GB \u00b7 check formulas now")]),
   ("EU brands", "Get a free <em>CMR check</em>", True, [
     ("Not sure if your formula is affected? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

"en-ifracat": {
  "base": "en", "out": "../2027-01-02-same-perfume-oil-different-ifra-limits-voiced",
  "name": "English", "flag": "EN", "tts": ("piper", "en_GB-jenny_dioco-medium", 0.85),
  "scenes": [
   ("Perfume &amp; fragrance \u00b7 UK &amp; EU", "Same fragrance oil in a <em>lotion</em>? Different limit", True, [
     ("Using your perfume oil in a body lotion, a soap or a candle? The safe limit is not the same.", None)]),
   ("IFRA product categories", "Every product has its own <em>category</em>", False, [
     ("IFRA sorts products into categories. Category four is fine fragrance.", "Cat. 4: fine fragrance"),
     ("Category five A is body lotion. Category nine is rinse-off, like soap and shower gel.", "Cat. 5A: body lotion \u00b7 Cat. 9: soap, shower gel"),
     ("And category twelve is products not meant for skin contact, like candles.", "Cat. 12: candles, air fresheners")]),
   ("One supplier example", "Same oil, very <em>different</em> maximum", False, [
     ("In one supplier's example, the same oil was allowed at one hundred percent in a candle,", "Candle: 100%"),
     ("about fourteen percent in soap, but under two percent in body lotion.", "Soap: 14.01% \u00b7 body lotion: 1.83%"),
     ("So check the I F R A certificate for every product type, and make sure your safety report uses the real percentage.", "Check the certificate per product type")]),
   ("Perfume brands", "Get a free <em>IFRA check</em>", True, [
     ("Adding new products to your fragrance range? Message us on WhatsApp,", WA),
     ("or visit our website.", SITE)]),
  ]},

}
