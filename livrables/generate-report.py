from pathlib import Path
import textwrap
import zlib
from PIL import Image

OUT = Path(__file__).resolve().with_name('TP_SOAP_CXF_Alami_Merrouni_Othmane.pdf')
W,H=595,842
pages=[]
page_sizes=[]
page_images={}
content=[]
y=790

def pdftext(s):
    return '<'+s.encode('cp1252','replace').hex().upper()+'>'
def line(s, font='F1', size=10, color=(.12,.18,.25), x=58):
    global y,content
    r,g,b=color
    content.append(f'{r:.3f} {g:.3f} {b:.3f} rg BT /{font} {size} Tf 1 0 0 1 {x} {y:.1f} Tm {pdftext(s)} Tj ET')
    y-=size*1.45

def newpage():
    global content,y
    pages.append('\n'.join(content));page_sizes.append((W,H));content=[];y=790

def screenshot_page(filename, title, caption):
    global W,H,y
    W,H=842,595
    y=550
    line(title,'F2',18,(.10,.20,.34),48)
    line(caption,'F1',11,(.13,.16,.20),48)
    path=OUT.parent/'screenshots'/filename
    with Image.open(path) as source:
        rgb=source.convert('RGB')
        iw,ih=rgb.size
        page_images[len(pages)]=(iw,ih,zlib.compress(rgb.tobytes()))
    dw=746
    dh=dw*ih/iw
    content.append(f'q {dw} 0 0 {dh:.3f} 48 65 cm /Screenshot Do Q')
    newpage()
    W,H=595,842

def heading(s, level=1):
    global y
    if y<90:newpage()
    y-=12
    line(s,'F2',16 if level==1 else 12,(.10,.20,.34))
    y-=2

def para(s):
    global y
    wrapped=textwrap.wrap(s,width=98,break_long_words=False,break_on_hyphens=False)
    for w in wrapped:
        if y<68:newpage()
        line(w,'F1',10,(.13,.16,.20))
    y-=5

def bullet(s):
    para('• '+s)

def code(s):
    global y
    if y<68:newpage()
    line(s,'F3',9,(.20,.24,.28),70)

# cover
for _ in range(4): y-=24
line('EMSI Marrakech','F2',22,(.10,.20,.34),205)
y-=4
line('Filière : IIR  |  Niveau : 5ème année du cycle ingénieur','F1',11,(.22,.28,.35),105)
y-=25
line('Module : Architecture Microservices','F1',13,(.20,.27,.35),170)
y-=45
line('SERVICE SOAP AVEC APACHE CXF,','F2',22,(.10,.20,.34),105)
line('JAXB ET WS-SECURITY','F2',22,(.10,.20,.34),160)
y-=45
line('Réalisé par','F1',12,(.25,.30,.38),250)
line('Alami-Merrouni Othmane','F2',17,(.10,.20,.34),170)
y-=85
line('Année universitaire 2026-2027','F1',12,(.25,.30,.38),200)
line('Compte rendu du TP','F1',10,(.45,.48,.52),230)
newpage()

