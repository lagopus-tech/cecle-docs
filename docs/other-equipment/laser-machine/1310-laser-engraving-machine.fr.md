# Machine à gravure laser CNC1310 (Router CNC de bureau)

![Machine à gravure laser CNC1310](https://cdn.shopify.com/s/files/1/0010/4982/1242/files/a_aac2efbd-e547-48c2-a082-fb35fba99dd7.jpg?v=1792119730)

Le CNC1310 est une machine de bureau tout métal, robuste, destinée aux passionnés, aux développeurs de prototypes et aux ateliers d’artisanat. Conçue avec un châssis en profilé aluminium massif renforcé et un système de transmission T8 à vis sans fin triaxiale intégral, elle élimine les jeux de courroie, l’allongement et la flexion du cadre. Équipée d’un moteur d’arbre de coupe physique 775 à haut couple et compatible avec des modules laser plug-and-play optionnels de 500 mW à 15 W, le CNC1310 réalise des gravures 3D authentiques et des marquages superficiels laser sur bois, acrylique, PVC, plaques de prototype PCB, ainsi que sur métaux doux tels que l'aluminium et le cuivre.

---

## 1. Aperçu du produit

* **Catégorie produit** : Outils industriels & accessoires / Machines à bois / Routers CNC de bureau / Machines 2-en-1 gravure par arbre et laser.
* **Scénarios d'application** :
  * **Laboratoires makers & éducation STEAM** : Formation à la fabrication numérique, prototypage électronique open-source, développement robotique.
  * **Prototypage électronique** : Usinage de séparation de circuits imprimés, fraisage de traces, perçage d’enclosures personnalisées.
  * **Artisanat & signalisation** : Gravures en relief sur bois dur, panneaux en bois personnalisés, displays en acrylique à effet lumière latérale, marquage sur cuir.
  * **Marquage de pièces mécaniques & métaux** : Gravure en relief légère, numérotation série, fraisage dimensionnel sur barres d’aluminium, laiton et cuivre.
* **Fonctions principales** :
  * **Usinage CNC 3D physique (standard)** : Piloté par un moteur d’arbre 775 à haute vitesse pour un profilage réel en profondeur, usinage de poches, perçage et contournage.
  * **Gravure laser superficielle (optionnel)** : Module interchangeable de 500 mW à 15 W pour un raster vectoriel à fort contraste et un marquage d’images en niveaux de gris.
  * **Contrôle logiciel dual-précision** : Compatible avec Candle pour les trajectoires G-code GRBL et LiteFire pour l’exécution rapide d’œuvres laser.

---

## 2. Avantages principaux

1. **Châssis tout métal renforcé en aluminium**  
   Construit avec des profilés anodisés épais en aluminium et des traverses latérales en alliage solide, le chassis maintient sa rigidité pendant les opérations à grande vitesse. Il absorbe les vibrations et les chocs d’outil, garantissant des trajectoires droites, des bords de relief nets et une longue durée de vie industrielle, comparé aux kits DIY en plastique ou en acrylique.
2. **Transmission T8 à vis sans fin triaxiale complète**  
   Les trois axes (X, Y et Z) utilisent des vis sans fin métalliques précises T8 au lieu de courroies synchrones en caoutchouc extensibles. Cela assure un transfert de couple élevé, une force descendante rigide, aucun glissement de courroie et un jeu minimal, offrant une précision de positionnement reproductible supérieure sur des matériaux denses.
3. **Gravure 3D véritable et découpe en profondeur**  
   Équipé d’un moteur d’arbre 775 à haute vitesse et de fraises carbure, la machine exécute un fraisage multi-pass sur l’axe Z. Elle peut traiter des plaques de bois solide de 10 mm avec des reliefs gravés, du texte en creux et des découpes que les lasers diodes superficiels ne peuvent pas réaliser.
4. **Versatilité 2-en-1 arbre & laser**  
   Conçu avec un chariot de montage adaptable et des connecteurs intégrés sur la carte de contrôle. L’arbre standard réalise des découpes profondes, tandis qu’un module laser optionnel de 500 mW à 15 W peut être installé rapidement pour une gravure superficielle rapide et un marquage foncé, sans nécessiter une machine séparée.
5. **Large gamme de matériaux traitables**  
   Le châssis rigide en métal et les transmissions à vis sans fin supportent le fraisage sur bois, acrylique, PVC, plaques PCB et plastiques techniques, ainsi que le fraisage précis léger sur métaux non ferreux doux comme le cuivre et l’aluminium.
6. **Format compact de bureau avec tension universelle**  
   Mesurant 281 × 281 × 290 mm et pesant 8,0 kg, il fonctionne sur des plans de travail et utilise une alimentation électrique universelle 110 V / 220 V.

---

## 3. Processus de fonctionnement

1. **Fixation de la pièce**  
   Placez le matériau (bois, acrylique, plaque de cuivre ou PCB) sur le lit en aluminium à fente. Fixez-le fermement à l’aide des pinces à plaque incluses pour éviter toute vibration ou déplacement pendant l’opération.
2. **Installation de l’outil ou du laser**  
   * **Usinage CNC** : Insérez la fraise carbure sélectionnée dans la mâchoire d’arbre 775 et serrez la vis de serrage.
   * **Gravure laser** : Installez le module laser sur le chariot de l’axe Z, reliez le câble de commande, puis ajustez l’anneau de focale en portant des lunettes de protection.
3. **Connexion logicielle et import de fichier**  
   Connectez la carte de contrôle à l’ordinateur hôte via USB (compatible avec Windows XP, 7, 8 et Linux) :
   * Mode CNC : Ouvrez **Candle**, connectez-vous au port GRBL, puis ouvrez le fichier G-code `.nc` / `.tap`.
   * Mode Laser : Ouvrez **LiteFire**, connectez le port COM, puis chargez le fichier vectoriel ou bitmap.
4. **Définition de l’origine des coordonnées (ajustement X/Y/Z)**  
   Utilisez les commandes manuelles pour positionner la pointe de l’outil ou le point focal du laser au point de départ de la pièce, puis cliquez sur les boutons d’initialisation dans le logiciel pour définir les origines X0, Y0 et Z0.
5. **Vérification des vitesses et lancement de la tâche**  
   Confirmez les vitesses d’avance, les vitesses de pénétration et les réglages de vitesse d’arbre, activez le moteur 775, puis lancez la tâche.
6. **Fin de tâche et entretien**  
   Attendez que l’arbre s’arrête complètement, desserrez la pièce terminée, retirez les copeaux et la poussière avec un petit balai ou un aspirateur, et appliquez régulièrement une légère huile de machine sur les vis sans fin T8.

---

## 4. Spécifications techniques

| Paramètre | Spécifications |
| :--- | :--- |
| **Modèle** | **CNC 1310** |
| **Nom produit anglais** | CNC1310 Laser Engraving Machine / Desktop CNC Router |
| **Dimensions de la machine** | 281 mm × 281 mm × 290 mm |
| **Ensemble de travail effectif** | 135 mm × 115 mm × 45 mm |
| **Matériau du châssis** | Aluminium renforcé + profilé d’extrusion industrielle |
| **Système de transmission** | Vis sans fin métallique précise T8 (axes X/Y/Z) |
| **Moteur d’arbre** | Moteur 775 (12–36 V ; ~8 000 tr/min à 24 V) |
| **Moteurs pas à pas** | Moteurs pas à pas 2 phases 4 fils (1,3 A, couple de blocage 0,25 N·m) |
| **Tête laser (optionnelle)** | 500 mW / 1000 mW / 2500 mW / 5500 mW / 7 W / 10 W / 15 W |
| **Logiciel CNC** | Contrôle Candle (logiciel GRBL dédié) |
| **Logiciel laser** | LiteFire |
| **Systèmes d’exploitation pris en charge** | Windows XP, Win 7, Win 8, Linux |
| **Matériaux applicables** | Cuivre, aluminium et autres métaux doux ; Plastique, bois, acrylique, PVC, PCB, etc. |
| **Alimentation électrique** | 12 V CC (adaptateur universel 110 V–240 V CA) |
| **Compatibilité tension universelle** | Compatible 110 V / 220 V |
| **Dimensions de l’emballage** | 330 mm × 330 mm × 330 mm |
| **Poids de l’emballage** | 8,0 kg |

---

## 5. Informations commerciales & Questions fréquentes

### **Informations commerciales**
* **Ciblage des utilisateurs de kits DIY améliorés** : Lorsque les acheteurs comparent ce modèle à des unités économiques en plastique ou à courroies en caoutchouc, soulignez que les courroies en caoutchouc se déforment et s’étirent sous charge, causant des trous ovales, des lignes ondulées et des limites de découpe peu profondes. Le châssis tout métal et les vis sans fin T8 solides du CNC1310 maintiennent leur intégrité structurelle sous résistance continue de coupe.
* **Promotion de la gravure sur bois de 10 mm** : Les graveurs laser diodes standard carbonisent et noircissent les planches plus épaisses sans retirer de matière. Le CNC1310 retire la matière grâce à des outils mécaniques, produisant des contours 3D nets, des profondeurs de poche et des bords biseautés sur des plaques de 10 mm.
* **Positionnement au-delà du bois** : Mettez en avant le gravage sur métaux doux (plaques de cuivre, laiton, aluminium) et le fraisage précis double-face de circuits imprimés pour capter les clients dans le prototypage électronique et la production artisanale à petite échelle.

### **Questions fréquentes (FAQ)**

* **Q : La machine CNC1310 peut-elle graver des métaux comme l'aluminium et le cuivre ?**  
  * R : Oui. Grâce à son châssis tout métal en aluminium et à sa transmission à vis sans fin T8, la machine dispose d’une rigidité structurelle suffisante pour graver des métaux non ferreux doux comme le laiton, le cuivre et l’aluminium. Pour de meilleurs résultats, utilisez des fraises carbure aiguisées, appliquez des profondeurs de passe faibles (0,1–0,2 mm par passage) et maintenez des vitesses d’avance modérées. Elle n’est pas destinée aux métaux ferreux durs comme l’acier, le fer ou le titane.
* **Q : Cette unité est-elle un router CNC ou une machine de gravure laser ? Comment fonctionnent-elles ensemble ?**  
  * R : Le CNC1310 est principalement un router CNC physique haute précision équipé d’un moteur d’arbre 775 pour la coupe 3D, le fraisage de poches et la gravure. Il dispose également d’un système de montage polyvalent permettant l’installation de modules laser optionnels de 500 mW à 15 W. Le changement d’outil permet aux utilisateurs de passer entre la découpe mécanique 3D et le marquage laser non contact sur une seule machine.
* **Q : Quel est le niveau de difficulté du logiciel, et y a-t-il des tutoriels inclus ?**  
  * R : La machine fonctionne sur le firmware GRBL standard contrôlé via Candle (pour les trajectoires CNC) et LiteFire (pour la gravure laser). Les deux programmes disposent d’interfaces directes et accessibles aux débutants. Chaque unité est livrée avec les fichiers d’installation logicielle, les pilotes USB, les guides d’utilisation et des fichiers G-code de test pour aider les nouveaux utilisateurs à se mettre en place rapidement.

<!-- Données structurées FAQ (pour l'indexation par moteurs de recherche) -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Can the CNC1310 machine engrave metals like aluminum and copper?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. With its all-metal aluminum structure and T8 lead screw transmission, the machine has sufficient structural rigidity to engrave soft non-ferrous metals like brass, copper, and aluminum. For best results, use sharp carbide bits, apply shallow depths of cut (0.1–0.2 mm per pass), and maintain moderate feed rates. It is not intended for hard ferrous metals such as steel, iron, or titanium."
      }
    },
    {
      "@type": "Question",
      "name": "Is this unit a CNC router or a laser engraver? How do they work together?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The CNC1310 is primarily a high-precision physical CNC router equipped with a 775 spindle motor for 3D cutting, pocketing, and carving. It also features a dual-purpose mounting setup that accommodates optional 500mW–15W laser modules. Swapping the tool allows users to switch between mechanical 3D cutting and non-contact laser surface marking on a single machine."
      }
    },
    {
      "@type": "Question",
      "name": "How steep is the software learning curve, and are tutorials included?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The machine runs on standard GRBL firmware controlled through Candle (for CNC toolpaths) and LiteFire (for laser engraving). Both programs feature direct, beginner-accessible interfaces. Each unit ships with software installation files, USB drivers, user guides, and test G-code files to help new users set up quickly."
      }
    }
  ]
}
</script>

