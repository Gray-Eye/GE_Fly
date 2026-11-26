Votre découpage en deux phases est **très lucide sur le plan technique** :
* La **Phase 1 (Semi-autonome / *Act*)** repose sur des briques matures (navigation GPS par *waypoints* + vision par ordinateur). C'est exactement ce qu'il faut pour sortir un premier produit viable (MVP) rapidement et à moindre coût.
* La **Phase 2 (Autonome / *React* + *No-GPS*)** relève de la R&D lourde (Visual-Inertial SLAM, LiDAR, évitement dynamique temps réel). Il ne faut surtout pas l'attaquer sur vos fonds propres au démarrage : elle servira à lever des subventions Deeptech ou des fonds une fois la Phase 1 validée.

Voici comment démarrer « tranquille » sans gros budget, puis l'ordre exact des personnes à contacter en Normandie pour financer la suite.

---

### 1. Comment construire votre MVP Phase 1 à moindre coût ?

#### **A. Le piège commercial à éviter au début**
Vos cibles (Nucléaire, Ferroviaire, Data Centers) sont d'excellents marchés à terme, mais ce sont des clients lents et hyper-verrouillés (cycles de vente de 12 à 24 mois, audits cybersécurité, certifications strictes). 
* **L'astuce Lean :** Gardez le nucléaire et le rail dans votre pitch pour les financeurs, mais faites vos **premiers tests et ventes sur des cibles accessibles** qui demandent exactement le même logiciel Phase 1 (*aller sur zone $\rightarrow$ détecter $\rightarrow$ revenir $\rightarrow$ rapport*) : toitures d'entrepôts, parcs solaires/éoliens terrestres, chantiers BTP, zones portuaires secondaires.

#### **B. La méthode technique en 3 étapes (< 2 000 € de matériel)**
1. **Étape 1 : Valider le logiciel à 0 € en simulation**
   Avant d'acheter la moindre hélice, montez toute votre architecture logicielle sur votre PC avec **ArduPilot SITL ou PX4 + Gazebo + ROS 2**. Vous pouvez coder et tester vos plans de mission (Python via **MAVSDK**), la capture d'images virtuelles et votre IA de détection (ex : modèle YOLO entraîné sur des fissures, fuites ou intrus) sans rien casser.
