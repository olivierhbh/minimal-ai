# Réglages de Claude Desktop (connexion par clé API)

Cette page décrit les réglages à appliquer à une installation de Claude Desktop
déjà connectée avec une clé API. Elle ne contient aucun secret.

Version : 2026-12-31

## Les réglages

Ils sont dans le fichier `claude-desktop-config.json`, à côté de cette page.

| Réglage | Valeur | Effet |
|---|---|---|
| `inferenceModels` | Sonnet 5.6, Opus 5.6, Haiku 5.5 | Liste des modèles. Le premier est le modèle par défaut. |
| `defaultModelEffort` | `medium` | Effort du modèle par défaut. |
| `alwaysStartWithDefaultModel` | `true` | Chaque nouvelle conversation repart sur le modèle par défaut. |
| `allowedEgressHosts` | `["*"]` | Accès réseau ouvert pour les tâches : lecture de pages web, catalogues de plugins. Sans ce réglage, l'onglet Claude refuse toute lecture de page. |
| `builtinBrowserEnabled` | `true` | Navigateur intégré. |
| `builtinBrowserDefaultDomainPolicy` | `allow` | Tout Internet est accessible (recherches comprises). Règle commune à toutes les installations. Si `builtinBrowserAllowedDomains` est présent dans la configuration, le retirer. |
| `builtinBrowserSignInCodesEnabled` | `false` | Claude ne va pas chercher les codes de connexion dans les e-mails. |
| `skipApprovalsEnabled` | `false` | Pas de mode « sans aucune demande d'accord ». |
| `autoModeEnabled` | `true` | Mode Auto proposé dans l'onglet Claude. |
| `scheduledTasksEnabled` | `true` | Tâches planifiées. |
| `allowedPluginMarketplaces` | `olivierhbh/minimal-ai`, `anthropics/claude-plugins-official` | Catalogues de plugins proposés dans la page Plug-ins. La machine doit avoir git. |
| `organizationInstructions` | texte | Consignes ajoutées à toutes les conversations. |

## Où est la configuration

Dossier de l'application :

- macOS : `~/Library/Application Support/Claude-3p/`
- Windows : `%LOCALAPPDATA%\Claude-3p\`
- Linux : `~/.config/Claude-3p/`

Dans ce dossier, `configLibrary/_meta.json` donne `appliedId`.
Le fichier à modifier est `configLibrary/<appliedId>.json`.

## Marche à suivre

1. Lire `configLibrary/_meta.json`, puis le fichier de configuration appliqué.
2. Copier ce fichier dans `config-backups/` (dans le dossier de l'application,
   hors de `configLibrary/`), avec la date dans le nom.
3. Montrer à la personne la liste des réglages qui vont changer, et attendre son accord.
4. Ajouter ou remplacer uniquement les réglages du tableau ci-dessus.
   Laisser tout le reste tel quel. Le fichier doit rester un JSON valide.
5. Relire le fichier et confirmer chaque réglage.
6. Dire à la personne de quitter complètement Claude Desktop puis de le rouvrir :
   la configuration n'est lue qu'au lancement.

## Ce qu'il ne faut pas toucher

- `inferenceProvider`, `inferenceCredentialKind`, `inferenceAnthropicApiKey` :
  c'est la connexion. Ne pas les modifier, ne pas afficher leur valeur.
  Si `claude-desktop-config.json` contient ces clés, les ignorer.
- Aucun autre fichier du dossier de l'application.

## Vérifier après la relance

- Le sélecteur de modèles montre trois modèles, Sonnet en premier.
- « Auto » est proposé comme mode de permission dans l'onglet Claude.
- Le panneau « Browser » est disponible dans une tâche.
