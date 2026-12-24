window.FICHE = {
 "nom": "Garage du Rond-Point",
 "voisin": "GARAGE DE LA GARRIGUE",
 "metier": "garage",
 "lumiere_voisin": "neons",
 "accroche": [
  "19:40.",
  "Le garage est fermé."
 ],
 "decroche": [
  "À sa place,",
  "Vokio décroche."
 ],
 "agenda": [
  "Le rendez-vous",
  "est dans l’agenda."
 ],
 "matin": [
  "08:00.",
  "Il est déjà là."
 ],
 "client": "Karim",
 "heure": "19:41",
 "sms": "Bonjour Karim, votre rendez-vous est confirmé : Diagnostic freinage, le vendredi 18 décembre à 08:00, Garage du Rond-Point. Pour annuler, appelez-nous. - Vokio",
 "sms_source": "/opt/vokio-n8n/workflows/active/sub-booking-process.json, nœud « Programmer SMS » (rendez-vous, hors démo) : `Bonjour ${client_name}, votre rendez-vous est confirmé : ${service}, le ${jour long fr-FR} à ${HH:MM}, ${business_name}. Pour annuler, appelez-nous. - Vokio`, passé au filtre GSM-7 (é, à conservés)",
 "sms_tenue": 4.5,
 "sous": "décroche.",
 "prix": "Dès 59 € par mois, sans engagement",
 "site": "vokio.fr/garage",
 "fin_tenue": 3.3,
 "voix": "/opt/vokio-site/assets/appel-garage.mp3",
 "voisin_ferme": true,
 "pousse_duree": 3.0,
 "heure_appel": "19:40",
 "voix_extraits": [
  [
   0.0,
   0.7
  ],
  [
   1.62,
   3.55
  ],
  [
   6.7,
   7.4
  ],
  [
   9.2,
   10.32
  ],
  [
   60.62,
   62.4
  ],
  [
   66.8,
   67.6
  ]
 ],
 "voix_pauses": null,
 "voix_note": "accueil « Bonjour, … l’assistante vocale du Garage du Rond-Point ! » (0-0,70 + 1,62-3,55 s), le client « j’ai un… bruit bizarre au freinage » (6,70-7,40 + 9,20-10,32 s), l'assistante « je peux vous proposer huit heures » (60,62-62,40 s), puis « Parfait, je vous note ça » (66,80-67,60 s) : appel-garage.mp3 ; chaque réplique part avec son sous-titre (voix_departs, calculés par outils/minutage.py)",
 "sans_voisin": true,
 "dialogue": [
  [
   "« J’ai un bruit bizarre",
   "au freinage. »"
  ],
  [
   "« Je peux vous proposer",
   "huit heures. »"
  ],
  [
   "« Parfait,",
   "je vous note ça. »"
  ]
 ],
 "voix_departs": [
  1.85,
  5.57,
  8.39,
  11.21
 ],
 "dialogue_qui": [
  "client",
  "vokio",
  "vokio"
 ]
};
