# Osasiko agentti käyttää oman palvelimesi työkaluja oikein?

Agentti osasi käyttää vain funktiota `team_players` ja sitä käyttäen vastasi kyselyihin.

Agentin kyselyt funktiolle `query_players` olivat aina vääriä ja niistä
aiheutui virheitä. Kyselyt eivät parantuneet, vaikka annoin docstringissä
syntaksin ja esimerkkejä. Agentin kyselyjä tiedostosta `mcp.log`:

```
query_players(query='NHS team players')
query_players(query='NHS')
query_players(query='NHL team NHS roster players')
query_players(query='Edmonton player most points')
```

Agentti ei käyttänyt kertaakaan funktiota `top_scorers`.





# Miten docstringit vaikuttivat agentin toimintaan?

Agentti käytti funktiota `query_players` aina vääriin tai ei ollenkaan riippumatta
docstringin sisällöstä. Myöskään funktion `team_players` docstringin sisältö ei
vaikuttanut agentin toimintaan, kun kielsin siinä agenttia käyttämästä funktiota.




# Mitä riskejä liittyisi palvelimeen, joka voisi myös muuttaa dataa, tai joka hakisi dataa epäluotettavista lähteistä?

Jos palvelin voisi myös muuttaa dataa ja sillä on tarvittavat oikeudet, se voi
tehdä koneellasi mitä tahansa, kuten poistaa tiedostoja tai asentaa ohjelmia.
Se voi myös tutkia koneesi tiedostoja, varastaa salaisuuksia ja suorittaa
koodia. Palvelimelle tulee aina antaa vain minimaaliset oikeudet ja palvelimia
pitää asentaa vain luotettavista lähteistä. On muistettava, että MCP:hen
liittyy useita tietoturvariskejä.

Jos palvelin hakee dataa epäluotettavista lähteistä, noudettu data voi
esimerkiksi sisältää agentille tarkoitettuja ohjeita. Tällöin agentti saa
ohjeita joltakin toiselta taholta ja voi tehdä haitallisia asioita.
Epäluotettavan lähteen data voi myös itsessään olla väärää tai haitallista
ilman, että se sisältää agentille tarkoitettuja ohjeita.
