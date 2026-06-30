# RIHAB SCHOOL - Logiciel de Gestion Scolaire (Local / Offline)

Application **100% locale** pour PC Windows. Fonctionne **sans internet**.
Base de donnees **SQLite** stockee sur le disque.

---

## Utilisation (executable)

1. Ouvrez le dossier `release/`
2. Double-cliquez sur **`RIHAB_SCHOOL.exe`**
3. L'application s'ouvre dans une fenetre native (aucun navigateur externe requis)

### Donnees locales

Toutes les donnees sont dans le dossier **`RIHAB_SCHOOL_Data/`** (a cote de l'exe) :

| Fichier / Dossier | Contenu |
|-------------------|---------|
| `rihab_school.db` | Base SQLite (etudiants, paiements, etc.) |
| `uploads/photos/` | Photos des etudiants |
| `backups/` | Sauvegardes automatiques |

> Copiez **RIHAB_SCHOOL.exe** + **RIHAB_SCHOOL_Data** ensemble pour deplacer ou sauvegarder le logiciel.

### Comptes par defaut

| Role | Utilisateur | Mot de passe |
|------|-------------|--------------|
| Admin Technique | admin | admin123 |
| Secretaire | secretaire | secret123 |
| Comptable | comptable | compta123 |

---

## Reconstruire l'executable

```bat
build.bat
```

Ou manuellement :

```bat
python build.py
```

Le resultat est dans `release/RIHAB_SCHOOL.exe` (~35 Mo).

---

## Mode developpement (sans .exe)

### Option A - Application desktop (recommande)

```bat
RIHAB_SCHOOL.bat
```

### Option B - Backend + Frontend separes

```bat
start-backend.bat
start-frontend.bat
```

Puis ouvrir http://localhost:5173

---

## Fonctionnalites

- Inscription etudiants (Lycee / CEM, filieres dynamiques)
- Matieres et filieres configurables (aucune donnee codee en dur)
- Remises en pourcentage, calcul automatique
- Cartes etudiants avec QR Code
- Presences par scan QR (P / R / A / En attente)
- Logique groupes multiples (lundi/mardi)
- Paiements et comptabilite (revenus, depenses, salaires, benefices)
- Emplois du temps, professeurs, groupes
- Exports Excel et PDF
- Notifications WhatsApp (optionnel, desactive par defaut en mode offline)
- Sauvegardes SQLite depuis l'administration

---

## Architecture technique

```
FZA3A/
├── release/
│   ├── RIHAB_SCHOOL.exe      ← Logiciel a distribuer
│   └── RIHAB_SCHOOL_Data/    ← Donnees SQLite
├── backend/
│   ├── desktop.py            ← Lanceur fenetre native
│   ├── app/                  ← API FastAPI + SQLite
│   └── static/               ← Interface web embarquee
├── frontend/                 ← Code source React
├── build.bat                 ← Creer l'exe
└── RIHAB_SCHOOL.bat          ← Lancer en mode dev
```

| Composant | Technologie |
|-----------|-------------|
| Interface | React + Tailwind (embarquee dans l'exe) |
| Moteur | Python FastAPI + Uvicorn |
| Fenetre | PyWebView (Edge WebView2, local) |
| Base de donnees | SQLite |
| Packaging | PyInstaller |

---

## Prerequis Windows

- Windows 10 / 11
- **WebView2 Runtime** (preinstalle sur la plupart des PC Windows 11)
- Aucune connexion internet requise pour l'utilisation

---

## WhatsApp (optionnel)

Pour activer les notifications WhatsApp, creer `RIHAB_SCHOOL_Data/.env` :

```
WHATSAPP_ENABLED=true
WHATSAPP_API_URL=https://votre-api.com/send
WHATSAPP_API_TOKEN=votre_token
```

Sans configuration, les messages sont enregistres localement sans envoi.
