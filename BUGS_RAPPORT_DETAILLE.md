# 🐛 RAPPORT DES BUGS VOLONTAIRES - TEST BREAKERS ESPORT
**Date de création :** 15 décembre 2025  
**Objectif :** Terrain de jeu pour testeurs débutants  
**Nombre total de bugs :** 15

---

## 📋 TABLE DES MATIÈRES
1. [Bugs Fonctionnels (6)](#bugs-fonctionnels)
2. [Bugs Tests aux Limites (3)](#bugs-tests-aux-limites)
3. [Bugs Performance/Stabilité (2)](#bugs-performance-stabilité)
4. [Bugs Contenu/Qualité (2)](#bugs-contenu-qualité)
5. [Bugs Accessibilité/UX (2)](#bugs-accessibilité-ux)
6. [Récapitulatif par page](#récapitulatif-par-page)

---

## ❌ BUGS FONCTIONNELS (6) {#bugs-fonctionnels}

### Bug #1 : Lien navigation "Actualités" mène vers mauvaise page
- **Catégorie :** Fonctionnel
- **Sévérité :** Moyenne
- **Localisation :** 
  - Fichier : `esport/templates/esport/base.html`
  - Ligne : ~36
  - Zone : Menu de navigation principal
- **Comment le déclencher :**
  1. Aller sur n'importe quelle page du site
  2. Cliquer sur "Actualités" dans le menu en haut
  3. Observer que la page affichée est celle des Matchs, pas des Actualités
- **Résultat attendu :** Redirection vers `/news/`
- **Résultat obtenu :** Redirection vers `/matches/`
- **Code bugué :**
  ```html
  <li><a href="{% url 'esport:matches' %}" class="nav-link">Actualités</a></li>
  ```

---

### Bug #2 : Bouton "Filtrer par jeu" ne fait rien
- **Catégorie :** Fonctionnel
- **Sévérité :** Moyenne
- **Localisation :**
  - Fichier : `esport/templates/esport/news_list.html`
  - Ligne : ~13
  - Zone : Boutons de filtre en haut de la page Actualités
- **Comment le déclencher :**
  1. Aller sur la page "Actualités"
  2. Accéder via l'URL : `http://127.0.0.1:8000/news/` (le lien du menu ne fonctionne pas à cause du bug #1)
  3. Observer les boutons "Filtrer par jeu" et "Trier par date"
  4. Cliquer sur le bouton "🔍 Filtrer par jeu"
  5. Observer qu'aucune action n'est déclenchée
- **Résultat attendu :** Menu de sélection de jeu ou filtrage des actualités
- **Résultat obtenu :** Rien ne se passe
- **Code bugué :**
  ```html
  <button class="btn btn-primary" onclick=""><i class="fas fa-filter"></i> Filtrer par jeu</button>
  ```

---

### Bug #3 : Bouton "Retour" sur pages rosters mène vers mauvaise page
- **Catégorie :** Fonctionnel
- **Sévérité :** Faible
- **Localisation :**
  - Fichier : `esport/templates/esport/game_detail.html`
  - Ligne : ~12
  - Zone : Sous le header de toutes les pages de rosters (Fortnite, LoL, Valorant)
- **Comment le déclencher :**
  1. Aller sur n'importe quelle page roster : 
     - `http://127.0.0.1:8000/game/fortnite/`
     - `http://127.0.0.1:8000/game/league-of-legends/`
     - `http://127.0.0.1:8000/game/valorant/`
  2. Cliquer sur le bouton "← Retour"
  3. Observer qu'on arrive sur la page Actualités au lieu de l'Accueil
- **Résultat attendu :** Redirection vers page d'accueil `/`
- **Résultat obtenu :** Redirection vers `/news/`

---

### Bug #4 : Formulaire "Postuler" (LoL) accepte caractères spéciaux incohérents
- **Catégorie :** Fonctionnel / Tests aux limites
- **Sévérité :** Moyenne
- **Localisation :**
  - Fichier : `esport/templates/esport/game_detail.html`
  - Ligne : ~50-65
  - Zone : Formulaire "Postuler pour l'équipe" sur la page League of Legends uniquement
- **Comment le déclencher :**
  1. Aller sur `http://127.0.0.1:8000/game/league-of-legends/`
  2. Descendre jusqu'au formulaire "Postuler pour l'équipe"
  3. Dans "Votre rang", saisir : `<script>alert('XSS')</script>`
  4. Dans "Rôle principal", saisir : `!@#$%^&*()_+`
  5. Cliquer sur "Envoyer candidature"
  6. Observer que le formulaire accepte tout sans validation
- **Résultat attendu :** Validation et refus des caractères spéciaux
- **Résultat obtenu :** Acceptation de tout contenu
- **Note :** Ce formulaire n'apparaît QUE sur la page League of Legends

---

### Bug #5 : Bouton "Afficher statistiques" (Valorant) affiche erreur JavaScript
- **Catégorie :** Fonctionnel / Stabilité
- **Sévérité :** Haute
- **Localisation :**
  - Fichier : `esport/templates/esport/game_detail.html`
  - Lignes : ~85 (bouton) et ~155-163 (script)
  - Zone : Section matchs de la page Valorant uniquement
- **Comment le déclencher :**
  1. Aller sur `http://127.0.0.1:8000/game/valorant/`
  2. Descendre jusqu'à la section "Matchs Récents"
  3. Cliquer sur le bouton "📊 Afficher statistiques détaillées"
  4. Observer l'apparition d'une alerte avec le message "Erreur JavaScript : Impossible de charger les statistiques"
- **Résultat attendu :** Affichage du panneau de statistiques
- **Résultat obtenu :** Popup d'erreur JavaScript, le panneau ne s'affiche pas
- **Code bugué :**
  ```javascript
  function showPlayerStats() {
      alert('Erreur JavaScript : Impossible de charger les statistiques');
      return false;
  }
  ```
- **Note :** Ce bouton n'apparaît QUE sur la page Valorant. L'alerte est visible sur mobile et desktop.

---

### Bug #6 : Lien Discord dans le footer mène vers erreur 404
- **Catégorie :** Fonctionnel
- **Sévérité :** Moyenne
- **Localisation :**
  - Fichier : `esport/templates/esport/base.html`
  - Ligne : ~54
  - Zone : Footer, présent sur toutes les pages
- **Comment le déclencher :**
  1. Aller sur n'importe quelle page du site
  2. Descendre jusqu'au footer
  3. Cliquer sur l'icône Discord (deuxième icône sociale)
  4. Observer l'ouverture d'un nouvel onglet avec erreur 404
- **Résultat attendu :** Redirection vers serveur Discord valide
- **Résultat obtenu :** Page `https://discord.gg/broken-invite-404` avec erreur "Invite invalide"
- **Code bugué :**
  ```html
  <a href="https://discord.gg/broken-invite-404" target="_blank" class="social-link">
  ```

---

## ⚠️ BUGS TESTS AUX LIMITES (3) {#bugs-tests-aux-limites}

### Bug #7 : Champ "Âge" accepte valeurs négatives et aberrantes
- **Catégorie :** Tests aux limites
- **Sévérité :** Moyenne
- **Localisation :**
  - Fichier : `esport/templates/esport/contact.html`
  - Ligne : ~35-38
  - Zone : Formulaire de contact
- **Comment le déclencher :**
  1. Aller sur `http://127.0.0.1:8000/contact/`
  2. Dans le champ "Âge", saisir `-25` ou `999999`
  3. Observer que la valeur est acceptée (pas de validation min/max)
- **Résultat attendu :** Validation avec min="0" max="120"
- **Résultat obtenu :** Accepte n'importe quelle valeur numérique
- **Code bugué :**
  ```html
  <input type="number" id="age" name="age" class="form-input">
  <!-- Manque: min="0" max="120" -->
  ```

---

### Bug #8 : Champ commentaire "Fortnite" sans limite de longueur
- **Catégorie :** Tests aux limites
- **Sévérité :** Faible
- **Localisation :**
  - Fichier : `esport/templates/esport/game_detail.html`
  - Ligne : ~53-95
  - Zone : Section commentaires sur la page Fortnite
- **Comment le déclencher :**
  1. Aller sur `http://127.0.0.1:8000/game/fortnite/`
  2. Descendre jusqu'à la section "💬 Commentaires des fans"
  3. Observer les 3 commentaires déjà affichés (GamerPro42, FortniteFan, NovaSupporter)
  4. Dans le formulaire "✍️ Ajouter un commentaire"
  5. Dans le champ "Votre message de soutien", copier-coller un texte de 5000+ caractères
  6. Observer que le textarea s'agrandit démesurément et accepte tout sans limite
- **Résultat attendu :** Limite maxlength="500" et validation empêchant les textes trop longs
- **Résultat obtenu :** Aucune limite, le textarea peut devenir gigantesque et casser la mise en page
- **Code bugué :**
  ```html
  <textarea id="comment-text" class="form-input" rows="4"></textarea>
  <!-- Manque: maxlength="500" -->
  ```
- **Note :** Cette section complète avec commentaires existants + formulaire n'apparaît QUE sur la page Fortnite

---

### Bug #9 : Champ "Message" du formulaire contact sans limite
- **Catégorie :** Tests aux limites
- **Sévérité :** Moyenne
- **Localisation :**
  - Fichier : `esport/templates/esport/contact.html`
  - Ligne : ~48-50
  - Zone : Textarea du formulaire de contact
- **Comment le déclencher :**
  1. Aller sur `http://127.0.0.1:8000/contact/`
  2. Dans le champ "Message", copier-coller un texte de 10000+ caractères
  3. Observer que tout est accepté et peut déformer la page
- **Résultat attendu :** Limite maxlength="1000" par exemple
- **Résultat obtenu :** Aucune limite
- **Code bugué :**
  ```html
  <textarea id="message" name="message" rows="6" class="form-input"></textarea>
  <!-- Manque: maxlength="1000" -->
  ```

---

## 🐢 BUGS PERFORMANCE / STABILITÉ (2) {#bugs-performance-stabilité}

### Bug #10 : Page "Matchs" charge lentement (délai artificiel 3s)
- **Catégorie :** Performance
- **Sévérité :** Haute
- **Localisation :**
  - Fichier : `esport/templates/esport/matches.html`
  - Ligne : ~104-115
  - Zone : Script en bas de page
- **Comment le déclencher :**
  1. Aller sur `http://127.0.0.1:8000/matches/`
  2. Observer que le contenu principal (liste des matchs) n'apparaît qu'après 3 secondes
  3. Pendant ce temps, la page semble "vide" ou "cassée"
- **Résultat attendu :** Affichage instantané du contenu
- **Résultat obtenu :** Délai de 3 secondes avant affichage
- **Impact utilisateur :** Impression que la page ne fonctionne pas
- **Code bugué :**
  ```javascript
  setTimeout(function() {
      content.style.opacity = '1';
  }, 3000); // 3 secondes de délai
  ```

---

### Bug #11 : Message de succès affiché même si formulaire vide
- **Catégorie :** Fonctionnel / Stabilité
- **Sévérité :** Haute
- **Localisation :**
  - Fichier : `esport/views.py`
  - Ligne : ~58-64
  - Zone : Fonction contact()
- **Comment le déclencher :**
  1. Aller sur `http://127.0.0.1:8000/contact/`
  2. **NE PAS** remplir aucun champ du formulaire
  3. Cliquer directement sur le bouton "Acheter" (bug #12)
  4. Observer le message vert : "Votre message a été envoyé avec succès !"
  5. Alors qu'aucune donnée n'a été validée ni enregistrée
- **Résultat attendu :** Validation du formulaire, message d'erreur si vide
- **Résultat obtenu :** Message de succès erroné
- **Code bugué :**
  ```python
  if request.method == 'POST':
      # Pas de validation !
      messages.success(request, 'Votre message a été envoyé avec succès !')
  ```

---

## ✍️ BUGS CONTENU / QUALITÉ (2) {#bugs-contenu-qualité}

### Bug #12 : Fautes d'orthographe multiples sur page d'accueil
- **Catégorie :** Contenu
- **Sévérité :** Faible (mais visible)
- **Localisation :**
  - Fichier : `esport/templates/esport/home.html`
  - Lignes : ~11 et ~28-31
  - Zone : Hero section et section "À Propos"
- **Comment les trouver :**
  1. Aller sur `http://127.0.0.1:8000/`
  2. Observer la section hero (en haut) :
     - ❌ "Multigamming" au lieu de "Multigaming"
     - ❌ "Compétision" au lieu de "Compétition"
  3. Descendre à la section "À Propos de Nous" :
     - ❌ "multigamming" au lieu de "multigaming"
     - ❌ "profesionnelle" au lieu de "professionnelle"
     - ❌ "présent" au lieu de "présents"
- **Total :** 5 fautes d'orthographe sur la même page
- **Phrases concernées :**
  ```
  "Équipe Esport Multigamming de Compétision"
  "équipe esport multigamming profesionnelle"
  "Nous sommes présent sur..."
  ```

---

### Bug #13 : Bouton "Acheter" sur formulaire de contact gratuit
- **Catégorie :** Contenu / UX
- **Sévérité :** Moyenne
- **Localisation :**
  - Fichier : `esport/templates/esport/contact.html`
  - Ligne : ~53
  - Zone : Bouton de soumission du formulaire
- **Comment le trouver :**
  1. Aller sur `http://127.0.0.1:8000/contact/`
  2. Observer le bouton de soumission du formulaire
  3. Constater qu'il est libellé "Acheter" au lieu de "Envoyer"
- **Résultat attendu :** Bouton "Envoyer" ou "Soumettre"
- **Résultat obtenu :** Bouton "Acheter" (incohérent pour un formulaire de contact)
- **Impact :** Confusion utilisateur, impression d'un site e-commerce
- **Code bugué :**
  ```html
  <button type="submit" class="btn btn-primary">Acheter</button>
  ```

---

## 👁️ BUGS ACCESSIBILITÉ / UX (2) {#bugs-accessibilité-ux}

### Bug #14 : Contraste insuffisant sur les labels du formulaire
- **Catégorie :** Accessibilité (WCAG)
- **Sévérité :** Moyenne
- **Localisation :**
  - Fichier : `static/css/style.css`
  - Ligne : ~1116-1121
  - Zone : Styles des labels de formulaire
- **Comment le détecter :**
  1. Aller sur `http://127.0.0.1:8000/contact/`
  2. Observer les labels du formulaire ("Nom complet", "Email", etc.)
  3. Utiliser un outil de vérification de contraste (ex: Wave, Lighthouse)
  4. Constater que le ratio de contraste est de ~3.5:1 (minimum requis : 4.5:1)
- **Problème :** Couleur `#3a3f5a` sur fond `#0a0e27` = mauvais contraste
- **Impact :** Difficulté de lecture pour malvoyants
- **Code bugué :**
  ```css
  .form-group label {
      color: #3a3f5a; /* Trop proche du fond sombre */
  }
  ```
- **Test visuel :** Les labels sont difficilement lisibles

---

### Bug #15 : Lien "Rejoindre l'équipe" sans soulignement
- **Catégorie :** Accessibilité / UX
- **Sévérité :** Faible
- **Localisation :**
  - Fichier : `static/css/style.css`
  - Ligne : ~1002-1006
  - Zone : Styles des liens du footer
- **Comment le détecter :**
  1. Aller sur n'importe quelle page du site
  2. Descendre jusqu'au footer
  3. Dans la section "Contact", observer le lien "Rejoindre l'équipe"
  4. Constater qu'il n'est identifiable QUE par sa couleur (pas de soulignement)
- **Problème :** Non conforme WCAG (liens doivent être identifiables sans la couleur)
- **Impact :** Daltoniens ne peuvent pas distinguer le lien du texte normal
- **Code bugué :**
  ```css
  .footer-links a {
      text-decoration: none; /* Pas d'indicateur visuel autre que la couleur */
  }
  ```

---

## 📍 RÉCAPITULATIF PAR PAGE {#récapitulatif-par-page}

### 🏠 Page Accueil (`/`)
- ✅ Bug #1 : Lien "Actualités" dans navbar (menu)
- ✅ Bug #12 : 5 fautes d'orthographe dans les textes
- ✅ Bug #13 : Lien Discord cassé (footer)
- ✅ Bug #15 : Lien "Rejoindre l'équipe" sans soulignement (footer)

### 🎮 Page Fortnite (`/game/fortnite/`)
- ✅ Bug #3 : Bouton "Retour" mène vers Actualités
- ✅ Bug #8 : Formulaire commentaire sans limite de caractères

### ⚔️ Page League of Legends (`/game/league-of-legends/`)
- ✅ Bug #3 : Bouton "Retour" mène vers Actualités
- ✅ Bug #4 : Formulaire "Postuler" accepte caractères spéciaux

### 🔫 Page Valorant (`/game/valorant/`)
- ✅ Bug #3 : Bouton "Retour" mène vers Actualités
- ✅ Bug #5 : Bouton "Statistiques" affiche alerte d'erreur JS

### 📰 Page Actualités (`/news/`)
- ✅ Bug #2 : Bouton "Filtrer par jeu" ne fait rien
- ❌ ~~Bug #8 : Champ recherche sans limite~~ (déplacé sur Fortnite)

### 🏆 Page Matchs (`/matches/`)
- ✅ Bug #10 : Délai artificiel de 3 secondes au chargement

### 📧 Page Contact (`/contact/`)
- ✅ Bug #7 : Champ "Âge" accepte valeurs négatives
- ✅ Bug #9 : Textarea "Message" sans limite
- ✅ Bug #11 : Message de succès même si formulaire vide
- ✅ Bug #13 : Bouton "Acheter" au lieu de "Envoyer"
- ✅ Bug #14 : Labels avec mauvais contraste

### 🔧 Éléments présents sur toutes les pages
- ✅ Bug #1 : Menu de navigation (navbar)
- ✅ Bug #6 : Lien Discord dans footer
- ✅ Bug #15 : Lien footer sans soulignement

---

## 🎯 GUIDE DE TEST RAPIDE

### Parcours testeur débutant recommandé :

1. **Navigation** (5 min)
   - Tester tous les liens du menu → Bug #1
   - Tester les liens sociaux du footer → Bug #6

2. **Page d'accueil** (3 min)
   - Lire attentivement les textes → Bug #12

3. **Pages rosters** (10 min)
   - Tester le bouton "Retour" sur chaque jeu → Bug #3
   - Sur Fortnite : tester le formulaire de commentaire avec texte très long → Bug #8
   - Sur LoL : tester le formulaire de recrutement avec caractères spéciaux → Bug #4
   - Sur Valorant : cliquer sur "Afficher statistiques" → Bug #5 (alerte visible)

4. **Page Actualités** (3 min)
   - Cliquer sur le bouton "Filtrer par jeu" → Bug #2
   - ~~Essayer la barre de recherche → Bug #2~~
   - ~~Tester avec texte très long → Bug #8~~

5. **Page Matchs** (2 min)
   - Observer le temps de chargement → Bug #10

6. **Page Contact** (10 min)
   - Envoyer formulaire complètement vide → Bug #11
   - Tester âge avec -50 ou 999 → Bug #7
   - Tester message avec 10000 caractères → Bug #9
   - Observer le bouton d'envoi → Bug #13
   - Vérifier contraste des labels (outil ou à l'œil) → Bug #14

7. **Accessibilité** (3 min)
   - Footer : observer les liens → Bug #15

**Temps total estimé : ~40 minutes pour trouver les 15 bugs**

---

## 📊 STATISTIQUES

| Type de bug | Nombre | % |
|-------------|--------|---|
| Fonctionnel | 6 | 40% |
| Tests aux limites | 3 | 20% |
| Performance/Stabilité | 2 | 13% |
| Contenu/Qualité | 2 | 13% |
| Accessibilité/UX | 2 | 13% |
| **TOTAL** | **15** | **100%** |

### Répartition par difficulté de détection :

| Difficulté | Bugs concernés | Nombre |
|------------|----------------|--------|
| ⭐ Facile | #1, #2, #3, #6, #10, #12, #13 | 7 |
| ⭐⭐ Moyen | #4, #5, #7, #8, #9, #11 | 6 |
| ⭐⭐⭐ Difficile | #14, #15 | 2 |

---

## ✅ CHECKLIST POUR LES TESTEURS

```
Navigation :
[ ] Bug #1 - Lien Actualités incorrect
[ ] Bug #6 - Lien Discord cassé

Page Accueil :
[ ] Bug #12 - Fautes d'orthographe

Rosters (3 pages) :
[ ] Bug #3 - Bouton Retour incorrect (sur chaque jeu)
[ ] Bug #4 - Formulaire LoL sans validation
[ ] Bug #5 - Alerte erreur JS Valorant
[ ] Bug #8 - Champ commentaire Fortnite illimité

Actualités :
[ ] Bug #2 - Bouton "Filtrer par jeu" inactif

Matchs :
[ ] Bug #10 - Chargement lent (3s)

Contact :
[ ] Bug #7 - Âge accepte valeurs négatives
[ ] Bug #9 - Message sans limite
[ ] Bug #11 - Succès si formulaire vide
[ ] Bug #13 - Bouton "Acheter"
[ ] Bug #14 - Mauvais contraste labels

Accessibilité :
[ ] Bug #15 - Lien sans soulignement
```

---

**Note finale :** Tous ces bugs sont volontaires et facilement détectables par des tests manuels basiques. Ils sont répartis sur l'ensemble du site pour offrir une expérience de test complète et pédagogique. 🎓
