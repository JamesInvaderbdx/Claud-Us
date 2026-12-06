# Claud'Us

**Claude Usage Widget** pour Windows : les limites de ton forfait Claude.ai (fenêtre 5 h, fenêtre 7 jours, crédits EXTRA) sur le Bureau, en temps réel.

[English version](README.md)

<p align="center">
  <img src="docs/screenshot.png" alt="Claud'Us, widget d'usage Claude sur le Bureau Windows" width="300"/>
</p>

---

## Ce que c'est

Claud'Us est un petit widget qui se pose sur le Bureau Windows et affiche en un coup d'œil l'état de ton forfait Claude.ai — sans ouvrir le navigateur.

Claude.ai (plan Pro/Max) limite l'usage sur deux fenêtres glissantes : **5 heures** et **7 jours**. Impossible de savoir où on en est sans aller fouiller dans les réglages. Claud'Us règle ça.

---

## Fonctionnalités

### Affichage en temps réel
| Indicateur | Description |
|---|---|
| **PLAN** | Plan actif : Pro · Max 5× · Max 20× |
| **5H** | Taux d'utilisation sur la fenêtre glissante de 5 heures |
| **7 JOURS** | Taux d'utilisation sur la fenêtre glissante de 7 jours |
| **EXTRA** | Crédits supplémentaires achetés (hors forfait), affichés en € |

Chaque indicateur inclut :
- une **barre de progression** caractère par caractère (`▓▓▓░░░░░░░`)
- le **pourcentage** exact
- l'**heure de réinitialisation** locale (`jj/mm HH:MM`)
- un **compte à rebours** dynamique (`dans 4h33m`) mis à jour toutes les 30 secondes sans appel réseau

### Crédits EXTRA
- Affichage `X.XX/YY EUR` (conversion automatique depuis les unités API)
- Détection automatique si les crédits sont **renouvelables** ou **non renouvelables**
- Si renouvelables : affichage du montant d'auto-recharge et du **compteur de recharges du mois**

