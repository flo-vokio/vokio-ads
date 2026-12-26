window.FICHE = {
 "decroche": [
  "À sa place,",
  "Vokio décroche."
 ],
 "sms_source": "/opt/vokio-n8n/workflows/active/sub-booking-process.json, nœud « Programmer SMS » (rendez-vous, hors démo) : `Bonjour ${client_name}, votre rendez-vous est confirmé : ${service}, le ${jour long fr-FR} à ${HH:MM}, ${business_name}. Pour annuler, appelez-nous. - Vokio`, passé au filtre GSM-7 (é, à conservés)",
 "sous": "décroche.",
 "fin_tenue": 3.3,
 "pousse_duree": 3.0,
 "sans_voisin": true,
 "lumiere_voisin": "neons",
 "voisin_ferme": true,
 "sms_tenue": 4.5,
 "prix": "Dès 59 € par mois, sans engagement",
 "jour_lendemain": true,
 "dialogue_qui": [
  "client",
  "vokio",
  "client"
 ],
 "nom": "Salon Marchand",
 "voisin": "SALON OPALINE",
 "metier": "coiffure",
 "accroche": [
  "19:25.",
  "Le salon est fermé."
 ],
 "matin": [
  "10:00.",
  "Elle est à l’heure."
 ],
 "agenda": [
  "Le rendez-vous",
  "est dans l’agenda."
 ],
 "client": "Camille",
 "heure_appel": "19:25",
 "heure": "19:26",
 "sms": "Bonjour Camille, votre rendez-vous est confirmé : Balayage, le samedi 19 décembre à 10:00, Salon Marchand. Pour annuler, appelez-nous. - Vokio",
 "sms_date": "samedi 19 décembre à 10:00",
 "site": "vokio.fr/coiffure",
 "voix": "/opt/vokio-site/assets/appel-coiffure.mp3",
 "voix_groupes": [
  [
   [
    0.5,
    1.27
   ],
   [
    2.22,
    3.97
   ]
  ],
  [
   [
    6.62,
    9.22
   ]
  ],
  [
   [
    21.3,
    24.85
   ]
  ],
  [
   [
    30.62,
    31.45
   ]
  ]
 ],
 "voix_note": "appel-coiffure.mp3 (transcription alignée assets/appels/coiffure.json) : accueil « Bonjour, … l’assistante vocale du Salon Marchand ! » (0,55-1,30 + 2,20-3,95 s) ; la cliente « j’aimerais prendre rendez-vous pour un balayage pour demain » (6,60-9,15 s) ; l'assistante « Je peux vous proposer neuf heures, dix heures ou onze heures » (21,35-24,75 s) ; la cliente « dix heures, c’est bien » (30,60-31,38 s). Écartés : « samedi dix-neuf septembre » (mois), le prénom.",
 "dialogue": [
  [
   "« J’aimerais prendre rendez-vous",
   "pour un balayage pour demain. »"
  ],
  [
   "« Je peux vous proposer",
   "neuf heures, dix heures",
   "ou onze heures. »"
  ],
  [
   "« Dix heures,",
   "c’est bien. »"
  ]
 ],
 "agenda_banc": {
  "jour": "samedi 19 décembre",
  "debut": "9:00",
  "fin": "19:00",
  "haut": "10:00",
  "rdv": [
   [
    "09:00",
    30,
    "Mathis",
    "Coupe homme",
    0
   ],
   [
    "10:00",
    120,
    "Camille",
    "Balayage",
    1
   ],
   [
    "12:30",
    60,
    "Inès",
    "Coupe et brushing",
    0
   ],
   [
    "14:00",
    90,
    "Lou",
    "Couleur",
    0
   ]
  ]
 },
 "voix_departs": [
  1.85,
  5.57,
  8.69,
  11.81
 ]
};
