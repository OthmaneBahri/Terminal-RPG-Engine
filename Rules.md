# 🎮 Game Rules & Controls / Règles du Jeu

<div align="center">

[🇺🇸 English Instructions](#-english-instructions) | [🇫🇷 Instructions Françaises](#-instructions-françaises)

</div>

---

## 🇺🇸 English Instructions

### 🚀 How to Run
1. Open your terminal.
2. Navigate to the source directory (`ProjetPOO-Soussi-Elyabany-Bahri`).
3. Run the game (requires Python 3):
   ```bash
   python3 main.py
   ```

⚠️ **Difficulty Warning:** This game is designed to be challenging, inspired by classic **Rogue-like** mechanics. Death is part of the experience!

### ⌨️ Movement Controls (AZERTY Layout)

| Key | Action |
| :---: | :--- |
| **Z** | Move Up |
| **S** | Move Down |
| **Q** | Move Left |
| **D** | Move Right |
| **A** | Diagonal Up-Left |
| **E** | Diagonal Up-Right |
| **W** | Diagonal Down-Left |
| **V** | Diagonal Down-Right |
| **SPACE** | Wait / Skip Turn |

### ⚔️ Actions & Interaction

| Key | Action | Description |
| :---: | :--- | :--- |
| **U** | **Use** | Use an item from the inventory (Potion, Food). |
| **T** | **Trash** | Throw away or destroy an item. |
| **M** | **Magic** | Cast a spell (requires Mana). |
| **R** | **Rest** | Sleep to regenerate HP and Mana. |
| **K** | **Kill Self** | Instant Game Over (sets HP to 0). |

### ℹ️ Interface & System

| Key | Function |
| :---: | :--- |
| **I** | **Inventory** — Displays full inventory and current stats. |
| **H** | **Help** — Displays the list of controls. |
| **B** | **Name** — The hero states their name. |
| **O** | **Replay** — Play again after Game Over (Oui/Yes). |
| **N** | **Quit** — Exit the game (Non/No). |

### 🩸 Core Mechanics
**The Hunger System:**
- Every action decreases your **Food** level by **1**.
- **Starvation:** If Food reaches **0**, you lose **1 HP per turn**.

### 🎒 Items & Bestiary
- **Consumables:** Brioche (Food), Potion (Heal).
- **Currency:** Gold (`$`).
- **Weapons:** Sword (`S`), Hammer (`Q`), Magic Sword (`C`), Spoof Sword (`ç`).
- **Armor:** Bronze (`M`), Gold (`G`).
- **Enemies:** Ghost, Rapido, Spider, Goblin, Dragon.
- **NPC:** The Merchant (Peaceful).

---

## 🇫🇷 Instructions Françaises

### 🚀 Lancement du Jeu
1. Ouvrez votre terminal.
2. Placez-vous dans le dossier source (`ProjetPOO-Soussi-Elyabany-Bahri`).
3. Lancez le jeu (Python 3 requis) :
   ```bash
   python3 main.py
   ```

⚠️ **Attention :** Le jeu est exigeant, fidèle à la tradition des **Rogue-likes**. Préparez-vous à mourir souvent !

### ⌨️ Commandes de déplacement (Clavier AZERTY)

| Touche | Action |
| :---: | :--- |
| **Z** | Haut |
| **S** | Bas |
| **Q** | Gauche |
| **D** | Droite |
| **A** | Diagonale Haut-Gauche |
| **E** | Diagonale Haut-Droite |
| **W** | Diagonale Bas-Gauche |
| **V** | Diagonale Bas-Droite |
| **ESPACE** | Attendre un tour |

### ⚔️ Actions

| Touche | Action | Description |
| :---: | :--- | :--- |
| **U** | **Utiliser** | Utiliser un objet de l'inventaire (Potion, Nourriture). |
| **T** | **Jeter** | Jeter ou détruire un objet. |
| **M** | **Magie** | Lancer un sort (consomme du Mana). |
| **R** | **Dormir** | Récupérer de la vie et du mana. |
| **K** | **Suicide** | Met les PV à 0 instantanément. |

### ℹ️ Interface & Système

| Touche | Fonction |
| :---: | :--- |
| **I** | **Inventaire** — Affiche l'inventaire complet et les statistiques. |
| **H** | **Aide** — Affiche la liste des touches. |
| **B** | **Nom** — Le héros annonce son nom. |
| **O** | **Rejouer** — Relancer une partie après Game Over. |
| **N** | **Quitter** — Fermer le jeu. |

### 🩸 Mécaniques Importantes
**La Faim (Hunger) :**
- À chaque action, votre niveau de **Nourriture** baisse de **1**.
- **Famine :** Si la nourriture atteint **0**, vous perdez **1 PV par tour**.
