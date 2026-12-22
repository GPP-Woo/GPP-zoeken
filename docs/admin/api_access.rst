.. _admin_api_access:

API-toegang
===========

Onder het menu-item "API-toegang" en op het dashboard onder het kopje "API-toegang"
beheer je "Applicatie-API-Keys".

Door hierop te klikken wordt het desbetreffende beheerscherm geopend.

Applicatie-API-Keys
-------------------

Toelichting
~~~~~~~~~~~

Het GPP-Zoeken biedt een API aan voor andere applicaties (zoals de GPP-publicatiebank en het GPP-burgerportaal) om
te koppelen. Hiermee kunnen o.a. publicaties en documenten aangeboden worden ter indexering.
Ook kunnen hier op basis van een zoekvraag relevante zoekresultaten worden opgehaald.
Dergelijke APIs dienen beveiligd te worden zodat enkel bedoelde applicaties toegang hebben, ook als
het openbare publicaties betreft.

In het GPP-Zoeken kan je applicaties registreren met een toegangssleutel zodat je
de API-toegang kan controleren.

.. tip:: Behandel de toegangssleutels als wachtwoorden - je hebt enkel deze sleutel
   nodig om toegang te krijgen tot de API.

Beheerscherm
~~~~~~~~~~~~

In het beheerscherm van de applicatie-API-keys zie je een lijst van applicaties die
toegang hebben. De contactgegevens (indien bekend) worden afgebeeld.

De API-key zelf wordt nergens getoond. GPP-Zoeken bewaart alleen een hash van de
sleutel en kan hem daarom niet meer laten zien. Vul daarom altijd de
contactgegevens in: zonder die gegevens zie je alleen wanneer een API-key is aangemaakt.

Op het beheerscherm zijn de volgende acties mogelijk:

* Rechtboven zit een knop **applicatie-api-key toevoegen** waarmee je een (nieuwe)
  applicatie toegang kan geven. Na het opslaan zie je de API-key één keer: klik op
  **API key:** om hem uit te klappen. Stel deze meteen in bij de applicatie die wenst te
  koppelen met het GPP-Zoeken. Ben je de sleutel kwijt, maak dan een nieuwe
  applicatie-API-key aan en verwijder de oude.
* Er is een bulk-actie om API-sleutels te verwijderen. Hiermee wordt onmiddellijk de
  toegang ingetrokken.

**API-key bewerken**

Wanneer je een applicatie aanklikt, dan opent een scherm met nadere details. Hier zie je:

* **Alle gegevens**. Deze lichten we hieronder toe.
* Rechtsboven een knop **Geschiedenis**. Deze toont de beheer-handelingen die vanuit de
  beheerinterface zijn uitgevoerd op de *applicatie-API-key*.
* Linksonder de mogelijkheid om de wijzigingen op te slaan.
* Rechtsonder de mogelijkheid om de applicatie-API-key te **verwijderen**. Hiermee wordt
  onmiddellijk de toegang ingetrokken.

De volgende gegevens zijn beschikbaar. Op het scherm worden verplichte
velden **dikgedrukt** weergegeven.

* ``Rechten``. Een applicatie kan lees- en/of schrijfrechten hebben. Met leesrechten
  kunnen enkel gegevens opgevraagd worden, met schrijfrechten kunnen ze ook bijgewerkt
  worden en nieuwe gegevens aangemaakt worden. De GPP-publicatiebank heeft beide nodig, het
  GPP-burgerportaal heeft enkel leesrechten nodig.
* ``Contactpersoon``. Naam van de contactpersoon voor de applicatie die koppelt met
  GPP-Publicatiebank.
* ``E-mail``. E-mailadres van de contactpersoon.
* ``Telefoonnummer``. Telefoonnummer van de contactpersoon.

Wat te doen als een API-key onbedoeld uitlekt?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Het kan gebeuren dat de waarde van het token/de API-sleutel onbedoeld publiek gemaakt
wordt. Het is belangrijk om dan zo snel mogelijk misbruik te voorkomen:

**Als je de gebruiker bent van de API-key**

Neem contact op met de beheerders van het GPP-Zoeken. Vermeld hierbij om welke
applicatie en contactpersoon het gaat, en vanaf welk moment de API-key niet meer veilig
was. Stuur de API-key zelf niet mee. Je krijgt nadere instructies van de
GPP-Zoeken-beheerder.

**Als je beheerder bent van het GPP-Zoeken**

De volgorde van de acties is afhankelijk of je door de gebruiker van de API-key
geïnformeerd bent of niet. Stem in ieder geval af met je contactpersoon! Zorg dat je
weet (of een schatting hebt) wanneer de API-key gelekt is.

* Navigeer in de beheeromgeving naar **API-toegang** > **Applicatie-API-keys**
* Klik de applicatie met de gelekte API-key aan om de details te openen
* Verwijder de rechten door op de kruisjes te klikken, en sla de gegevens op met
  "Opslaan en opnieuw bewerken".
* Neem contact op met de tegenpartij en informeer hen van de situatie/ondernomen acties.

Het intrekken van de rechten zorgt ervoor dat er geen misbruik meer (kan) gemaakt
worden.

Maak daarna een nieuwe applicatie-API-key aan en geef deze aan de gebruiker van de API.
