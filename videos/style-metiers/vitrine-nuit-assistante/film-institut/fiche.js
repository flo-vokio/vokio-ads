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
 "nom": "Institut Camélia",
 "voisin": "SPA AZURINE",
 "metier": "institut",
 "accroche": [
  "19:20.",
  "L’institut est fermé."
 ],
 "matin": [
  "16:00.",
  "Elle est à l’heure."
 ],
 "agenda": [
  "Le rendez-vous",
  "est dans l’agenda."
 ],
 "client": "Blandine",
 "heure_appel": "19:20",
 "heure": "19:21",
 "sms": "Bonjour Blandine, votre rendez-vous est confirmé : Épilation demi-jambes, le samedi 19 décembre à 16:00, Institut Camélia. Pour annuler, appelez-nous. - Vokio",
 "sms_date": "samedi 19 décembre à 16:00",
 "site": "vokio.fr/institut-beaute",
 "voix": "/opt/vokio-site/assets/appel-institut-beaute.mp3",
 "voix_groupes": [
  [
   [
    0.0,
    0.74
   ],
   [
    1.52,
    3.7
   ]
  ],
  [
   [
    6.31,
    6.76
   ],
   [
    7.43,
    8.92
   ],
   [
    9.24,
    9.86
   ]
  ],
  [
   [
    46.6,
    47.9
   ]
  ],
  [
   [
    49.55,
    50.5
   ]
  ]
 ],
 "voix_note": "appel-institut-beaute.mp3 (transcription alignée assets/appels/institut-beaute.json) : accueil « Bonjour, … l’assistante vocale de l’Institut Camélia ! » (0-0,75 + 1,50-3,60 s) ; la cliente « j’aimerais… réserver pour une prestation… d’épilation » (6,28-6,75 + 7,45-8,90 + 9,22-9,86 s) ; l'assistante « à seize heures, c’est disponible » (46,58-47,85 s) ; la cliente « Oui, c’est parfait » (49,60-50,42 s). Écartés : « samedi dix-neuf septembre » (mois), le prénom.",
 "dialogue": [
  [
   "« J’aimerais réserver pour",
   "une prestation d’épilation. »"
  ],
  [
   "« À seize heures,",
   "c’est disponible. »"
  ],
  [
   "« Oui,",
   "c’est parfait. »"
  ]
 ],
 "agenda_banc": {
  "jour": "samedi 19 décembre",
  "debut": "9:30",
  "fin": "19:00",
  "haut": "14:00",
  "rdv": [
   [
    "10:00",
    60,
    "Inès",
    "Soin du visage",
    0
   ],
   [
    "11:30",
    45,
    "Chloé",
    "Beauté des mains",
    0
   ],
   [
    "14:00",
    60,
    "Sarah",
    "Soin du corps",
    0
   ],
   [
    "16:00",
    45,
    "Blandine",
    "Épilation demi-jambes",
    1
   ],
   [
    "17:00",
    60,
    "Léa",
    "Soin du visage",
    0
   ]
  ]
 },
 "voix_departs": [
  1.85,
  5.32,
  8.14,
  10.71
 ]
};
