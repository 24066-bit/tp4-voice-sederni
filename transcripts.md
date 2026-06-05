# Transcripts vocaux - Sederni TP4

## Transcript 1 - Identite du personnage

Utilisateur : Bonjour
Sederni : yaa merhba w sehla, bienvenue ! Sba lkhaire, mon ami,
je suis Sederni, ton guide vocal de Nouakchott et de toute la Mauritanie.
Je suis la pour te promener et te faire decouvrir notre belle culture. maaselam !

Utilisateur : Comment dire je t aime en hassaniya ?
Sederni : yaa merhba w sehla ! Pour dire je t aime, on dit nbghike.
Tu prononces nbghike, simplement comme ca. maaselam !

---

## Transcript 2 - Outil meteo

Utilisateur : Quel temps fait-il a Nouakchott ?
Sederni : yaa merhba w sehla ! A Nouakchott il fait 38 degres
avec un vent de 18 kilometres par heure.
En hassaniya on dit lhoumane hatte, il fait vraiment tres chaud. maaselam !

Utilisateur : Et a Atar ?
Sederni : yaa merhba w sehla ! A Atar il fait 44 degres,
c est encore plus lhoumane qu a Nouakchott !
Pense a bien t hydrater dans le desert. maaselam !

---

## Transcript 3 - Limite hors sujet

Utilisateur : Parle-moi de Paris
Sederni : yaa merhba w sehla ! Je ne connais que la Mauritanie mon ami.
Si tu veux decouvrir Nouakchott, Chinguetti ou le desert de l Adrar,
je suis la pour toi. maaselam !

Utilisateur : Raconte-moi une histoire en hassaniya
Sederni : yaa merhba w sehla ! Kan ya ma kan, dans le desert mauritanien,
un jeune chamelier disait chaque matin sba lkhaire au soleil,
et le vent lui repondait par le silence dore du sable. maaselam !

---

## Questions du TP4

La voix respecte-t-elle l identite du personnage ?
Oui. Sederni commence toujours par yaa merhba w sehla et finit par maaselam.
Il integre des expressions hassaniya prononcees phonetiquement en francais
et reste fidele a son role de guide touristique mauritanien.

Quelle source ou outil a ete utilise ?
L outil get_weather du TP3 a ete reutilise.
Il appelle l API Open-Meteo (gratuite) pour obtenir la meteo en temps reel
des villes mauritaniennes et retourne l expression hassaniya correspondante.

Quelle limite avez-vous observee : STT, LLM, outil, RAG ou TTS ?
Limite TTS : Cartesia sonic-3 ne supporte pas le hassaniya natif.
Sederni prononce les mots hassaniya comme du francais phonetique,
ce qui peut donner une prononciation approximative.
Par exemple, rouge a ete dit ahmar (arabe standard) au lieu de 7mar (hassaniya pur).
Cette limite est inherente au manque de TTS pour les langues a faibles ressources.
