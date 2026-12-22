# ⚔️ Terminal RPG Engine (TUI)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-OOP-10B981?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)

[🇺🇸 English](#-english) · [🇫🇷 Français](#-français) · [📖 Controls & Rules](Rules.md)

</div>

---

## 🇺🇸 English

### Overview
A turn-based **Rogue-like RPG engine** running natively in the terminal (Linux, macOS, and Windows), built with pure **Python 3** and an **Object-Oriented Architecture (OOP)** — no external graphics libraries required.

Co-developed with **Dina Soussi-Elyabany**.

### Key Features
- **Procedural Dungeon Generation** — Multi-room floors connected by corridors with stairs (`Stairs`) to progress deeper.
- **Modular OOP Architecture** — Clean class hierarchy (`Element`, `Creature`, `Hero`, `Equipment`, `Map`, `Room`, `Coord`, `Game`).
- **Turn-Based Combat & AI** — Enemy pathfinding, scaling monster tiers (`Ghost`, `Rapido`, `Spider`, `Goblin`, `Dragon`), and a peaceful Merchant NPC.
- **Survival & Progression** — Hunger/food depletion, mana & spells, rest mechanics, weapons, armor, and inventory management.
- **Cross-Platform Terminal Input** — Non-blocking single-key input via `termios`/`tty` (POSIX) and `msvcrt` (Windows).

<p align="center">
  <img src="RpgGameplayImage.png" alt="Terminal RPG Engine gameplay" width="700" />
</p>

### Architecture

| Module | Responsibility |
| :--- | :--- |
| `Game.py` / `theGame.py` | Game loop, singleton state, action dispatcher, exponential loot/monster scaling |
| `Map.py` / `Room.py` / `Coord.py` | Procedural 2D ASCII grid, room placement, corridor routing, collision handling |
| `Element.py` / `Creature.py` / `Hero.py` | Base entity hierarchy, HP/mana/XP stats, inventory, and combat logic |
| `Equipment.py` / `handler.py` | Consumables, weapons, armor, magic effects, and interaction handlers |
| `utils.py` | Cross-platform raw single-character terminal input (`getch`) |

### Quick Start

```bash
git clone https://github.com/OthmaneBahri/Terminal-RPG-Engine.git
cd Terminal-RPG-Engine/ProjetPOO-Soussi-Elyabany-Bahri
python3 main.py
```

See [Rules.md](Rules.md) for the complete list of AZERTY controls, items, and game mechanics.

---

## 🇫🇷 Français

### Présentation
Un moteur de **Jeu de Rôle (Rogue-like)** au tour par tour tournant directement dans le terminal (Linux, macOS, Windows), développé en **Python 3** pur avec une **Architecture Orientée Objet (POO)** complète, sans moteur graphique externe.

Projet réalisé en binôme avec **Dina Soussi-Elyabany**.

### Fonctionnalités Clés
- **Génération procédurale de donjons** — Salles, couloirs et escaliers pour descendre d'étage en étage.
- **Conception Orientée Objet** — Hiérarchie claire de classes (`Element`, `Creature`, `Hero`, `Equipment`, `Map`, `Room`, `Coord`, `Game`).
- **Combat, survie & magie** — Système de faim, mana, repos, armes, armures, inventaire et bestiaire progressif.
- **Saisie clavier instantanée** — Lecture touche par touche multiplateforme (`termios`/`tty` sur POSIX et `msvcrt` sur Windows).

### Lancement rapide

```bash
git clone https://github.com/OthmaneBahri/Terminal-RPG-Engine.git
cd Terminal-RPG-Engine/ProjetPOO-Soussi-Elyabany-Bahri
python3 main.py
```

Consulte [Rules.md](Rules.md) pour le détail complet des touches (clavier AZERTY), objets et mécaniques.

---

### Context
- **Date:** March 2024
- **Stack:** Python 3 (Standard Library only)
- **License:** [MIT](LICENSE)
