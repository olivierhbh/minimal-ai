# Installer Claude Desktop pour quelqu'un (clé API)

Durée : environ 20 minutes. À faire une fois, sur la machine de la personne.

État des essais : Mac essayé. Windows et Linux : commandes lues dans la doc, pas essayées.

## 1. Avant, sur ta console Anthropic

1. Crée un espace de travail (workspace) pour la personne :
   https://platform.claude.com/settings/workspaces
2. Crée une clé API dans cet espace. Range-la dans 1Password.
3. Mets un plafond mensuel sur cet espace (par exemple 50 $) :
   https://platform.claude.com/spending/spend-limits
4. Facultatif : bloque les modèles inutiles pour cet espace (limites à 0) :
   https://platform.claude.com/spending/rate-limits

## 2. Claude Desktop

1. Installe Claude Desktop.
   - Mac (macOS 14 ou plus) : https://claude.com/download
   - Windows (10 ou 11) : https://claude.ai/api/desktop/win32/x64/msix/latest/redirect
   - Linux (Ubuntu 22.04+, Debian 12+, bêta) : https://code.claude.com/docs/en/desktop-linux#install
2. Ouvre-le. À l'écran de connexion, choisis « Use your Claude API account » et colle la clé.
3. Vérifie qu'une question simple obtient une réponse, puis quitte l'appli.

## 3. Claude Code, le temps de l'installation

Claude Desktop ne peut pas modifier sa propre configuration. Claude Code le fait à sa place.

1. Installe Claude Code.
   - Mac, Linux : `curl -fsSL https://claude.ai/install.sh | bash`
   - Windows (PowerShell) : `irm https://claude.ai/install.ps1 | iex`
2. Récupère ce dépôt sur la machine (`git clone https://github.com/olivierhbh/minimal-ai`),
   ou copie le dossier `desktop-config/` par clé USB.
3. Lance `claude` dans le dossier du dépôt, avec la clé de la personne
   (variable `ANTHROPIC_API_KEY`), et demande :

   > Applique à Claude Desktop les réglages décrits dans desktop-config/SETUP.md.
   > Montre-moi les changements avant d'écrire.

   Sur Mac ou Linux avec Python, cette commande fait la même chose sans Claude Code :
   `python3 desktop-config/apply_settings.py desktop-config/claude-desktop-config.json`

## 4. Réglages propres à la personne

À ajuster dans `claude-desktop-config.json` avant d'appliquer, ou à demander à Claude Code :

- `builtinBrowserAllowedDomains` : ses messageries et les organismes qu'elle utilise.
  `exemple.fr` ne couvre que `www.exemple.fr` : ajoute `*.exemple.fr` pour les sous-domaines.
- `organizationInstructions` : la première phrase décrit la personne et ses besoins.

## 5. Dans Claude Desktop, après relance

1. Sélecteur de modèles : trois modèles, Sonnet en premier.
2. Page « Plugins » : ouvre « Model routing », clique « Add ».
   Le catalogue est un dépôt GitHub : la machine doit avoir git et un accès à ce dépôt.
3. Ouvre une tâche, puis le panneau « Browser » : la personne se connecte elle-même
   à ses messageries. Ses mots de passe ne passent pas par la conversation.
4. Crée son dossier de travail (par exemple `Documents/Administratif`) et choisis-le dans une tâche.
5. Essai : dépose deux documents dans le dossier et demande la liste des montants et des dates.

## 6. Vérifier

- Sur https://platform.claude.com/logs : la lecture des documents part sur Haiku,
  les questions difficiles sur Opus, le reste sur Sonnet.
- Un fichier `journal.md` apparaît dans son dossier après la première vraie tâche.

## 7. Ce qu'il faut lui apprendre

Une seule règle : un nouveau sujet, une nouvelle tâche.

## 8. Pour finir

- Ferme le terminal : la clé ne doit pas rester dans une commande ou un fichier.
- Claude Code peut rester (utile pour un dépannage) ou être retiré :
  - Mac, Linux : `rm -f ~/.local/bin/claude && rm -rf ~/.local/share/claude`
