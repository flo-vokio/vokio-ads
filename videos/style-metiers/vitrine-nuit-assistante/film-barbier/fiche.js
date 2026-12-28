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
 "sms_tenue": 4.4,
 "prix": "Dès 59 € par mois, sans engagement",
 "jour_lendemain": true,
 "dialogue_qui": [
  "client",
  "vokio",
  "client"
 ],
 "nom": "Barbier du Cours",
 "voisin": "LE COMPTOIR DU BARBIER",
 "metier": "barbier",
 "accroche": [
  "19:20.",
  "Le barbier est fermé."
 ],
 "matin": [
  "15:55.",
  "Son fauteuil l’attend."
 ],
 "agenda": [
  "Le rendez-vous",
  "est dans l’agenda."
 ],
 "client": "Théo",
 "heure_appel": "19:20",
 "heure": "19:21",
 "sms": "Bonjour Théo, votre rendez-vous est confirmé : Coupe et barbe, le samedi 16 janvier à 16:00, Barbier du Cours. Pour annuler, appelez-nous. - Vokio",
 "sms_date": "samedi 16 janvier à 16:00",
 "site": "vokio.fr/barbier",
 "voix": "/opt/vokio-site/assets/appel-barbier.mp3",
 "voix_groupes": [
  [
   [
    0.12,
    0.61
   ],
   [
    1.285,
    2.99
   ]
  ],
  [
   [
    5.57,
    6.98
   ],
   [
    7.5,
    8.72
   ],
   [
    9.03,
    9.89
   ]
  ],
  [
   [
    14.55,
    16.91
   ]
  ],
  [
   [
    19.27,
    20.23
   ]
  ]
 ],
 "voix_note": "appel-barbier.mp3 (alignement relais/barbier/alignement.json) : accueil « Bonjour, … l’assistante vocale de Barbier du Cours ! » (0,12-0,61 + 1,285-2,99 s, sans le prénom de l'assistante) ; client « Est-ce que vous aurez de la place demain, [euh retiré] pour une coupe et barbe en fin de journée » (5,57-7,00 + 7,52-9,89 s, fondu croisé 40 ms, avant « plutôt ») ; assistante « demain à quinze heures, seize heures ou dix-sept heures » (14,55-16,91 s) ; client « Seize heures, s'il vous plaît » (19,27-20,23 s, après le « euh ») ; écartés : le prénom, « dix-neuf septembre »",
 "dialogue": [
  [
   "« Est-ce que vous aurez de la place",
   "demain pour une coupe et barbe",
   "en fin de journée ? »"
  ],
  [
   "« Demain à quinze heures,",
   "seize heures ou dix-sept heures. »"
  ],
  [
   "« Seize heures,",
   "s’il vous plaît. »"
  ]
 ],
 "agenda_banc": {
  "jour": "samedi 16 janvier",
  "debut": "9:00",
  "fin": "19:00",
  "haut": "12:00",
  "rdv": [
   [
    "12:00",
    45,
    "Mathis",
    "Coupe homme",
    0
   ],
   [
    "13:00",
    45,
    "Hugo",
    "Taille de barbe",
    0
   ],
   [
    "14:00",
    45,
    "Lucas",
    "Coupe et barbe",
    0
   ],
   [
    "16:00",
    45,
    "Théo",
    "Coupe et barbe",
    1
   ],
   [
    "18:00",
    45,
    "Noah",
    "Coupe homme",
    0
   ]
  ]
 },
 "voix_fondu_croise": 0.04,
 "voix_fondu_entree": 0.02,
 "voix_departs": [
  1.85,
  5.54,
  9.34,
  12.46
 ],
 "sortie_delai": 0.0,
 "lendemain_delai": 0.8,
 "fin_delai": 0.3,
 "mention_haute": true
};