2. **Étape 2 : Le prototype « Lab » bon marché (1 500 € – 2 500 €)**
   Ne dépensez pas encore des milliers d'euros dans des composants aéronautiques souverains certifiés pour vos premiers essais logiciels :
   * **Châssis & Propulsion :** Un châssis carbone standard type 500 mm (ou récupéré/imprimé en 3D pour les supports).
   * **Contrôleur de vol :** Un classique **Pixhawk** sous **ArduPilot ou PX4** (c'est le standard open-source industriel qui dialogue nativement avec un ordinateur compagnon).
   * **Ordinateur de bord (Edge AI) :** Un **NVIDIA Jetson Orin Nano** (~300 à 500 €) ou un Raspberry Pi 5 + accélérateur IA (Hailo-8L, ~100 €), branché au Pixhawk.
   * **Ce qui compte pour le client :** Développez tout de suite la brique de sortie (un tableau de bord ou PDF généré automatiquement avec la photo annotée par l'IA, le type d'anomalie et sa coordonnée GPS). *Vous ne vendez pas un drone qui vole, vous vendez une inspection automatisée.*
   *(Une fois le MVP fonctionnel et qu'un client grand compte veut signer un PoC, vous transférerez votre code tel quel sur un contrôleur de vol et une radio souverains/européens).*
3. **Étape 3 : Tester légalement sans dossier DSAC complexe**
   En Catégorie **Ouverte A3** (drone fait maison de moins de 25 kg, vol de jour à vue, à plus de 150 m de toute zone résidentielle/industrielle et loin de toute personne), les vols **automatisés** (suivi de plan de vol GPS programmé) sont **autorisés** à une seule condition : vous devez garder le drone à vue et pouvoir reprendre la main manuellement à tout instant sur la radiocommande. 
   $\rightarrow$ Pour valider toute votre Phase 1 en vol réel, il vous suffit d'un champ privé avec accord du propriétaire, d'un enregistrement AlphaTango et du certificat en ligne gratuit A1/A3. Aucune autorisation SORA nécessaire tant que vous restez en test R&D en A3.

---

### 2. Qui contacter EN PREMIER pour les financements ?

**Règle d'or en France :** Les organismes publics (Région, Bpifrance) **ne financent jamais les dépenses déjà engagées avant le dépôt du dossier**. Ne créez pas la société trop précipitamment et n'achetez pas de gros matériel avant d'avoir pris les premiers rendez-vous.

Voici la séquence exacte des acteurs à contacter en Normandie :

#### **Contact n°1 (Avant de créer la société) : L'accompagnement & la Pré-incubation**
Selon votre profil, deux portes d'entrée :
* **Option A — Vous avez (ou pouvez monter) un lien avec un laboratoire de recherche ou une école d'ingénieurs normande** (ex : LITIS à Rouen, GREYC à Caen, ESIGELEC, INSA Rouen, Université du Havre sur l'IA ou la robotique) :
  * Contactez **Normandie Incubation** (présent à Caen, Rouen et Le Havre : `contact@normandie-incubation.com` / `02 31 56 69 31`).
  * *Pourquoi eux en premier ?* Leur parcours **Pré-incubation** (3 mois) est gratuit, et ils peuvent financer vos premières études de marché, prestations techniques ou prototypes via une avance remboursable avant même que vous ne leviez des fonds.
* **Option B — Projet 100 % privé sans lien avec un labo public :**
  * Passez par le dispositif régional **« Ici, Je Monte Ma Boîte »** (via la **CCI Normandie**, **BGE Normandie** ou **Initiative Normandie**).
  * *Pourquoi ?* Ce passage labellisé est obligatoire pour débloquer lors de la création la prime **Start Coup de Pouce** (subvention régionale jusqu'à 5 500 € – 6 000 € pour renforcer vos fonds propres) et accéder à un **Prêt d'honneur à 0 %** (Initiative Normandie ou Réseau Entreprendre Normandie) sans garantie personnelle.

#### **Contact n°2 (En parallèle, pour la crédibilité terrain) : Le CIDN / NAE**
* Contactez le **CIDN (Centre d'Innovation Drones Normandie)**, hébergé par **NAE (Normandie AeroEspace)** à Saint-Étienne-du-Rouvray et au Havre (`cidn@nae.fr` / `02 32 80 88 00`).
* *Pourquoi maintenant ?* Ils gèrent des zones d'essais représentatives (maritime, portuaire, agricole, urbain), organisent les rencontres avec les grands comptes (Haropa, industriels, défense) et peuvent vous orienter vers des partenaires techniques locaux. Avoir le soutien ou un avis positif du pôle NAE/CIDN dans votre dossier pèse très lourd auprès des financeurs.

#### **Contact n°3 (Juste avant ou au moment de l'immatriculation) : Bpifrance Normandie**
* Prenez contact avec la direction régionale de **Bpifrance** (Rouen ou Caen) pour solliciter l'une des deux bourses de démarrage :
  1. **La Bourse French Tech (BFT)** : Subvention jusqu'à **30 000 €** (couvre jusqu'à 70 % des dépenses de conception, prototypage, études de faisabilité).
  2. **La Bourse French Tech Émergence** : Subvention jusqu'à **90 000 €** (jusqu'à 70 % des dépenses) si votre projet est qualifié **Deeptech** (c'est le cas si vous développez de la navigation sans GPS / IA embarquée propriétaire avec une forte barrière technologique). *Attention : l'entreprise doit être immatriculée depuis moins d'un an au moment de la demande.*

#### **Contact n°4 (Pour l'industrialisation du MVP et la Phase 2) : AD Normandie**
* Contactez l'**AD Normandie** (Campus EffiScience à Colombelles : `02 31 53 34 40`) pour présenter le dispositif **Impulsion Innovation** (subvention ou avance remboursable pour financer les salaires R&D, l'achat de matériel de prototypage et les prestations d'ingénierie, pouvant monter jusqu'à 80 000 € selon le niveau de vos fonds propres).

---

### Plan d'action immédiat pour les 30 prochains jours
1. **Semaine 1-2 :** Installez le simulateur (ArduPilot/PX4 + Gazebo + ROS 2) et codez une première démo vidéo de votre Phase 1 (*planification $\rightarrow$ vol virtuel $\rightarrow$ détection d'un objet par IA $\rightarrow$ rapport*). Une vidéo de simulation qui tourne vaut mille slides devant un financeur.
2. **Semaine 3 :** Prenez rendez-vous avec **Normandie Incubation** (ou la CCI / *Ici, Je Monte Ma Boîte*) pour structurer le business plan et vérifier votre éligibilité aux primes régionales.
3. **Semaine 4 :** Envoyez un email de prise de contact au **CIDN / NAE** (`cidn@nae.fr`) pour présenter votre projet et demander comment accéder au réseau d'essais et aux appels à projets collaboratifs normands.