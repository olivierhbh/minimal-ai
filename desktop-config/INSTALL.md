# Installer Claude Desktop pour quelqu'un (clé API)

Durée : environ 30 minutes. À faire une fois, sur la machine de la personne.

État des essais : réglages et plugin essayés sur Mac. Linux et Windows : lus dans la doc, pas essayés.

## 1. Avant, sur ta console Anthropic

1. Crée un espace de travail (workspace) pour la personne :
   https://platform.claude.com/settings/workspaces
2. Crée une clé API dans cet espace. Range-la dans 1Password.
3. Mets un plafond mensuel sur cet espace (par exemple 50 $) :
   https://platform.claude.com/spending/spend-limits
4. Facultatif : bloque les modèles inutiles pour cet espace (limites à 0) :
   https://platform.claude.com/spending/rate-limits

## 2. Vérifier la machine (Linux)

- Distribution : Ubuntu 22.04 ou plus, ou Debian 12 ou plus. Fedora et Arch ne sont pas pris en charge.
  Les dérivées d'Ubuntu (Linux Mint 22, basée sur Ubuntu 24.04) ne sont pas testées par l'éditeur :
  la doc dit qu'elles « peuvent marcher ».
- Mémoire : 8 Go au minimum, 16 Go conseillés. Disque : 25 Go libres.
- Virtualisation activée dans le BIOS. Les tâches tournent dans une machine virtuelle (KVM).
  Sans elle, Claude ne peut ni lancer de commandes ni créer de fichiers Word, Excel ou PDF.
- Un trousseau de clés (GNOME Keyring ou KWallet). Sans lui, la clé API reste en clair
  et la connexion est redemandée à chaque lancement. Si besoin : `sudo apt install gnome-keyring`
- git : `sudo apt install git`

## 3. Installer Claude Desktop (Linux)

```
sudo apt install curl gnupg
sudo curl -fsSLo /usr/share/keyrings/claude-desktop-archive-keyring.asc https://downloads.claude.ai/claude-desktop/key.asc
gpg --show-keys /usr/share/keyrings/claude-desktop-archive-keyring.asc
echo "deb [arch=amd64,arm64 signed-by=/usr/share/keyrings/claude-desktop-archive-keyring.asc] https://downloads.claude.ai/claude-desktop/apt/stable stable main" | sudo tee /etc/apt/sources.list.d/claude-desktop.list
sudo apt update && sudo apt install claude-desktop
sudo usermod -aG kvm $USER
```

- La commande `gpg` doit afficher une seule empreinte : `31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE`.
- Après `usermod`, ferme la session et rouvre-la.
- Sur Linux, l'appli ne se met pas à jour seule : `sudo apt update && sudo apt upgrade`.

Autres systèmes :
- Mac (macOS 14 ou plus) : https://claude.com/download
- Windows (10 ou 11) : https://claude.ai/api/desktop/win32/x64/msix/latest/redirect

## 4. Se connecter avec la clé

1. Ouvre Claude Desktop. Ne crée pas de compte Anthropic.
2. À l'écran de connexion, choisis « Use your Claude API account » et colle la clé.
   Si ce lien n'apparaît pas : menu ☰ en haut à gauche, Help, Troubleshooting,
   Enable Developer Mode, puis Developer, Configure Third-Party Inference…,
   fournisseur « Claude API », colle la clé, Apply Changes.
3. Vérifie qu'une question simple obtient une réponse, puis quitte l'appli.

## 5. Appliquer les réglages

Claude Desktop ne peut pas modifier sa propre configuration : un outil extérieur le fait.

Sur Linux (Python est déjà là) :

```
git clone https://github.com/olivierhbh/minimal-ai
python3 minimal-ai/desktop-config/apply_settings.py
```

Colle une ligne à la fois : une longue commande peut être coupée au collage.

Avant de lancer, change la première phrase de `organizationInstructions` dans
`claude-desktop-config.json` si elle ne décrit pas la personne.

Sur Mac sans Python, ou sur Windows : installe Claude Code
(`curl -fsSL https://claude.ai/install.sh | bash`, ou sous PowerShell
`irm https://claude.ai/install.ps1 | iex`), lance `claude` dans le dossier du dépôt
avec la clé (`ANTHROPIC_API_KEY`), et demande :

> Applique à Claude Desktop les réglages décrits dans desktop-config/SETUP.md.
> Montre-moi les changements avant d'écrire.

Si les réglages ne sont pas pris en compte sur Linux, la doc prévoit un fichier
`/etc/claude-desktop/managed-settings.json` (propriétaire root). Attention : avec ce fichier,
les réglages locaux, connexion comprise, sont ignorés.

## 6. Dans Claude Desktop, après relance

1. Sélecteur de modèles : trois modèles, Sonnet en premier.
2. Page « Plugins » : ouvre « Model routing », clique « Add ».
3. Ouvre une tâche, puis le panneau « Browser » : la personne se connecte elle-même
   à ses messageries.
4. Crée son dossier de travail (par exemple `Documents/Administratif`) et choisis-le dans une tâche.
5. Essai : dépose deux documents dans le dossier et demande la liste des montants et des dates.

## 7. Vérifier

- Sur https://platform.claude.com/logs : la lecture des documents part sur Haiku,
  les questions difficiles sur Opus, le reste sur Sonnet.
- Un fichier `journal.md` apparaît dans son dossier après la première vraie tâche.

## 8. Ce qu'il faut lui apprendre

Une seule règle : un nouveau sujet, une nouvelle tâche.

## 9. Pour finir

- Ferme le terminal : la clé ne doit pas rester dans une commande ou un fichier.
- Si Claude Code a été installé, il peut rester (dépannage) ou être retiré :
  `rm -f ~/.local/bin/claude && rm -rf ~/.local/share/claude`