heading('1. Objectif et environnement')
para('Ce TP réalise un service SOAP Java avec Apache CXF, un contrat JAX-WS, la sérialisation JAXB et une validation WS-Security par UsernameToken. Le service expose uniquement SayHello et FindPerson.')
para('Java installé : 21.0.13 (le projet cible Java 17 avec maven-compiler-plugin 3.11.0). Maven : 3.9.11. Apache CXF : 4.0.3. Jakarta XML Bind API : 4.0.1. JAXB Runtime : 4.0.3.')
para('Le squelette Maven initial a été remplacé par com.acme.cxf:soap-cxf-service. Le dépôt Maven local a été placé dans le projet pour éviter un refus d’écriture dans le cache Maven global de l’environnement.')
heading('2. Projet Maven et compilation')
para('Dépendances : cxf-rt-frontend-jaxws, cxf-rt-transports-http, cxf-rt-transports-http-jetty, jakarta.xml.bind-api, jaxb-runtime et cxf-rt-ws-security. Le build final « mvn -Dmaven.repo.local=.m2/repository -q clean package » s’est terminé avec le code retour 0.')
para('Les anciens fichiers d’exemple et tests JUnit du squelette initial ont été retirés car ils n’appartenaient pas au TP.')
heading('3. Modèle JAXB et contrat JAX-WS')
para('Person est annotée @XmlRootElement(name="Person") et expose id, name et age. L’interface HelloService déclare deux seules opérations : SayHello(name) et FindPerson(id). JAXB convertit le modèle Java en XML; JAX-WS fournit les annotations et interfaces du contrat SOAP.')
code('@XmlRootElement(name="Person")')
code('private String id; private String name; private int age;')
code('String sayHello(String name); Person findPersonById(String id);')
heading('4. Implémentation et publication')
para('HelloServiceImpl conserve la logique demandée : « Bonjour, » suivi du nom, ou « inconnu » si le nom est nul; la recherche retourne l’identifiant reçu, Ada Lovelace et l’âge 36. Server publie le service avec Jetty via JaxWsServerFactoryBean.')
code('return "Bonjour, " + (name == null ? "inconnu" : name);')
code('return new Person(id, "Ada Lovelace", 36);')
code('factory.setAddress("http://localhost:8080/services/hello");')
heading('5. WSDL généré')
para('Le WSDL réel a retourné HTTP 200 et a été enregistré dans livrables/requests/hello.wsdl.xml. WSDL (Web Services Description Language) est une description XML du contrat, des messages, du protocole et de l’adresse d’un service web.')
bullet('types : schéma XSD, dont le type person et ses champs id, name, age.')
bullet('message : messages d’entrée et de sortie de chaque opération.')
bullet('portType : opérations FindPerson et SayHello.')
bullet('binding : liaison SOAP document/literal sur HTTP.')
bullet('service : port et adresse réseau publiés.')
para('CXF est le framework Java qui publie et consomme des services web. Les extraits du WSDL et les données d’échange sont conservés dans le dossier requests.')
newpage()

heading('6. Essais SOAP et client Java')
para('Les requêtes SOAP ont été envoyées par HTTP au serveur Jetty réellement démarré. Les fichiers de requête, les réponses et les en-têtes sont fournis dans livrables/requests/.')
line('FindPerson(P-001) : HTTP 200; P-001, Ada Lovelace, 36; aucune Fault.','F1',10)
line('SayHello(Karim) : HTTP 200; « Bonjour, Karim »; aucune Fault.','F1',10)
line('Client Java : « Bonjour, ClientJava » puis « Ada Lovelace ».','F1',10)
y-=8
para('Le client consomme le WSDL et obtient un proxy JAX-WS typé HelloService. Après installation de SoapUI 5.10.1, les deux opérations ont aussi été testées manuellement sur http://localhost:8080/services/hello. SayHello(Karim) retourne « Bonjour, Karim ». FindPerson(5) retourne l’identifiant 5, Ada Lovelace et l’âge 36. Les deux réponses ne contiennent aucune SOAP Fault.')
para('Les deux captures suivantes concernent uniquement le service non sécurisé. Elles montrent les requêtes XML et les réponses obtenues dans SoapUI. Le test FindPerson utilise ici 5, tandis que le premier essai HTTP conservé utilise P-001.')
newpage()
screenshot_page('sayhello-soapui.webp', 'Test SoapUI : SayHello', 'Service non sécurisé - nom : Karim - réponse : Bonjour, Karim.')
screenshot_page('findperson-soapui.webp', 'Test SoapUI : FindPerson', 'Service non sécurisé - identifiant : 5 - réponse : Ada Lovelace, 36 ans.')
heading('7. UDDI')
para('UDDI (Universal Description, Discovery and Integration) est un registre de description et de découverte de services web. Son principe historique est publier une description, trouver un service dans le registre, puis lier le client au service trouvé. Il a participé aux architectures SOA; aucun registre n’a été installé pour ce TP.')
heading('8. Sécurité WS-Security')
para('WS-Security désigne des extensions de sécurité appliquées aux messages SOAP. Le serveur sécurisé ajoute WSS4JInInterceptor configuré pour UsernameToken et PasswordText. Le callback associe student au mot de passe secret123.')
code('action = UsernameToken; passwordType = PasswordText;')
code('Callback: student -> secret123 (WSPasswordCallback)')
line('Sans UsernameToken : HTTP 500 et SOAP Fault SecurityError.','F1',10)
line('UsernameToken valide : HTTP 200 et réponse « Bonjour, Karim ».','F1',10)
para('Le test est local et pédagogique. Le flux reste en HTTP et utilise PasswordText, conformément au sujet. Aucun digest, HTTPS, chiffrement ou signature n’a été ajouté.')
heading('9. Dépannage, captures et limites')
para('Le port TCP 8080 était déjà occupé par le processus local ApplicationWebServer; son chemin répondait 404 pour le WSDL du TP. Pour exécuter réellement les deux services, les adresses ont été changées temporairement vers 8081, puis les sources finales ont été rétablies sur le port 8080 demandé. Les réponses enregistrées correspondent aux essais sur 8081.')
para('Les tests manuels SoapUI ont ensuite confirmé le fonctionnement du service non sécurisé sur le port 8080. Les deux captures authentiques sont conservées dans livrables/screenshots/. Les essais WS-Security présentés ici restent ceux réalisés par HTTP; les captures fournies concernent SayHello et FindPerson sans sécurité.')
heading('10. Conclusion')
para('Le projet compile; les opérations SOAP, le client Java et la validation UsernameToken ont été exécutés avec les résultats attendus. Le WSDL décrit le contrat et le modèle JAXB. Les deux tests manuels SoapUI du service non sécurisé ont réussi sur le port 8080 et leurs captures sont intégrées à ce compte rendu.')
newpage()

