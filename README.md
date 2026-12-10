# TP — Service SOAP avec Apache CXF, JAXB et WS-Security

Dans ce TP, j'ai créé un service SOAP avec deux opérations : `SayHello` pour afficher une salutation et `FindPerson` pour retourner une personne. J'ai aussi ajouté une authentification avec WS-Security.

## Technologies utilisées

- Java 17
- Maven
- Apache CXF 4.0.3 et Jetty embarqué
- JAX-WS et JAXB
- WS-Security (UsernameToken)
- SoapUI

## Compilation et lancement

Pour compiler le projet :

```bash
mvn clean package
```

Pour lancer le service non sécurisé :

```bash
mvn exec:java "-Dexec.mainClass=com.acme.cxf.Server"
```

Dans un autre terminal, pour lancer le client Java :

```bash
mvn exec:java "-Dexec.mainClass=com.acme.cxf.client.ClientDemo"
```

Après avoir arrêté le premier serveur, pour lancer le service sécurisé :

```bash
mvn exec:java "-Dexec.mainClass=com.acme.cxf.SecureServer"
```

## URL des WSDL

- Service non sécurisé : http://localhost:8080/services/hello?wsdl
- Service sécurisé : http://localhost:8080/services/hello-secure?wsdl

## Tests réalisés avec SoapUI

J'ai importé le WSDL dans SoapUI et testé les deux opérations. Les deux captures ci-dessous concernent le service non sécurisé.

### Test de l'opération SayHello

Avec le nom `Karim`, j'ai obtenu la réponse `Bonjour, Karim`.

![Test SayHello](livrables/screenshots/sayhello-soapui.webp)

### Test de l'opération FindPerson

Avec l'identifiant `5`, j'ai obtenu une personne avec l'identifiant `5`, le nom `Ada Lovelace` et l'âge `36`. Les deux réponses ne contiennent aucune SOAP Fault.

![Test FindPerson](livrables/screenshots/findperson-soapui.webp)

Réalisé par : Alami-Merrouni Othmane
