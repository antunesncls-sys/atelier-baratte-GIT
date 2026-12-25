# Mettre en avant les guides sur construisez.fr

Deux modifications. Le fichier `index.html` de ce dossier est la page d'accueil en ligne
(version du 25/12/2026 à 19 h 43) avec les deux modifications déjà faites.
Si la page d'accueil a changé depuis, appliquez plutôt les deux morceaux ci-dessous.

## 1. Lien « Guides » dans le menu (sur toutes les pages)

Dans le `<nav class="mnav">`, entre « Le cabinet » et « Contact » :

```html
    <a href="./conseils/">Guides</a>
```

(Sur les pages des sous-dossiers, garder le même chemin que les autres liens du menu, par exemple `/conseils/`.)

## 2. Bloc « Nos guides gratuits » sur l'accueil

Dans la section `id="questions"` (chapitre 11), juste après la fermeture de `<div class="faq">` :

```html
    <div class="guides-home" id="guides" style="margin-top:clamp(48px,7vw,96px);">
      <p class="eyebrow rv">Nos guides gratuits</p>
      <h2 class="giant rv d1" style="font-size:clamp(34px,4.6vw,64px);margin-top:.15em;">Préparer votre dossier, <span class="acc">pièce par pièce.</span></h2>
      <p class="lede rv d2">Plans, notice, insertion, surfaces : ce que chaque pièce doit montrer, avec des exemples tirés de nos dossiers réels.</p>
      <div class="svcs"><a class="svc rv" href="./conseils/permis-de-construire-ia-chatgpt/"><b>Permis de construire et IA</b><span>Ce que ChatGPT fait bien, et ce qu'il ne sait pas faire.</span></a><a class="svc rv" href="./conseils/plan-de-masse-pcmi2-dp2/"><b>Plan de masse (PCMI2, DP2)</b><span>Le faire en 5 étapes, avec un exemple réel commenté.</span></a><a class="svc rv" href="./conseils/plan-de-coupe-pcmi3/"><b>Plan de coupe (PCMI3, DP3)</b><span>Ce qu'il doit montrer, les cotes attendues.</span></a><a class="svc rv" href="./conseils/notice-descriptive-pcmi4/"><b>Notice descriptive (PCMI4)</b><span>La rédiger sans retarder l'instruction.</span></a><a class="svc rv" href="./conseils/insertion-paysagere-pcmi6/"><b>Insertion paysagère (PCMI6)</b><span>Photomontage ou 3D : les erreurs fréquentes.</span></a><a class="svc rv" href="./conseils/surface-de-plancher-calcul/"><b>Surface de plancher</b><span>Ce qui compte, les déductions, un exemple chiffré.</span></a><a class="svc rv" href="./conseils/emprise-au-sol-calcul/"><b>Emprise au sol</b><span>Ce qui compte, ce qui est exclu, un exemple chiffré.</span></a><a class="svc rv" href="./conseils/cloture-portail-quelle-autorisation/"><b>Clôture et portail</b><span>Quand la déclaration préalable est obligatoire.</span></a><a class="svc rv" href="./conseils/facade-fenetres-quelle-autorisation/"><b>Façade et fenêtres</b><span>Fenêtres, velux, ravalement : quelle autorisation ?</span></a></div>
      <div class="actions rv"><a class="ghost" href="./conseils/">Tous les guides →</a></div>
    </div>
```

Il reprend les classes existantes du site (`eyebrow`, `giant`, `acc`, `lede`, `svcs`/`svc`, `ghost`) :
aucun CSS à ajouter.