# Build a small standards-compliant PDF with built-in WinAnsi fonts.
objs=[]
def add(obj): objs.append(obj); return len(objs)
font1=add(b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>')
font2=add(b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>')
font3=add(b'<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>')
pages_id=add(b'')
page_ids=[]
for i,c in enumerate(pages,1):
    pw,ph=page_sizes[i-1]
    image_resource=''
    if i-1 in page_images:
        iw,ih,image_data=page_images[i-1]
        image_id=add(f'<< /Type /XObject /Subtype /Image /Width {iw} /Height {ih} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /FlateDecode /Length {len(image_data)} >>\nstream\n'.encode()+image_data+b'\nendstream')
        image_resource=f'/XObject << /Screenshot {image_id} 0 R >>'
    # footer and simple top rule
    c += f'\n0.10 0.20 0.34 RG 0.7 w 58 38 m {pw-58} 38 l S'
    c += f'\n0.35 0.38 0.42 rg BT /F1 8 Tf 1 0 0 1 58 25 Tm {pdftext("TP SOAP CXF - EMSI Marrakech")} Tj ET'
    c += f'\n0.35 0.38 0.42 rg BT /F1 8 Tf 1 0 0 1 {pw-75} 25 Tm {pdftext(str(i))} Tj ET'
    stream=c.encode('ascii')
    cont_id=add(b'<< /Length '+str(len(stream)).encode()+b' >>\nstream\n'+stream+b'\nendstream')
    page_id=add(f'<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 {pw} {ph}] /Resources << /Font << /F1 {font1} 0 R /F2 {font2} 0 R /F3 {font3} 0 R >> {image_resource} >> /Contents {cont_id} 0 R >>'.encode())
    page_ids.append(page_id)
objs[pages_id-1]=f'<< /Type /Pages /Kids [{" ".join(f"{n} 0 R" for n in page_ids)}] /Count {len(page_ids)} >>'.encode()
catalog_id=add(f'<< /Type /Catalog /Pages {pages_id} 0 R >>'.encode())
pdf=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n')
offsets=[0]
for i,o in enumerate(objs,1):
    offsets.append(len(pdf)); pdf.extend(f'{i} 0 obj\n'.encode());pdf.extend(o);pdf.extend(b'\nendobj\n')
xref=len(pdf);pdf.extend(f'xref\n0 {len(objs)+1}\n'.encode());pdf.extend(b'0000000000 65535 f \n')
for off in offsets[1:]:pdf.extend(f'{off:010d} 00000 n \n'.encode())
pdf.extend(f'trailer\n<< /Size {len(objs)+1} /Root {catalog_id} 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode())
OUT.write_bytes(pdf)
print(f'Created {OUT.resolve()} ({len(pages)} pages, {len(pdf)} bytes)')