---

## 6. Conditions commerciales

### **Conditions de vente nationales**
* **Modalités de paiement** : Paiement intégral à l'avance avant expédition, ou transaction sécurisée via plateformes e-commerce approuvées. Les virements bancaires professionnels sont acceptés (factures TVA officielles disponibles sur demande).
* **Emballage & Livraison** : Expédié sous 24 à 48 heures ouvrables après confirmation du paiement. Expédié par transport express national dans des emballages personnalisés en mousse perlée haute densité et cartons renforcés multicouches.
* **Garantie & Service** : Garantie standard de 12 mois couvrant la carte mère principale, les moteurs pas à pas et le moteur d’arbre 775 (les consommables comme les fraises, les mandrins et les dommages dus à une surcharge utilisateur sont exclus). Support technique à distance à vie et mises à jour de firmware fournies.

### **Conditions d’exportation internationale**
* **Modalités de paiement** : Paiement intégral T/T ou paiement sécurisé pour les commandes d’échantillons ; dépôt de 30 % T/T à la confirmation de commande, solde de 70 % avant expédition pour les commandes en volume. PayPal et Alibaba Trade Assurance acceptés.
* **Délai de livraison** : 1 à 3 jours ouvrables pour les commandes d’échantillons en stock ; 7 à 15 jours ouvrables pour la production en volume et les configurations OEM/ODM après réception du dépôt.
* **Emballage & Expédition** : Carton standard d’expédition protégé (330 × 330 × 330 mm, poids brut ~8,0 kg) entièrement doublé de mousse absorbante aux chocs. Adapté aux transports aériens internationaux (DHL, FedEx, UPS) et aux frets maritimes/air consolidés LCL.
* **Garantie & Support** : Garantie internationale complète de 12 mois couvrant les composants électroniques principaux (carte de contrôle, moteurs pas à pas, alimentation). Documentation complète en anglais, guides vidéo d’assemblage et support technique à distance fournis.

---

### Médias produits & liens d’achat directs
* **Image produit haute résolution** : [Voir l'image en pleine résolution](https://cdn.shopify.com/s/files/1/0010/4982/1242/files/a_aac2efbd-e547-48c2-a082-fb35fba99dd7.jpg?v=1792119730)
* **Lien d’achat officiel (livraison gratuite)** : [🛒 Acheter la machine à gravure laser CNC1310 sur Cecle.net](https://cecle.net/fr/products/cnc1310-laser-engraving-machine-free-shipping)