### Interface
- Fenêtre **sans bordure**, toujours au premier plan, **transparence à 93%**
- **Draggable** (glisser depuis l'en-tête ou le corps)
- Positionnement automatique en **bas à droite** de l'écran au démarrage
- **Icône système** (system tray) avec menu : Afficher / Masquer / Reconfigurer / Quitter
- Bouton **⚙** pour reconfigurer les cookies sans relancer
- Bouton **⟳ REFRESH** pour forcer un rafraîchissement immédiat
- Rafraîchissement automatique toutes les **15 minutes**
- Cache local : affichage instantané au démarrage, même sans réseau

### Sécurité
- Les cookies sont stockés localement dans `~/.claudus_cookie.json`, en clair
- Ils ne sont envoyés qu'à claude.ai, à aucun serveur tiers (détails : [Ce que le programme fait de tes cookies](#ce-que-le-programme-fait-de-tes-cookies))
- Utilise `curl_cffi` (impersonation Chrome) pour contourner Cloudflare

---

## Installation

### Option 1 : télécharger l'exe (sans Python)

1. Va sur la page [Releases](https://github.com/JamesInvaderbdx/Claud-Us/releases) et télécharge `ClaudUs.exe` dans la dernière release.
2. Lance-le. L'exe n'est pas signé : Windows SmartScreen peut afficher un avertissement au premier lancement (« Informations complémentaires » puis « Exécuter quand même »).

Pour construire l'exe toi-même depuis les sources : `build.bat` (Python 3.10+ requis), résultat dans `dist\ClaudUs.exe`.

### Option 2 : depuis les sources

```bash
pip install -r requirements.txt
```

ou via le script fourni :

```bat
install.bat
```

---

## Configuration

Au premier lancement, Claud'Us demande deux cookies de session Claude.ai.

**Comment les obtenir :**

1. Ouvre [claude.ai](https://claude.ai) dans Chrome
2. `F12` → onglet **Application** → **Cookies** → `https://claude.ai`
3. Copie les valeurs de :
   - `sessionKey`
   - `cf_clearance`

Ces valeurs sont stockées dans `~/.claudus_cookie.json` et réutilisées à chaque démarrage.

> Pour les mettre à jour : clic sur **⚙** dans l'en-tête du widget.

---

## Lancement

```bat
claudus.bat
```

ou directement :

```bash
pythonw widget.py
```

---

## Ce que le programme fait de tes cookies

Le cookie `sessionKey` donne accès à ton compte claude.ai. Voici exactement ce qu'en fait le programme (tout est dans [`widget.py`](widget.py)) :

- **Stockage local, en clair.** La fenêtre de configuration écrit `sessionKey` et `cf_clearance` dans `~/.claudus_cookie.json` (`%USERPROFILE%\.claudus_cookie.json`), voir `save_cookies()`. Le fichier n'est pas chiffré : seule ta session Windows le protège.
- **Lecture au démarrage** par `load_cookies()`, puis conservation en mémoire.
- **Envoi uniquement à claude.ai.** `fetch_usage()` attache les deux cookies au domaine `claude.ai` et fait deux requêtes GET, rien d'autre :
  - `https://claude.ai/api/account` (forfait et identifiant d'organisation)
  - `https://claude.ai/api/organizations/{org_uuid}/usage` (chiffres d'usage)
- **Aucun autre serveur.** Pas de télémétrie, pas de service tiers. Les chiffres d'usage (pas les cookies) sont mis en cache dans `~/.claudus_cache.json`.

Pour les retirer : supprime `~/.claudus_cookie.json`, et déconnecte-toi de claude.ai dans le navigateur si tu veux mettre fin à la session elle-même.

Ces endpoints sont l'API interne de claude.ai, pas une API publique : ils peuvent changer sans préavis et casser le widget.

---

## Changelog

### v1.2 — Claud'Us
- Renommage du projet : **Claud'Us**
- Ajout de la ligne **EXTRA** : crédits supplémentaires hors forfait
  - Affichage en euros (`used / 200`)
  - Statut renouvelable / non renouvelable
  - Compteur de recharges automatiques du mois
- Correction de la conversion EUR (diviseur 200, pas 100)
- Positionnement fenêtre ajusté (offset bas/droite configurable)
- Fichiers cache/cookie renommés `~/.claudus_*`

### v1.1
- Compte à rebours en temps réel sur les resets (toutes les 30s, sans appel réseau)
- Bouton **⚙** de reconfiguration des cookies
- Icône system tray avec menu complet
- Fenêtre positionnée automatiquement en bas à droite au démarrage
- Cache local : affichage immédiat au démarrage depuis la dernière valeur connue

### v1.0
- Premier release public
- Widget overlay sans bordure, toujours au premier plan
- Affichage **5H** et **7 JOURS** avec barres de progression et pourcentages
- Heure de reset locale pour chaque fenêtre
- Rafraîchissement automatique toutes les 15 minutes
- Authentification par cookies `sessionKey` + `cf_clearance`
- Icône system tray basique

---

## Stack technique

- Python 3.10+
- `tkinter` / `customtkinter` — UI
- `curl_cffi` — requêtes HTTP avec impersonation Chrome (bypass Cloudflare)
- `pystray` — icône system tray
- `Pillow` — icône tray générée dynamiquement
- PyInstaller — build de l'exe Windows (`build.bat`, `.github/workflows/release.yml`)
- API interne `claude.ai` — endpoint `/api/organizations/{uuid}/usage`

---

## Code source

→ [github.com/JamesInvaderbdx/Claud-Us](https://github.com/JamesInvaderbdx/Claud-Us)

---

## Licence

Projet open source — usage libre.  
Fait avec ☕ par **eKLiD PiXL Production**  
[ko-fi.com/eklid](https://ko-fi.com/eklid)

<details>
<summary>Bannière</summary>

```
███████╗██╗  ██╗██╗     ██╗██████╗     ██████╗ ██╗██╗  ██╗██╗
██╔════╝██║ ██╔╝██║     ██║██╔══██╗    ██╔══██╗██║╚██╗██╔╝██║
█████╗  █████╔╝ ██║     ██║██║  ██║    ██████╔╝██║ ╚███╔╝ ██║
██╔══╝  ██╔═██╗ ██║     ██║██║  ██║    ██╔═══╝ ██║ ██╔██╗ ██║
███████╗██║  ██╗███████╗██║██████╔╝    ██║     ██║██╔╝ ██╗███████╗
╚══════╝╚═╝  ╚═╝╚══════╝╚═╝╚═════╝    ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝
                     · P R O D U C T I O N ·
```

---

```
 ██████╗██╗      █████╗ ██╗   ██╗██████╗ ██╗   ██╗███████╗
██╔════╝██║     ██╔══██╗██║   ██║██╔══██╗██║   ██║██╔════╝
██║     ██║     ███████║██║   ██║██║  ██║██║   ██║███████╗
██║     ██║     ██╔══██║██║   ██║██║  ██║╚██╗ ██╔╝╚════██║
╚██████╗███████╗██║  ██║╚██████╔╝██████╔╝ ╚████╔╝ ███████║
 ╚═════╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═════╝   ╚═══╝  ╚══════╝
```

</details>
