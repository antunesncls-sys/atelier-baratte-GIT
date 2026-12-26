#!/usr/bin/env python3
"""Génère le site statique JMC Couverture.

Usage : python3 _build/build.py   (depuis le dossier jmc-couverture/)

Les pages gardent les URL de l'ancien site (/charpente/, /couverture/, ...)
pour conserver le référencement acquis. Chaque page sort dans <slug>/index.html.
"""
import hashlib
import json
import re
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jmccouverture.com"
TODAY = date.today().isoformat()
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
MAJ = f"{MOIS[date.today().month - 1]} {date.today().year}"
INDEXNOW_KEY = "2cb1b4450151a629a3a7626e101b0c99"
_PAGE = {}
FAQ_REG = []
PAGES_META = []
# Version de la feuille de style (empreinte du contenu) : force le rechargement après chaque modification
CSS_VER = hashlib.md5((ROOT / "assets" / "style.css").read_bytes()).hexdigest()[:8]

BIZ = {
    "name": "JMC Couverture",
    "legal": "Société JMC",
    "phone": "01 64 21 38 37",
    "phone_intl": "+33164213837",
    "email": "contact@jmccouverture.com",
    "street": "97 rue Charles Van Wyngene",
    "zip": "77181",
    "city": "Courtry",
    # Fiche Google Business Profile (kgmid /g/11y2n5k3zl)
    "gbp": "https://www.google.com/search?kgmid=/g/11y2n5k3zl&q=JMC+COUVERTURE",
    # Adresse du compte Instagram (ex. "https://www.instagram.com/xxx/") : les liens s'affichent dès qu'elle est renseignée
    "instagram": "https://www.instagram.com/jmc.couverture/",
    "facebook": "https://www.facebook.com/p/Jmccouverture-61562122535882/",
    "tiktok": "https://www.tiktok.com/@jmc.couverture",
    # Associations et clubs soutenus localement
    "partenaires": [("CS Courtry Académie", "club de football de Courtry", "https://www.facebook.com/p/CS-Courtry-Acad%C3%A9mie-100083151285677/")],
    "rating": "4,9",
    "reviews_count": 32,
    "lat": 48.91026,
    "lng": 2.60351,
    # Lien qui ouvre directement les avis Google
    "reviews": "https://www.google.com/search?q=JMC+COUVERTURE&si=APenkKm7iecQ4G6P-TsbSMFKIQtv3EFIqRAFw-i8uEbk55Z-_z7JmPqeUzDTnHoL-AHEND9IN_pJEkKMpBT7mre-X88bywTgDYzOnAFZNhQvQbswAGrB0L0%3D&uds=AJ5uw18ugXvqDbJNSvbGMdx0hJ41f-qXCR4HVoYBDPpyUtSRzRQhwkfQHV7Yrf4TO3LhXsXsXmx4pMpHqnqoZqW14LzyjpwDXQvPJj37nIfjRU76yoYsoIg",
}

CITIES = [
    "Saint-Maur-des-Fossés", "Nogent-sur-Marne", "Le Perreux-sur-Marne", "Vincennes", "Saint-Mandé",
    "Bry-sur-Marne", "Joinville-le-Pont", "Le Raincy", "Lagny-sur-Marne", "Ozoir-la-Ferrière",
    "Bussy-Saint-Georges", "Gretz-Armainvilliers", "Lésigny", "Ferrières-en-Brie", "Serris",
    "Thorigny-sur-Marne", "Fontainebleau", "Courtry", "Chelles", "Le Pin", "Claye-Souilly",
    "Villemomble", "Gagny", "Paris",
]

FOOTER_CITIES = {"Saint-Maur-des-Fossés", "Nogent-sur-Marne", "Le Perreux-sur-Marne", "Neuilly-sur-Seine",
                 "Saint-Cloud", "Fontainebleau", "Lagny-sur-Marne"}

DEPTS = ("Paris", "Seine-et-Marne", "Essonne", "Hauts-de-Seine", "Seine-Saint-Denis", "Val-de-Marne", "Val-d'Oise")

SAVOIR_FAIRE = [
    ("/toiture-tuile/", "Toiture en tuiles"),
    ("/debord-de-toit-sous-face-finitions/", "Débords de toit et finitions"),
    ("/auvent-marquise-sur-mesure/", "Auvents sur mesure"),
    ("/chien-assis-lucarne/", "Chien-assis et lucarnes"),
    ("/toiture-mansardee-brisis-terrasson/", "Toiture mansardée"),
    ("/cheneau-noue-zinc/", "Chéneaux et noues en zinc"),
    ("/souche-cheminee-solin-abergement/", "Souche de cheminée"),
    ("/etancheite-toiture-terrasse/", "Étanchéité toiture terrasse"),
    ("/toiture-avant-panneaux-photovoltaiques/", "Toiture avant photovoltaïque"),
    ("/fenetre-de-toit-velux-lucarnes/", "Pose de VELUX"),
    ("/couverture-zinc-bardage/", "Zinc joint debout et bardage"),
]

NAV = [
    ("/renovation-toiture/", "Rénovation"),
    ("/isolation-toiture/", "Isolation"),
    ("/toiture-maison-neuve/", "Maison neuve"),
    ("/couverture-zinc-bardage/", "Couverture zinc"),
    ("/toiture-tuile/", "Tuiles"),
    ("/couvreur-copropriete-syndic/", "Copropriétés"),
    ("/nos-references/", "Réalisations"),
]

# ---------------------------------------------------------------- icônes SVG
ICON = {
    "roof": '<svg viewBox="0 0 24 24" fill="none" stroke="#d41d22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12 12 4l10 8"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>',
    "beam": '<svg viewBox="0 0 24 24" fill="none" stroke="#d41d22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 20 12 5l9 15"/><path d="M7 13h10"/><path d="M12 5v15"/></svg>',
    "drop": '<svg viewBox="0 0 24 24" fill="none" stroke="#d41d22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6h18v3a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3z"/><path d="M17 12v9"/><path d="M15 21h4"/></svg>',
    "alert": '<svg viewBox="0 0 24 24" fill="none" stroke="#d41d22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 2 20h20z"/><path d="M12 10v4"/><path d="M12 17h.01"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="#d41d22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>',
    "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="#d41d22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 19c9 0 14-6 14-15C10 4 5 9 5 19z"/><path d="M5 19 13 11"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="#d41d22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="#d41d22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h9l4 4v14H6z"/><path d="M9 12h6M9 16h6"/></svg>',
}
HERO_ART = ('<svg class="hero-art" viewBox="0 0 400 260" aria-hidden="true"><path d="M10 150 200 20l190 130" fill="none" '
            'stroke="#fff" stroke-width="14"/><path d="M50 130v120h300V130" fill="none" stroke="#fff" stroke-width="10"/>'
            '<path d="M280 70V20h40v80" fill="none" stroke="#fff" stroke-width="10"/></svg>')


# ---------------------------------------------------------------- photos
# Déposer les fichiers dans assets/photos/ avec ces noms (jpg, jpeg, webp ou png) puis relancer le build :
# chaque photo n'est intégrée que si le fichier existe.
PHOTOS = {
    "drone": ("toiture-ardoise-lucarnes-zinc-vue-drone-jmc",
              "Vue aérienne d'une toiture en ardoise avec trois lucarnes habillées de zinc, en finition sous échafaudage par JMC Couverture en Île-de-France",
              "Toiture en ardoise et lucarnes en zinc, chantier JMC vu du ciel."),
    "mansarde": ("toiture-mansardee-lucarnes-zinc-jmc",
                 "Maison bourgeoise rénovée en Île-de-France : toiture mansardée en ardoise et lucarnes en zinc réalisées par JMC Couverture",
                 "Maison bourgeoise : toiture mansardée en ardoise et lucarnes en zinc."),
    "meuliere": ("maison-meuliere-toiture-tuiles-faitage-jmc",
                 "Maison en pierre meulière avec couverture en tuiles terre cuite et zinguerie, panneau de chantier JMC Couverture devant la façade",
                 "Maison en meulière : réfection complète de la toiture en tuiles."),
    "pavillon": ("toiture-pavillon-renovation-jmc",
                 "Pavillon avec toiture rénovée en tuiles anthracite, VELUX et gouttières remplacés par JMC Couverture, panneau de chantier sur le portail",
                 "Rénovation de toiture avec remplacement des VELUX et des gouttières."),
    "equipe": ("equipe-jmc-couverture-40-ans",
               "L'équipe de JMC Couverture réunie devant un mur aux couleurs de l'entreprise pour ses 40 ans : couvreurs, charpentiers, zingueurs, encadrement et direction",
               "L'équipe JMC réunie pour les 40 ans de l'entreprise."),
    "depot": ("depot-flotte-vehicules-jmc-couverture",
              "Siège de l'entreprise JMC Couverture avec atelier et flotte de camionnettes d'intervention",
              "Notre siège, notre atelier et notre flotte de véhicules."),
}


def photo_src(key):
    base = PHOTOS[key][0]
    for ext in ("jpg", "jpeg", "png", "webp"):
        if (ROOT / "assets" / "photos" / f"{base}.{ext}").exists():
            return f"/assets/photos/{base}.{ext}"
    return None


def photo(key, eager=False):
    src = photo_src(key)
    if not src:
        return ""
    _, alt, cap = PHOTOS[key]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    w, h = photo_dims(src)
    return (f'<figure class="photo">{webp_source(src)}<img src="{src}" alt="{alt}" {load} decoding="async" width="{w}" height="{h}"></picture>'
            f'<figcaption>{cap}</figcaption></figure>')


def webp_source(src):
    """Ouvre un <picture> avec la version WebP si elle existe (à refermer par </picture>)."""
    w = src.rsplit(".", 1)[0] + ".webp"
    return f'<picture><source srcset="{w}" type="image/webp">' if (ROOT / w.lstrip("/")).exists() else "<picture>"


def photo_dims(src):
    out = subprocess.run(["identify", "-format", "%w %h", str(ROOT / src.lstrip("/"))], capture_output=True, text=True).stdout
    return tuple(out.split()) if out else (1200, 800)


def hero_mosaic():
    keys = [k for k in ("mansarde", "meuliere", "pavillon", "depot") if photo_src(k)]
    if not keys:
        return ""
    items = "".join(
        f'<figure>{webp_source(photo_src(k))}<img src="{photo_src(k)}" alt="{PHOTOS[k][1]}" loading="lazy" decoding="async" '
        f'width="{photo_dims(photo_src(k))[0]}" height="{photo_dims(photo_src(k))[1]}"></picture><figcaption>{PHOTOS[k][2]}</figcaption></figure>'
        for k in keys)
    return f'<div class="mosaic">{items}</div>'


FB_SVG = ('<svg class="ig" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor">'
          '<path d="M14 8h3V4h-3c-2.8 0-4.5 1.9-4.5 4.6V11H7v4h2.5v8h4v-8h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>')
TT_SVG = ('<svg class="ig" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor">'
          '<path d="M16.6 3c.4 2.2 1.8 3.7 4 3.9v3.3a7.4 7.4 0 0 1-4-1.2v6.3A6.2 6.2 0 1 1 10.4 9v3.4a2.9 2.9 0 1 0 2.9 2.9V3h3.3z"/></svg>')


SOCIAL_LOGOS = {
    "instagram": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><defs><radialGradient id=\"IGID\" cx=\"0.25\" cy=\"1.05\" r=\"1.25\"><stop offset=\"0\" stop-color=\"#FFDC80\"/><stop offset=\".12\" stop-color=\"#FCAF45\"/><stop offset=\".25\" stop-color=\"#F77737\"/><stop offset=\".38\" stop-color=\"#F56040\"/><stop offset=\".5\" stop-color=\"#FD1D1D\"/><stop offset=\".62\" stop-color=\"#E1306C\"/><stop offset=\".75\" stop-color=\"#C13584\"/><stop offset=\".88\" stop-color=\"#833AB4\"/><stop offset=\"1\" stop-color=\"#5851DB\"/></radialGradient></defs><path fill=\"url(#IGID)\" d=\"M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077\"/></svg>",
    "facebook": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"11.6\" fill=\"#fff\"/><path fill=\"#0866FF\" d=\"M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z\"/></svg>",
    "tiktok": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path fill=\"#25F4EE\" transform=\"translate(-.6 -.5)\" d=\"M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z\"/><path fill=\"#FE2C55\" transform=\"translate(.6 .5)\" d=\"M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z\"/><path class=\"tt-main\" fill=\"currentColor\" d=\"M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z\"/></svg>",
}
_SOC_N = [0]
SOCIAL_LABELS = {"instagram": "Instagram", "facebook": "Facebook", "tiktok": "TikTok"}


def socials(size="md"):
    out = []
    for key in ("instagram", "facebook", "tiktok"):
        if BIZ.get(key):
            label = SOCIAL_LABELS[key]
            _SOC_N[0] += 1
            px = 20 if size == "sm" else 28
            svg = SOCIAL_LOGOS[key].replace("IGID", f"igg{_SOC_N[0]}").replace(
                "<svg ", f'<svg width="{px}" height="{px}" style="width:{px}px;height:{px}px" ', 1)
            out.append(f'<a class="soc soc-{size} soc-{key}" href="{BIZ[key]}" target="_blank" rel="noopener" '
                       f'aria-label="{label} JMC Couverture" title="{label}">{svg}</a>')
    return out


def insta_link(sep=""):
    links = socials()
    return f'{sep}<span class="socials">Suivez-nous {"".join(links)}</span>' if links else ""


def insta_top():
    links = socials("sm")
    return f' · <span class="socials">{"".join(links)}</span>' if links else ""


def hero_bg():
    src = photo_src("drone")
    if not src:
        return ""
    base = src.rsplit(".", 1)[0]
    return (f'<picture><source media="(max-width:700px)" srcset="{base}-mobile.webp" type="image/webp">'
            f'<source srcset="{base}-800.webp 800w, {base}.webp 1605w" sizes="100vw" type="image/webp">'
            f'<img class="hero-bg" src="{src}" srcset="{base}-800.jpg 800w, {src} 1605w" sizes="100vw" '
            f'alt="{PHOTOS["drone"][1]}" fetchpriority="high" decoding="async" width="1605" height="857"></picture>')


INSTA_SVG = ('<svg class="ig" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" '
             'stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/>'
             '<circle cx="17.5" cy="6.5" r="1.2" fill="currentColor" stroke="none"/></svg>')


def labels():
    return ('<div class="labels"><img src="/assets/logo-qualibat.svg" alt="Entreprise certifiée QUALIBAT" width="60" height="63">'
            '<img src="/assets/logo-rge.png" alt="Label RGE – Reconnu Garant de l\'Environnement" width="56" height="60"></div>')


def google_badge(light=False):
    cls = "gbadge light" if light else "gbadge"
    return (f'<a class="{cls}" href="{BIZ["reviews"]}" target="_blank" rel="noopener">'
            f'<span class="g">G</span><span class="stars">★★★★★</span>'
            f'<strong>{BIZ["rating"]}/5</strong><span>· {BIZ["reviews_count"]} avis Google</span></a>')


def engagement_local():
    if not BIZ.get("partenaires"):
        return ""
    items = "".join(f'<li><a href="{u}" target="_blank" rel="noopener"><strong>{n}</strong></a>, {d}</li>' for n, d, u in BIZ["partenaires"])
    return f"""
<section class="engage"><div class="wrap">
  <div class="engage-box">
    <div><span class="eyebrow">Engagés à Courtry</span>
    <h2>Une entreprise de couverture ancrée à Courtry</h2>
    <p>Implantée à Courtry depuis 1985, JMC est fière de soutenir la vie locale et les jeunes de la commune. <a href="/couvreur-courtry/">Votre couvreur à Courtry</a>.</p></div>
    <ul class="checks">{items}</ul>
  </div>
</div></section>"""


def partenaires_footer():
    if not BIZ.get("partenaires"):
        return ""
    return "Partenaire de la vie locale : " + ", ".join(
        f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, d, u in BIZ["partenaires"]) + "."


VIDEO = {"src": "/assets/video/jmc-couverture-video-savoir-faire.mp4",
         "poster": "/assets/video/jmc-couverture-video-savoir-faire.jpg",
         "name": "JMC Couverture : votre toiture, notre savoir-faire",
         "desc": "Toitures réalisées par JMC Couverture en Île-de-France, filmées par drone : tradition, savoir-faire, qualité, sécurité et fiabilité. Couvreur depuis 1985, entreprise QUALIBAT RGE.",
         "duration": "PT24S", "date": "2026-10-03T10:00:00+02:00"}


def video_ld():
    return {"@context": "https://schema.org", "@type": "VideoObject", "name": VIDEO["name"],
            "description": VIDEO["desc"], "thumbnailUrl": [SITE + VIDEO["poster"]],
            "uploadDate": VIDEO["date"], "duration": VIDEO["duration"],
            "contentUrl": SITE + VIDEO["src"], "publisher": {"@id": SITE + "/#entreprise"}}


def video_section():
    return f"""
<section class="video-band"><div class="wrap video-grid">
  <div>
    <span class="eyebrow">En vidéo</span>
    <h2>Votre toiture, notre savoir-faire de couvreur-zingueur</h2>
    <p>Des toitures réalisées par nos équipes, filmées par drone : tuiles, ardoise, zinc, mansardes et maisons neuves, en Île-de-France.</p>
    <ul class="checks values">
      <li><strong>Tradition</strong> : couvreurs-zingueurs depuis 1985</li>
      <li><strong>Savoir-faire</strong> : couverture, charpente, zinguerie</li>
      <li><strong>Qualité</strong> : certifiés QUALIBAT et RGE</li>
      <li><strong>Sécurité</strong> : des équipes formées</li>
      <li><strong>Fiabilité</strong> : délais tenus et SAV dédié</li>
    </ul>
    <p>{insta_link()}</p>
  </div>
  <div class="video-wrap">
    <video controls playsinline preload="none" poster="{VIDEO['poster']}" width="576" height="1024"
      aria-label="{VIDEO['name']}"><source src="{VIDEO['src']}" type="video/mp4">
      Votre navigateur ne lit pas la vidéo. <a href="{VIDEO['src']}">Télécharger la vidéo</a>.</video>
  </div>
</div></section>"""


def hero_style(key):
    src = photo_src(key)
    return f' style="--hero-img:url({src})"' if src else ""


# ---------------------------------------------------------------- JSON-LD
def org_ld():
    return {
        "@context": "https://schema.org",
        "@type": "RoofingContractor",
        "@id": SITE + "/#entreprise",
        "name": BIZ["name"],
        "legalName": BIZ["legal"],
        "url": SITE + "/",
        "logo": SITE + "/assets/logo-jmc-40ans.png",
        "foundingDate": "1985",
        "image": SITE + "/assets/og-jmc-couverture.jpg",
        "telephone": BIZ["phone_intl"],
        "email": BIZ["email"],
        "priceRange": "€€",
        "description": "Entreprise de couverture, charpente et zinguerie fondée en 1985 à Courtry (Seine-et-Marne) : couverture zinc et tuiles, rénovation et isolation de toiture, maisons neuves, copropriétés, en Île-de-France.",
        "slogan": "Votre toiture, notre savoir-faire",
        "knowsLanguage": "fr",
        "geo": {"@type": "GeoCoordinates", "latitude": BIZ["lat"], "longitude": BIZ["lng"]},
        "sameAs": [u for u in (BIZ["gbp"], BIZ["instagram"], BIZ["facebook"], BIZ["tiktok"]) if u],
        "hasMap": BIZ["gbp"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": BIZ["street"],
            "postalCode": BIZ["zip"],
            "addressLocality": BIZ["city"],
            "addressRegion": "Île-de-France",
            "addressCountry": "FR",
        },
        "areaServed": [{"@type": "State", "name": "Île-de-France"}]
        + [{"@type": "AdministrativeArea", "name": n} for n in DEPTS]
        + [{"@type": "City", "name": c} for c in dict.fromkeys([v["name"] for v in VILLES] + CITIES)],
        "knowsAbout": ["Couverture", "Charpente", "Zinguerie", "Rénovation de toiture",
                       "Remplacement de toiture", "Nettoyage de toiture", "Démoussage", "Isolation de toiture", "Couverture zinc", "Bardage zinc", "Maison d'architecte", "Toiture maison neuve", "Isolation des combles", "Isolation des combles perdus", "Isolation des rampants", "Soufflage", "Tuile mécanique", "Tuile plate", "Remaniage", "Débord de toit", "Sous-face", "Auvent", "Fenêtre de toit", "VELUX", "Lucarnes", "Copropriété", "Promotion immobilière", "Chien-assis", "Toiture mansardée", "Chéneau", "Noue", "Souche de cheminée", "Étanchéité toiture terrasse", "EPDM", "Descentes d'eaux pluviales", "Photovoltaïque", "Gouttières", "Toiture zinc", "Ardoise", "Tuiles"],
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "Qualification", "name": "QUALIBAT – ensemble des qualifications couverture"},
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "Label", "name": "RGE - Reconnu Garant de l'Environnement"},
        ],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Travaux de toiture",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": SITE + u}}
                for n, u in (("Couverture et rénovation de toiture", "/couverture/"),
                             ("Charpente bois et métallique", "/charpente/"),
                             ("Zinguerie et gouttières", "/zinguerie/"),
                             ("Nettoyage et démoussage de toiture", "/nettoyage-toiture/"),
                             ("Rénovation et remplacement de toiture", "/renovation-toiture/"),
                             ("Toiture de maison neuve", "/toiture-maison-neuve/"),
                             ("Isolation de toiture", "/isolation-toiture/"),
                             ("Couverture zinc et bardage", "/couverture-zinc-bardage/"),
                             ("Toiture et isolation pour copropriétés", "/couvreur-copropriete-syndic/"),
                             ("Fenêtres de toit VELUX et lucarnes", "/fenetre-de-toit-velux-lucarnes/"),
                             ("Couverture pour la promotion immobilière", "/couvreur-promotion-immobiliere/"),
                             ("Étanchéité de toiture terrasse", "/etancheite-toiture-terrasse/"),
                             ("Isolation des combles perdus", "/isolation-combles-perdus/"),
                             ("Isolation des rampants", "/isolation-rampants/"),
                             ("Toiture en tuiles", "/toiture-tuile/"),
                             ("Débords de toit et finitions", "/debord-de-toit-sous-face-finitions/"),
                             ("Auvents et marquises sur mesure", "/auvent-marquise-sur-mesure/"),
                             ("Toiture avant panneaux photovoltaïques", "/toiture-avant-panneaux-photovoltaiques/"))
            ],
        },
    }


def website_ld():
    return {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#site",
            "url": SITE + "/", "name": BIZ["name"], "alternateName": ["JMC", "Société JMC", "JMC Couverture Courtry"], "inLanguage": "fr-FR",
            "publisher": {"@id": SITE + "/#entreprise"}}


def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
                                for i, (u, n) in enumerate(trail)]}


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def service_ld(name, url, desc):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name,
            "description": desc, "url": SITE + url, "provider": {"@id": SITE + "/#entreprise"},
            "areaServed": [{"@type": "State", "name": "Île-de-France"}]
            + [{"@type": "AdministrativeArea", "name": n} for n in DEPTS]}


# ---------------------------------------------------------------- gabarits
def head(title, desc, path, lds, robots="index,follow", og_image="/assets/og-jmc-couverture.jpg"):
    canonical = SITE + path
    _PAGE.clear()
    _PAGE.update({"title": title, "desc": desc, "path": path, "robots": robots, "bref": None})
    if robots.startswith("index"):
        PAGES_META.append((path, title, desc))
        lds = list(lds) + [{"@context": "https://schema.org", "@type": "WebPage", "@id": canonical + "#page",
                            "url": canonical, "name": title, "description": desc, "inLanguage": "fr-FR",
                            "dateModified": "__DATEMOD__", "isPartOf": {"@id": SITE + "/#site"},
                            "about": {"@id": SITE + "/#entreprise"}}]
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="dmEIfDn6YX8uxP1WAaUoobiSRGeIXLa6l4NWgSO_hXw">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#ee2428">
<meta name="geo.region" content="FR-77">
<meta name="geo.placename" content="Courtry">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{BIZ['name']}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" type="image/webp" media="(max-width:700px)" href="/assets/photos/toiture-ardoise-lucarnes-zinc-vue-drone-jmc-mobile.webp" fetchpriority="high">
<link rel="preload" as="image" type="image/webp" media="(min-width:701px)" imagesrcset="/assets/photos/toiture-ardoise-lucarnes-zinc-vue-drone-jmc-800.webp 800w, /assets/photos/toiture-ardoise-lucarnes-zinc-vue-drone-jmc.webp 1605w" imagesizes="100vw" fetchpriority="high">
<link rel="stylesheet" href="/assets/style.css?v={CSS_VER}">
{ld}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>"""


def header(path):
    _CURRENT[0] = path
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{u}"{cur if u == path else ""}>{n}</a>' for u, n in NAV)
    return f"""
<div class="topbar"><div class="wrap">
  <span>Couvreur certifié QUALIBAT &amp; RGE · Intervention en Île-de-France{insta_top()}</span>
  <span>Devis gratuit : <a href="tel:{BIZ['phone_intl']}"><strong>{BIZ['phone']}</strong></a></span>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="logo" href="/" aria-label="JMC Couverture, accueil"><img src="/assets/logo-jmc-40ans.svg" alt="JMC Couverture, couvreur depuis 1985" width="141" height="63"></a>
  <button class="menu-toggle" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Navigation principale">{links}<a class="btn btn-primary" href="/contact/">Devis gratuit</a></nav>
</div></header>
<main id="contenu">"""


def breadcrumb(trail):
    items = []
    for i, (u, n) in enumerate(trail):
        if i == len(trail) - 1:
            items.append(f'<li aria-current="page">{n}</li>')
        else:
            items.append(f'<li><a href="{u}">{n}</a></li>')
    return f'<nav class="breadcrumb" aria-label="Fil d\'Ariane"><ol>{"".join(items)}</ol></nav>'


def page_hero(trail, eyebrow, h1, lead, cta=True):
    btns = (f'<div class="hero-cta"><a class="btn btn-primary" href="{devis_url()}">Demander un devis gratuit</a>'
            f'<a class="btn btn-ghost" href="tel:{BIZ["phone_intl"]}">Appeler le {BIZ["phone"]}</a></div>') if cta else ""
    return f"""
<section class="hero page-hero has-photo">{hero_bg()}<div class="wrap"><div>
  {breadcrumb(trail)}
  <span class="eyebrow">{eyebrow}</span>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  {btns}
</div></div></section>{en_bref()}"""


def en_bref():
    if not _PAGE.get("robots", "").startswith("index"):
        return ""
    txt = _PAGE.get("bref") or _PAGE.get("desc", "")
    return (f'<section class="bref"><div class="wrap"><div class="bref-box"><p class="bref-title">En bref</p>'
            f'<p class="bref-txt">{txt}</p><p class="bref-meta">JMC Couverture · Courtry (77) · depuis 1985 · '
            f'QUALIBAT &amp; RGE · {BIZ["rating"]}/5 sur Google · Mis à jour : {MAJ}</p></div></div></section>')


DEVIS_TRAVAUX_PAR_PAGE = {
    "/renovation-toiture/": "rénovation", "/couverture/": "rénovation", "/toiture-tuile/": "rénovation",
    "/toiture-mansardee-brisis-terrasson/": "rénovation", "/souche-cheminee-solin-abergement/": "rénovation",
    "/isolation-toiture/": "isolation", "/isolation-combles-perdus/": "isolation", "/isolation-rampants/": "isolation",
    "/fenetre-de-toit-velux-lucarnes/": "velux", "/chien-assis-lucarne/": "velux",
    "/couverture-zinc-bardage/": "zinc", "/zinguerie/": "gouttières", "/cheneau-noue-zinc/": "gouttières",
    "/nettoyage-toiture/": "nettoyage", "/toiture-maison-neuve/": "neuve", "/couvreur-copropriete-syndic/": "copropriété",
    "/charpente/": "charpente", "/etancheite-toiture-terrasse/": "terrasse", "/aides-renovation-energetique/": "isolation",
}


def devis_url():
    t = DEVIS_TRAVAUX_PAR_PAGE.get(_PAGE.get("path", ""))
    return f"/contact/?travaux={t}" if t else "/contact/"


def cta_inline(title, text):
    return f"""<div class="cta-inline"><div><p class="cta-inline-title">{title}</p><p>{text}</p></div>
  <div class="cta-inline-btns"><a class="btn btn-primary" href="{devis_url()}">Devis gratuit</a>
  <a class="btn btn-outline" href="tel:{BIZ['phone_intl']}">{BIZ['phone']}</a></div></div>"""


def action_bar():
    path = _PAGE.get("path", "")
    devis = "" if path in ("/contact/", "/merci/") else f'<a class="btn btn-primary" href="{devis_url()}">Devis gratuit</a>'
    return (f'<div class="action-bar{" solo" if not devis else ""}"><a class="btn btn-call" href="tel:{BIZ["phone_intl"]}">'
            f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/></svg>'
            f'Appeler</a>{devis}</div>')


def cta_band(title="Un projet de toiture ? Parlons-en.",
             text="Visite sur place et devis détaillé gratuits, sans engagement."):
    return f"""
<section class="cta-band"><div class="wrap">
  <div><p class="cta-title">{title}</p><p>{text}</p></div>
  <div class="hero-cta" style="margin:0"><a class="btn btn-dark" href="{devis_url()}">Demander mon devis</a>
  <a class="btn btn-ghost" href="tel:{BIZ['phone_intl']}">{BIZ['phone']}</a></div>
</div></section>"""


def faq_html(faq, title="Questions fréquentes"):
    path = _PAGE.get("path", "")
    if not (path.startswith("/couvreur-") and path not in ("/couvreur-copropriete-syndic/", "/couvreur-promotion-immobiliere/")):
        FAQ_REG.append((path, title, faq))
    items = "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faq)
    return f'<section class="section-alt"><div class="wrap prose"><h2>{title}</h2>{items}</div></section>'


def aside(title="Pourquoi choisir JMC ?"):
    return f"""
<aside class="aside">
  <p class="aside-title">{title}</p>
  {labels()}
  <ul class="checks">
    <li>Couvreur depuis 1985, plus de 1 500 chantiers</li>
    <li>Toutes les qualifications QUALIBAT couverture, RGE</li>
    <li>Garantie décennale et responsabilité civile</li>
    <li>Les équipes et la structure de la promotion immobilière</li>
    <li>Suivi d'exécution, accès au toit pendant les travaux, PV de réception</li>
    <li>Équipe SAV et qualité dédiée, en interne</li>
    <li>Équipes formées à la sécurité et à la propreté</li>
    <li>Démarches en mairie et toutes les finitions</li>
    <li>Devis gratuit et détaillé</li>
  </ul>
  {google_badge(light=True)}
  <p><a class="btn btn-primary" href="{devis_url()}">Devis gratuit</a></p>
  {spotlight()}
  <p class="small">Ou par téléphone : <a href="tel:{BIZ['phone_intl']}"><strong>{BIZ['phone']}</strong></a></p>
</aside>"""


def footer():
    return f"""
</main>
<footer class="site-footer"><div class="wrap">
  <div class="footer-grid">
    <div class="f-brand">
      <a class="logo logo-footer" href="/"><img src="/assets/logo-jmc-40ans.svg" alt="JMC Couverture" width="180" height="80" loading="lazy"></a>
      {labels()}
      <p>Couvreur, charpentier et zingueur depuis 1985 à Courtry (77). Toute l'Île-de-France.</p>
    </div>
    <div>
      <p class="ft">Contact</p>
      <address style="font-style:normal">{BIZ['legal']}, {BIZ['street']}<br>{BIZ['zip']} {BIZ['city']}</address>
      <p style="margin-top:8px"><a href="tel:{BIZ['phone_intl']}"><strong>{BIZ['phone']}</strong></a> · <a href="mailto:{BIZ['email']}">{BIZ['email']}</a><br>
      <a href="{BIZ['reviews']}" target="_blank" rel="noopener">★ 4,9/5 · {BIZ['reviews_count']} avis Google</a></p>
      {insta_link()}
    </div>
    <div>
      <p class="ft">Navigation</p>
      <ul class="f-links">
        <li><a href="/renovation-toiture/">Nos services</a></li>
        <li><a href="/nos-references/">Réalisations</a></li>
        <li><a href="/zones-intervention/">Zones d'intervention</a></li>
        <li><a href="/diagnostic-toiture/">Diagnostic toiture</a></li>
        <li><a href="/aides-renovation-energetique/">Aides et financement</a></li>
        <li><a href="/qui-sommes-nous/">Qui sommes-nous</a></li>
        <li><a href="/contact/">Devis gratuit</a></li>
      </ul>
    </div>
  </div>
  <div class="legal"><span>© {date.today().year} {BIZ['legal']} · <a href="/mentions-legales/">Mentions légales</a> · <a href="/contact/">Contact</a></span><span>{partenaires_footer()}</span></div>
</div></footer>
{action_bar()}
<script>
(function(){{var b=document.querySelector('.menu-toggle'),n=document.getElementById('nav');
if(b&&n)b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});}})();
(function(){{try{{var q=new URLSearchParams(location.search),src=q.get('utm_source'),camp=q.get('utm_campaign');
if(src==='panneau'){{var fl=camp==='flyer';sessionStorage.setItem('jmc_prov',fl?'Flyer JMC':'QR panneau – '+camp);
var bar=document.createElement('div');bar.className='qr-welcome';
bar.innerHTML=fl?'Merci d’avoir scanné notre plaquette ! <a href="/contact/">Demandez votre devis gratuit</a>':'Vous avez vu notre panneau de chantier près de chez vous ? <a href="/contact/">Demandez votre devis gratuit</a>';
document.body.insertBefore(bar,document.body.firstChild);
history.replaceState(null,'',location.pathname);}}
var f=document.getElementById('provenance'),pv=sessionStorage.getItem('jmc_prov');
if(f&&pv){{f.value=pv;var o=document.querySelector('select[name=origine]');if(o&&pv.indexOf('QR')===0)o.value='Panneau de chantier JMC';}}}}catch(e){{}}}})();
(function(){{var v=document.querySelector('.hero-video'),b=document.querySelector('.video-toggle');if(!v)return;
var c=navigator.connection||{{}};if(matchMedia('(prefers-reduced-motion:reduce)').matches||c.saveData)return;
v.src=matchMedia('(max-width:700px)').matches?v.dataset.mobile:v.dataset.desktop;
v.addEventListener('playing',function(){{v.classList.add('on');b.hidden=false}},{{once:true}});
var p=v.play();if(p&&p.catch)p.catch(function(){{}});
b.addEventListener('click',function(){{if(v.paused){{v.play();b.classList.remove('paused');b.setAttribute('aria-label','Mettre la vidéo en pause')}}else{{v.pause();b.classList.add('paused');b.setAttribute('aria-label','Lire la vidéo')}}}});}})();
(function(){{var figs=document.querySelectorAll('.story-fig');if(!figs.length||!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(en){{en.forEach(function(e){{if(e.isIntersecting){{var i=e.target.dataset.i;figs.forEach(function(f){{f.classList.toggle('on',f.dataset.i===i)}})}}}})}},{{rootMargin:'-45% 0px -45% 0px'}});
document.querySelectorAll('.story-step').forEach(function(s){{io.observe(s)}});}})();
(function(){{var bars=document.querySelectorAll('.action-bar');if(!bars.length)return;
var hide=[].slice.call(document.querySelectorAll('.hero-cta,.cta-band,.cta-inline,footer,form.quote'));var vis=new Set();
function upd(){{var on=scrollY>innerHeight*0.35&&vis.size===0;bars.forEach(function(b){{b.classList.toggle('show',on)}})}}
if('IntersectionObserver' in window){{var io=new IntersectionObserver(function(en){{en.forEach(function(e){{e.isIntersecting?vis.add(e.target):vis.delete(e.target)}});upd()}});hide.forEach(function(h){{io.observe(h)}})}}
addEventListener('scroll',upd,{{passive:true}});upd();}})();
(function(){{if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var sel='.section-head,.card,.mosaic figure,.stats>div,.steps>*,.process>*,.prose>h2,.prose>figure,.prose>.checks,.city-links,.marquee,.video-wrap,.faq details,.aside,.cta-inline,.cta-band .wrap>*,.ref,.plogos .pl';
var els=[].slice.call(document.querySelectorAll(sel)).filter(function(e){{return e.getBoundingClientRect().top>innerHeight}});
var count=function(el){{var to=+el.dataset.count,fr=+(el.dataset.from||0),suf=el.dataset.suffix||'',t0=null,d=1600;
var fmt=function(n){{return to>=1900&&to<2100?String(n):n.toLocaleString('fr-FR')}};
(function step(t){{t0=t0||t;var k=Math.min(1,(t-t0)/d),v=Math.round(fr+(to-fr)*(1-Math.pow(1-k,3)));el.textContent=fmt(v)+suf;if(k<1)requestAnimationFrame(step)}})(performance.now())}};
var io=new IntersectionObserver(function(en){{en.forEach(function(e){{if(!e.isIntersecting)return;var el=e.target;io.unobserve(el);
if(el.dataset.count){{count(el);return}}
var sib=el.parentNode?[].indexOf.call(el.parentNode.children,el):0;el.style.transitionDelay=Math.min(sib,4)*60+'ms';el.classList.add('in')}})}},{{rootMargin:'0px 0px -8% 0px'}});
els.forEach(function(e){{e.classList.add('rv');io.observe(e)}});
[].forEach.call(document.querySelectorAll('[data-count]'),function(e){{io.observe(e)}});}})();
</script>
</body>
</html>
"""


DATES_FILE = ROOT / "_build" / "dates.json"
DATES = json.loads(DATES_FILE.read_text(encoding="utf-8")) if DATES_FILE.exists() else {}


def _norm(html):
    """Contenu de la page sans ce qui change à chaque génération (dates, version du CSS, année)."""
    html = re.sub(r'"dateModified": "[^"]*"', "", html)
    html = re.sub(r"style\.css\?v=\w+", "style.css", html)
    return re.sub(r"© \d{4}", "©", html)


def write(path, html):
    h = hashlib.sha1(_norm(html).encode("utf-8")).hexdigest()[:16]
    d = DATES.get(path)
    if not d or d["h"] != h:
        d = DATES[path] = {"h": h, "date": TODAY}
    html = html.replace("__DATEMOD__", d["date"])
    out = ROOT / path.strip("/") / "index.html" if path.endswith("/") else ROOT / path.lstrip("/")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("écrit", out.relative_to(ROOT))


def service_card(icon, title, url, text, items, more=None):
    li = "".join(f"<li>{i}</li>" for i in items)
    return f"""<article class="card"><div class="icon">{ICON[icon]}</div><h3><a href="{url}" style="color:inherit;text-decoration:none">{title}</a></h3>
<p>{text}</p><ul>{li}</ul><a class="more" href="{url}">{more or ("Découvrir : " + re.sub("<[^>]+>", "", title).lower().replace("velux", "VELUX"))} →</a></article>"""


REVIEWS = [
    ("José Pereira", "Travail parfait, exécuté dans les règles de l'art."),
    ("M. Goncalves", "Très bon travail, réalisé dans les délais malgré les conditions météorologiques."),
    ("Mme Perraud", "Satisfaite du rendu de ma toiture."),
    ("Michel et Claude Baudry", "Nos remerciements aux équipes de JMC pour la qualité de leurs interventions."),
    ("Valérie Foshia", "Comme toujours, un travail de qualité."),
    ("Mme Lefalher", "Nous avons été très satisfaits de votre intervention et de son efficacité."),
    ("Mme Montes", "Nos remerciements aux couvreurs qui ont accompli les travaux avec sérieux."),
]


# ---------------------------------------------------------------- partenaires (panneau des 40 ans)
PARTENAIRES = json.loads((ROOT / "_build" / "partenaires.json").read_text(encoding="utf-8"))
PART_BY_NAME = {n: (s, n, c, w, h) for s, n, c, w, h in PARTENAIRES if n}
PART_CATS = [
    ("communes", "Les communes qui nous font confiance", "Écoles, équipements publics et bâtiments communaux : des collectivités de l'est parisien nous confient leurs toitures."),
    ("promoteurs", "Promoteurs immobiliers et constructeurs", "Charpente, couverture et zinguerie de programmes de logements neufs en Île-de-France."),
    ("materiaux", "Les matériaux que nous posons", "Des fabricants et des distributeurs reconnus, pour des toitures durables."),
    ("architectes", "Architectes, maîtres d'œuvre et bureaux de contrôle", "Nous travaillons avec les concepteurs et les contrôleurs, du dossier à la réception."),
    ("entreprises", "Entreprises partenaires", "Les entreprises du bâtiment avec lesquelles nous menons nos chantiers."),
    ("autres", "Ils nous accompagnent", ""),
]


def part_fig(p, color=False):
    s, n, c, w, h = p
    alt = f"Logo {n}, partenaire de JMC Couverture" if n else "Logo d'une entreprise partenaire de JMC Couverture"
    t = f' title="{n}"' if n else ""
    return (f'<figure class="pl{" pl-color" if color else ""}"{t}><img src="/assets/partenaires/{s}.webp" alt="{alt}" '
            f'loading="lazy" decoding="async" width="{w}" height="{h}"></figure>')


def part_grid(names_or_cat, color=False):
    if isinstance(names_or_cat, str):
        items = [p for p in PARTENAIRES if p[2] == names_or_cat]
    else:
        items = [PART_BY_NAME[n] for n in names_or_cat if n in PART_BY_NAME]
    return f'<div class="plogos">{"".join(part_fig(p, color) for p in items)}</div>'


HOME_PART = ["Ville de Courtry", "Bouygues Immobilier", "Kaufman & Broad", "Ville de Montfermeil", "VELUX", "Les Nouveaux Constructeurs",
             "Ville de Lagny-sur-Marne", "VMZINC", "Quartus", "Ville de Bagnolet", "Terreal", "Ville de Nogent-sur-Marne"]


def trust_band(marquee=False):
    logos = part_grid(HOME_PART)
    if marquee:
        named = [p for p in PARTENAIRES if p[1] and p[2] in ("communes", "promoteurs", "materiaux")]
        track = "".join(part_fig(p) for p in named)
        dup = re.sub(r' alt="[^"]*"', ' alt=""', track)
        logos = (f'<div class="marquee"><div class="marquee-track">{track}</div>'
                 f'<div class="marquee-track" aria-hidden="true">{dup}</div></div>')
    return f"""
<section class="trust-band"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Ils nous font confiance</span>
  <h2>Communes, promoteurs et fabricants nous confient leurs toitures depuis 1985</h2>
  <p>Plus de 150 partenaires : collectivités, promoteurs immobiliers, architectes, entreprises du bâtiment et fabricants de matériaux.</p></div>
  {logos}
  <p class="center" style="margin-top:26px"><a class="btn btn-primary" href="/nos-references/#partenaires">Voir tous nos partenaires →</a></p>
</div></section>"""


def materiaux_block(names, titre="Les matériaux que nous posons"):
    return (f'<h2>{titre}</h2><p>Nous travaillons avec des fabricants reconnus. '
            f'Retrouvez tous nos partenaires sur la page <a href="/nos-references/#partenaires">références</a>.</p>'
            f'{part_grid(names, color=True)}')


def commune_block(ville):
    p = PART_BY_NAME.get(f"Ville de {ville}") or PART_BY_NAME.get(f"Ville d'{ville}") or PART_BY_NAME.get(f"Ville des {ville}")
    if not p:
        return ""
    return (f'<div class="commune-trust">{part_fig(p, color=True)}<div><h3>La {p[1][0].lower() + p[1][1:]} nous fait confiance</h3>'
            f'<p>Nous intervenons pour la commune comme pour les particuliers : la même exigence sur chaque toiture. '
            f'Voir nos <a href="/nos-references/#partenaires">références</a>.</p></div></div>')


GOOGLE_REVIEWS = {
    "lily": {"name": "Lily", "date": "février 2026", "travaux": "Réfection complète de toiture",
             "text": "Réfection complète de ma toiture par l'entreprise JMC à Courtry. Je suis plus que ravie du résultat ! Le devis est clair, détaillé et le tarif est compétitif. Les délais des travaux sont respectés avec une organisation sans faille impressionnante et ceux-ci sont réalisés dans les règles de l'art. Le gérant Mr Anthony Da Silva et les couvreurs Michel et Gerson qui sont intervenus sont charmants, ponctuels, rigoureux, professionnels et respectueux des lieux (le chantier est protégé et nettoyé chaque soir). De plus, ils véhiculent et montrent de belles valeurs d'entreprise appréciables. Je recommande vivement cette société. N'hésitez pas à regarder ses vidéos sur les réseaux sociaux (Instagram, Facebook), elles reflètent leur savoir-faire et leurs compétences indéniables.",
             "short": "Le devis est clair, détaillé et le tarif est compétitif. Les délais sont respectés avec une organisation sans faille […] respectueux des lieux (le chantier est protégé et nettoyé chaque soir). Je recommande vivement cette société."},
    "richard": {"name": "Richard K.", "date": "juin 2026", "travaux": "Réfection de toiture, 3 VELUX et isolation",
                "text": "Réfection totale de la toiture avec remplacement de 3 velux et isolation. Équipe ponctuelle, agréable et serviable. Chantier toujours très propre à la fin de la journée. Merci pour ces travaux."},
    "larry": {"name": "Larry H.", "date": "mai 2026", "travaux": "Travaux de toiture",
              "text": "Travail très soigné, très professionnel et de surcroît très honnête sur les prix. Je recommande cette entreprise à 100 %."},
    "marcelino": {"name": "Marcelino D.", "date": "juillet 2024", "travaux": "Rénovation de toiture, VELUX et gouttières",
                  "text": "Nous avons fait appel à JMC Couverture pour la rénovation de notre toiture avec le remplacement de velux et gouttières. Professionnel, sérieux et à l'écoute. Je recommande !"},
}


def google_review(k, short=False):
    r = GOOGLE_REVIEWS[k]
    txt = r.get("short") if short and r.get("short") else r["text"]
    return (f'<blockquote class="review greview"><div class="stars">★★★★★</div><p>« {txt} »</p>'
            f'<cite>{r["name"]}</cite><span class="rmeta">{r["travaux"]} · {r["date"]} · '
            f'<a href="{BIZ["reviews"]}" target="_blank" rel="noopener">Avis Google</a></span></blockquote>')


def reviews_block(keys, title="Ce que nos clients en disent"):
    return (f'<h2>{title}</h2><div class="grid g2">{"".join(google_review(k, short=True) for k in keys)}</div>'
            f'<p style="margin-top:18px">{google_badge(light=True)}</p>')


def reviews_html(n=3, old=False):
    if old:
        return "".join(f'<blockquote class="review"><p>« {t} »</p><cite>— {a}</cite></blockquote>' for a, t in REVIEWS[:n])
    keys = ["lily", "richard", "larry", "marcelino"][:n]
    return "".join(google_review(k, short=True) for k in keys)



def secu_proprete():
    return """
<section class="section-dark"><div class="wrap">
  <div class="section-head"><span class="eyebrow" style="color:var(--gold-light)">Chez vous, en toute confiance</span>
  <h2>Des équipes formées à la sécurité et à la propreté</h2>
  <p>Intervenir sur votre maison, c'est entrer chez vous. Nos compagnons sont formés pour travailler en toute sécurité et laisser votre maison et votre jardin aussi propres qu'à leur arrivée.</p>
  <p class="pullquote">« Chantier toujours très propre à la fin de la journée. » <span>— Richard K., avis Google</span><br>« Le chantier est protégé et nettoyé chaque soir. » <span>— Lily, avis Google</span></p></div>
  <div class="grid g2">
    <div class="card card-dark"><h3>Sécurité</h3><ul class="checks">
      <li>Équipes formées au travail en hauteur et aux règles de sécurité</li>
      <li>Échafaudages, garde-corps et protections collectives adaptés</li>
      <li>Chantier balisé pour la sécurité de votre famille et de vos voisins</li>
      <li>Matériel contrôlé et entretenu</li>
    </ul></div>
    <div class="card card-dark"><h3>Propreté</h3><ul class="checks">
      <li>Protection des abords, des façades, des terrasses et des jardins</li>
      <li>Rangement et nettoyage du chantier chaque jour</li>
      <li>Gravats et déchets évacués et triés</li>
      <li>Maison rendue propre à la fin des travaux</li>
    </ul></div>
  </div>
</div></section>"""


def bouche_oreille():
    return f"""
<section class="home-reviews"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Bouche-à-oreille</span>
  <h2>Avis clients : notre meilleure publicité, vos recommandations</h2>
  {google_badge(light=True)}
  <p>Une grande partie de nos chantiers nous est confiée grâce au <strong>bouche-à-oreille</strong> : un voisin qui a vu notre panneau, un ami satisfait, un client qui revient pour une autre maison. C'est la preuve la plus sincère de la qualité de notre travail.</p></div>
  <div class="grid g3">{reviews_html(3)}</div>
  <div class="wom">
    <div><strong>On vous a recommandé JMC ?</strong><span>Dites-le-nous dans votre demande de devis : nous serons ravis de savoir qui remercier.</span></div>
    <div class="hero-cta" style="margin:0"><a class="btn btn-primary" href="/contact/">Demander un devis</a>
    <a class="btn btn-dark" href="{BIZ['reviews']}" target="_blank" rel="noopener">Laisser un avis Google</a></div>
  </div>
  <p style="margin-top:18px"><a class="more" href="/nos-references/">Voir nos références et tous les avis →</a>{insta_link(" &nbsp;·&nbsp; ")}</p>
</div></section>"""


# ================================================================ PAGES
CHANTIER_STORY = [
    ("chantier-toiture-echafaudage-grue-livraison-jmc", "Étape 1", "Un chantier sécurisé dès le premier jour",
     "Échafaudage, garde-corps et filets de protection sont installés avant toute intervention. Les matériaux arrivent par camion-grue, directement sur le chantier.",
     "Échafaudage avec filet de protection et camion-grue livrant les palettes de tuiles depuis la rue, chantier JMC Couverture"),
    ("chantier-toiture-palette-tuiles-grue-jmc", "Étape 2", "Les tuiles neuves montées directement sur le toit",
     "La grue dépose les palettes au plus près de la zone de pose. Moins de manutention, moins de casse, et un chantier plus rapide pour vous.",
     "Palette de tuiles terre cuite neuves levée par la grue au-dessus d'une toiture en cours de rénovation par JMC Couverture"),
    ("chantier-toiture-liteaux-ecran-sous-toiture-jmc", "Étape 3", "Écran sous toiture et liteaux neufs",
     "Après la dépose de l'ancienne couverture, nous contrôlons la charpente, posons un écran sous toiture et un litelage neuf : la base d'une toiture saine pour des décennies.",
     "Toiture en rénovation avec écran sous toiture noir, liteaux en bois neufs et paquets de tuiles prêts à poser, chantier JMC Couverture"),
    ("maison-meuliere-toiture-tuiles-velux-drone-jmc", "Le résultat", "Une toiture neuve, des combles lumineux",
     "Tuiles terre cuite, faîtage, zinguerie et fenêtres de toit VELUX : la maison retrouve son caractère, avec une toiture couverte par notre garantie décennale.",
     "Vue drone d'une maison en meulière après rénovation complète de la toiture en tuiles rouges avec fenêtres de toit VELUX, réalisée par JMC Couverture"),
]


def chantier_story():
    steps, figs = [], []
    for i, (base, tag, title, text, alt) in enumerate(CHANTIER_STORY):
        src = f"/assets/photos/{base}.jpg"
        w, h = photo_dims(src)
        img = (f'<picture><source srcset="/assets/photos/{base}.webp" type="image/webp"><img src="{src}" alt="{alt}" '
               f'loading="lazy" decoding="async" width="{w}" height="{h}"></picture>')
        figs.append(f'<figure class="story-fig{" on" if i == 0 else ""}" data-i="{i}">{img}</figure>')
        steps.append(f'<div class="story-step" data-i="{i}"><figure class="story-mob">{img}</figure>'
                     f'<span class="eyebrow">{tag}</span><h3>{title}</h3><p>{text}</p></div>')
    return f"""
<section class="story" id="chantier"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Un chantier JMC, étape par étape</span>
  <h2>Rénovation de toiture : de l'échafaudage au résultat</h2>
  <p>Des photos réelles d'un de nos chantiers de rénovation de toiture en tuiles. Faites défiler pour suivre le chantier.</p></div>
  <div class="story-grid">
    <div class="story-media" aria-hidden="true"><div class="story-frame">{"".join(figs)}</div></div>
    <div class="story-steps">{"".join(steps)}
      <div class="story-cta"><a class="btn btn-primary" href="/contact/?travaux=Rénovation">Demander un devis pour ma toiture</a></div>
    </div>
  </div>
</div></section>"""


def svc_tile(icon, title, url, text):
    return (f'<a class="svc-tile" href="{url}"><span class="icon">{ICON[icon]}</span>'
            f'<strong>{title}</strong><span class="svc-txt">{text}</span><span class="svc-go" aria-hidden="true">→</span></a>')


def process_compact():
    items = "".join(f'<li><b>{i}</b><strong>{t}</strong></li>' for i, (t, d) in enumerate(PROCESS, 1))
    return f'<ol class="process-compact">{items}</ol><p class="center"><a class="more" href="/notre-methode-sav-qualite/">Le détail de chaque étape →</a></p>'


def dept_chips():
    out = "".join(f'<a href="/{d["slug"]}/">{d["name"]}{" (" + d["num"] + ")" if d["num"] != "75" else ""}</a>' for d in DEPTS_PAGES)
    return '<a class="chip-main" href="/couvreur-courtry/">Courtry (siège)</a>' + out


def reviews_band():
    return f"""
<section class="section-alt reviews-band home-reviews"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Avis clients</span><h2>Ils nous ont confié leur toiture</h2>{google_badge(light=True)}</div>
  <div class="grid g3">{reviews_html(3)}</div>
  <p class="center" style="margin-top:22px"><a class="btn btn-primary" href="{devis_url()}">Demander mon devis gratuit</a></p>
</div></section>"""


def duo_chantier():
    def fig(base, label, alt):
        src = f"/assets/photos/{base}.jpg"
        w, h = photo_dims(src)
        return (f'<figure class="duo-fig"><span class="duo-tag">{label}</span><picture><source srcset="/assets/photos/{base}.webp" type="image/webp">'
                f'<img src="{src}" alt="{alt}" loading="lazy" decoding="async" width="{w}" height="{h}"></picture></figure>')
    return ('<div class="duo">'
            + fig("chantier-toiture-echafaudage-pendant-drone-jmc", "Pendant le chantier", "Vue drone d'une maison sous échafaudage pendant la rénovation complète de sa toiture par JMC Couverture")
            + fig("chantier-toiture-terminee-velux-drone-jmc", "Après", "La même maison vue du drone après rénovation : toiture neuve et fenêtres de toit VELUX posées par JMC Couverture")
            + '</div><p class="duo-cap">Rénovation complète de toiture avec fenêtres de toit : la même maison pendant et après le chantier.</p>')


def home():
    faq = [
        ("Quelle zone couvre JMC Couverture ?",
         "Notre entreprise est basée à Courtry (77181) et intervient en Île-de-France, de Melun à Meaux, jusqu'au Val-d'Oise et en Essonne : Paris, Seine-et-Marne, Essonne, Hauts-de-Seine, Seine-Saint-Denis, Val-de-Marne et Val-d'Oise."),
        ("Le devis est-il gratuit ?",
         "Oui. Nous nous déplaçons pour diagnostiquer votre toiture et nous vous remettons un devis détaillé, gratuit et sans engagement."),
        ("Faut-il nettoyer ou remplacer ma toiture ?",
         "Si la couverture est saine mais couverte de mousse, un nettoyage avec traitement suffit et prolonge sa durée de vie. Si les tuiles sont poreuses, cassées sur de grandes surfaces ou si la toiture a plus de 30 à 50 ans, un remplacement est plus judicieux. Nous vous conseillons honnêtement après une visite gratuite."),
        ("Vos travaux sont-ils garantis ?",
         "Tous nos travaux sont couverts par notre garantie décennale et notre assurance responsabilité civile professionnelle. Nous sommes également certifiés QUALIBAT et RGE."),
        ("Pourquoi faire appel à un couvreur RGE ?",
         "Le label RGE (Reconnu Garant de l'Environnement) est exigé pour que vos travaux d'isolation de toiture puissent bénéficier des aides publiques à la rénovation énergétique, sous réserve des conditions d'éligibilité en vigueur."),
    ]
    lds = [org_ld(), website_ld(), faq_ld(faq)]
    html = head("Couvreur zingueur en Seine-et-Marne et Île-de-France | JMC Couverture",
                "Couvreur zingueur à Courtry (77) depuis 1985 : rénovation de toiture, zinc, tuiles, ardoise, isolation et zinguerie en Île-de-France. QUALIBAT & RGE.",
                "/", lds)
    html += header("/")
    _PAGE["bref"] = ("JMC Couverture (Société JMC) est une entreprise de couverture, charpente et zinguerie fondée en 1985 à Courtry (77). "
                     "Spécialisée en couverture zinc et tuiles, rénovation et isolation de toiture (RGE), maisons neuves, copropriétés et "
                     "fenêtres de toit, elle intervient en Seine-et-Marne de Melun à Meaux, dans le Val-d'Oise, l'Essonne, le Val-de-Marne, "
                     "la Seine-Saint-Denis, les Hauts-de-Seine et à Paris. Devis gratuit au 01 64 21 38 37.")
    html += f"""
<section class="hero has-photo hero-home">{hero_bg()}<video class="hero-video" muted loop playsinline preload="none" aria-hidden="true" data-desktop="/assets/video/accueil-drone-1600.mp4" data-mobile="/assets/video/accueil-drone-mobile.mp4"></video><button class="video-toggle" type="button" aria-label="Mettre la vidéo en pause" hidden></button><div class="wrap">
  <div>
    <span class="eyebrow">Depuis 1985</span>
    <h1>Couvreur zingueur en <span class="nowrap">Seine-et-Marne</span> et <span class="nowrap">Île-de-France</span> depuis 1985</h1>
    <p class="lead">Couverture zinc, toitures en tuiles, rénovation, isolation et maisons neuves : depuis 1985, JMC met au service des particuliers la structure et les équipes qui réalisent les toitures des programmes de promotion immobilière, en Île-de-France.</p>
    <div class="hero-cta"><a class="btn btn-primary" href="{devis_url()}">Demander un devis gratuit</a>
    <a class="btn btn-ghost" href="tel:{BIZ['phone_intl']}">Appeler le {BIZ['phone']}</a></div>
    <div class="hero-labels">{labels()}{google_badge()}<ul class="badges"><li>Garantie décennale</li><li>Devis gratuit</li></ul></div>
  </div>
</div><a class="scroll-cue" href="#realisations" aria-label="Découvrir nos réalisations"></a></section>

<section class="gallery-band" id="realisations"><div class="wrap">
  <div class="section-head"><span class="eyebrow">Nos réalisations</span><h2>Nos réalisations de toiture en Île-de-France</h2></div>
  {duo_chantier()}
  {hero_mosaic()}
  <p style="margin-top:18px"><a class="more" href="/nos-references/">Voir toutes nos réalisations →</a>{insta_link(" &nbsp;·&nbsp; ")}</p>
</div></section>

<section class="section-alt"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Nos spécialités</span>
  <h2>Tous les métiers du toit, un seul interlocuteur</h2></div>
  <div class="svc-tiles">
  {svc_tile("roof", "Rénovation de toiture", "/renovation-toiture/", "Tuiles, ardoise ou zinc, de la charpente aux gouttières.")}
  {svc_tile("shield", "Isolation RGE", "/isolation-toiture/", "Combles, rampants et sarking.")}
  {svc_tile("roof", "VELUX et lucarnes", "/fenetre-de-toit-velux-lucarnes/", "Remplacement, création, restauration.")}
  {svc_tile("doc", "Zinc et bardage", "/couverture-zinc-bardage/", "Joint debout, maisons d'architecte.")}
  {svc_tile("drop", "Zinguerie", "/zinguerie/", "Gouttières, chéneaux, habillages.")}
  {svc_tile("leaf", "Nettoyage", "/nettoyage-toiture/", "Démoussage et traitement hydrofuge.")}
  {svc_tile("beam", "Maison neuve", "/toiture-maison-neuve/", "Charpente, couverture, mise hors d'eau.")}
  {svc_tile("doc", "Copropriétés", "/couvreur-copropriete-syndic/", "Devis pour l'assemblée générale.")}
  </div>
  <details class="more-box"><summary>Voir aussi nos ouvrages de couvreur-zingueur</summary>
  <div class="city-links">{"".join(f'<a href="{u}">{n}</a>' for u, n in SAVOIR_FAIRE)}<a href="/charpente/">Charpente</a><a href="/toiture-tuile/">Toiture en tuiles</a><a href="/etancheite-toiture-terrasse/">Toiture terrasse</a></div></details>
  {cta_inline("Votre projet fait partie de cette liste ?", "Visite sur place et devis détaillé gratuits, sans engagement.")}
  <a class="diag-banner" href="/diagnostic-toiture/"><span><strong>Votre toiture est-elle à refaire ?</strong> Faites le diagnostic en ligne : 6 questions, 1 minute, sans coordonnées.</span><span class="btn btn-dark">Faire le diagnostic</span></a>
</div></section>

<section class="section-dark"><div class="wrap">
  <div class="stats">
    <div><strong data-count="1985" data-from="1960">1985</strong><span>couvreurs depuis</span></div>
    <div><strong data-count="1500" data-suffix="+">1 500+</strong><span>chantiers réalisés</span></div>
    <div><strong data-count="1000" data-suffix="+">1 000+</strong><span>clients, promoteurs et particuliers</span></div>
    <div><strong data-count="10" data-suffix=" ans">10 ans</strong><span>garantie décennale</span></div>
  </div>
</div></section>

{chantier_story()}

<section><div class="wrap about-home">
  <div>{photo("equipe")}</div>
  <div>
    <span class="eyebrow">L'entreprise</span>
    <h2>La structure de la promotion immobilière, au service des particuliers</h2>
    <p>Depuis 1985, JMC réalise la charpente, la couverture et la zinguerie de programmes pour Bouygues Immobilier, Kaufman &amp; Broad ou Nexity. Cette organisation (équipes, atelier, encadrement de chantier, SAV interne) est aussi à votre service, avec l'écoute d'une entreprise familiale.</p>
    <ul class="engage-grid">
      <li><strong>QUALIBAT &amp; RGE</strong><span>L'ensemble des qualifications en couverture</span></li>
      <li><strong>Garantie décennale</strong><span>Et responsabilité civile professionnelle</span></li>
      <li><strong>Chantier propre</strong><span>Protégé et nettoyé chaque jour</span></li>
      <li><strong>SAV interne</strong><span>Une équipe qualité dédiée</span></li>
    </ul>
    <p class="link-row"><a class="more" href="/qui-sommes-nous/">Qui sommes-nous →</a><a class="more" href="/notre-methode-sav-qualite/">Notre méthode et notre SAV →</a></p>
  </div>
</div></section>

<section class="section-alt"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Notre process</span><h2>De la visite au SAV, un seul suivi</h2></div>
  {process_compact()}
  {cta_inline("Prêt à lancer votre chantier ?", "Décrivez votre projet en 2 minutes : nous vous rappelons pour organiser la visite.")}
</div></section>

{bouche_oreille()}
{trust_band(marquee=True)}

<section class="section-alt"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">Zone d'intervention</span>
  <h2>Couvreur en Île-de-France, depuis Courtry</h2>
  <p>Nos équipes interviennent dans toute la Seine-et-Marne et les départements voisins.</p></div>
  <div class="dept-chips">{dept_chips()}</div>
  <details class="more-box"><summary>Voir les villes où nous intervenons</summary>{city_groups()}</details>
  <p class="center"><a class="more" href="/zones-intervention/">Toutes nos zones d'intervention →</a></p>
</div></section>
{en_bref()}
"""
    html += faq_html(faq, "Questions fréquentes sur nos travaux de toiture")
    html += cta_band()
    html += footer()
    write("/", html)


def couverture():
    trail = [("/", "Accueil"), ("/couverture/", "Couverture")]
    faq = [
        ("Quand faut-il refaire sa toiture ?",
         "Plusieurs signes doivent alerter : tuiles cassées, glissées ou poreuses, mousse abondante, traces d'humidité dans les combles, faîtage dégradé ou fuites répétées. Selon le matériau, une couverture dure de 30 ans (bac acier ancien, tuiles béton) à plus de 100 ans (ardoise naturelle, zinc bien entretenu)."),
        ("Combien coûte une réfection de toiture ?",
         "Le prix dépend de la surface, du matériau choisi, de l'accessibilité et de l'état de la charpente. Après visite, nous établissons un devis gratuit et détaillé, poste par poste."),
        ("Peut-on isoler la toiture en même temps ?",
         "Oui, c'est même le moment idéal. Entreprise RGE, nous pouvons intégrer l'isolation par l'extérieur (sarking) ou sous rampants, ce qui peut ouvrir droit à des aides à la rénovation énergétique selon votre situation."),
        ("Quel matériau choisir pour ma toiture ?",
         "Le choix dépend du style de la maison, de la pente du toit, des règles du PLU de votre commune et de votre budget. Nous vous conseillons lors de la visite entre tuiles, ardoise, zinc ou bac acier."),
    ]
    desc = "Réfection, rénovation et réparation de toiture en tuiles, ardoise, zinc, bac acier et toit-terrasse."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Couverture et rénovation de toiture", "/couverture/", desc), faq_ld(faq)]
    html = head("Couverture de toiture : tuile, ardoise, zinc, bac acier | Couvreur JMC",
                "Couverture de toiture en tuile, ardoise, zinc ou bac acier et toiture terrasse EPDM en Île-de-France. QUALIBAT & RGE, garantie décennale. Devis gratuit.",
                "/couverture/", lds)
    html += header("/couverture/")
    html += page_hero(trail, "Couverture", "Couverture de toiture : tuiles, ardoise, zinc et bac acier",
                      "Pose neuve ou réfection complète : nos couvreurs travaillent tous les matériaux de couverture, dans le respect des DTU et des règles d'urbanisme locales.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("pavillon", eager=True)}
    <h2>Votre toiture, première protection de votre maison</h2>
    <p>L'intégrité d'une maison dépend en grande partie de la solidité de sa toiture. Elle protège des intempéries, assure la stabilité de la structure, évite les remontées d'humidité et préserve la valeur de votre bien. Une couverture négligée, c'est le risque d'infiltrations, de charpente dégradée et de pertes de chaleur importantes.</p>
    <p>Couvreur à Courtry depuis 1985, JMC intervient sur les pavillons, les immeubles et les bâtiments publics de Seine-et-Marne, de Seine-Saint-Denis et de Paris.</p>

    <h2>Les couvertures que nous posons et rénovons</h2>
    <h3><a href="/toiture-tuile/">Toiture en tuiles plates et mécaniques</a></h3>
    <p>Matériau le plus répandu en Île-de-France, la tuile terre cuite offre une excellente longévité. Nous posons et remplaçons tuiles plates, tuiles mécaniques à emboîtement et tuiles canal, avec reprise du liteaunage, de l'écran sous-toiture et des faîtages.</p>
    <h3>Toiture en ardoise naturelle ou synthétique</h3>
    <p>L'ardoise naturelle, posée au crochet ou au clou, peut durer plus d'un siècle. L'ardoise synthétique (fibres-ciment) constitue une alternative plus économique. Nous intervenons en neuf comme en rénovation, y compris sur les brisis et les lucarnes.</p>
    {photo("meuliere")}
    <h3>Couverture en zinc</h3>
    <p>Signature des toits parisiens, dont le savoir-faire des couvreurs-zingueurs est inscrit au patrimoine culturel immatériel de l'UNESCO, la couverture zinc à joint debout ou à tasseaux convient aussi aux toitures à faible pente et aux extensions contemporaines.</p>
    <h3>Bac acier</h3>
    <p>Léger, rapide à poser et très durable, le bac acier, simple ou isolé (panneaux sandwich), est idéal pour les garages, ateliers, bâtiments industriels et extensions.</p>
    <h3>Toiture terrasse et étanchéité EPDM</h3>
    <p>Pour les toits plats, nous réalisons l'<a href="/etancheite-toiture-terrasse/">étanchéité des toitures terrasses</a> par membrane EPDM ou bitumineuse, avec reprise des descentes d'eaux pluviales.</p>

    <h2>Nos prestations de couverture</h2>
    <ul class="checks">
      <li>Réfection complète de toiture (dépose, écran sous-toiture, liteaunage, couverture neuve)</li>
      <li>Réparation de toiture et remplacement de tuiles ou d'ardoises cassées</li>
      <li>Reprise de faîtage, d'arêtiers et de rives</li>
      <li>Pose de fenêtres de toit et de lucarnes</li>
      <li>Isolation de toiture par l'extérieur (entreprise RGE)</li>
      <li>Nettoyage, démoussage et traitement hydrofuge</li>
    </ul>
    <p>Votre toiture est à bout de souffle ? Voir notre page <a href="/renovation-toiture/">rénovation et remplacement de toiture</a>. Elle est simplement encrassée ? Pensez au <a href="/nettoyage-toiture/">nettoyage et démoussage</a>. Vos gouttières débordent ? Découvrez nos travaux de <a href="/zinguerie/">zinguerie</a>. Votre toiture s'affaisse ? Il faut sans doute reprendre la <a href="/charpente/">charpente</a>.</p>
  </article>
  {aside()}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes sur la rénovation de toiture")
    html += cta_band("Votre toiture a besoin d'un diagnostic ?")
    html += footer()
    write("/couverture/", html)


def charpente():
    trail = [("/", "Accueil"), ("/charpente/", "Charpente")]
    faq = [
        ("Comment savoir si ma charpente est abîmée ?",
         "Une toiture qui ondule ou s'affaisse, des bois fendus, une poussière de bois au sol des combles, des traces d'humidité ou de champignons sont autant de signes qui imposent un diagnostic par un professionnel."),
        ("Peut-on renforcer une charpente plutôt que la remplacer ?",
         "Souvent, oui. Quand l'essentiel de la structure est sain, nous renforçons ou remplaçons uniquement les pièces dégradées (chevrons, pannes, entraits), ce qui est plus économique qu'une charpente neuve."),
        ("Peut-on modifier une charpente pour aménager des combles ?",
         "Oui. Une charpente à fermettes peut être transformée pour libérer l'espace des combles. Ces travaux nécessitent une étude de structure et, selon les cas, une déclaration préalable ou un permis de construire."),
    ]
    desc = "Pose de charpente neuve traditionnelle ou industrielle, renfort, réparation et modification de charpente."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Charpente", "/charpente/", desc), faq_ld(faq)]
    html = head("Charpentier à Courtry (77) : pose et renfort de charpente | JMC",
                "Charpentier couvreur en Seine-et-Marne : charpente traditionnelle ou industrielle, renfort, traitement, combles et extension. Devis gratuit.",
                "/charpente/", lds)
    html += header("/charpente/")
    html += page_hero(trail, "Charpente", "Charpentier en Seine-et-Marne : pose, renfort et réparation de charpente",
                      "La charpente porte votre toiture. Nos charpentiers la posent, la renforcent et l'adaptent à vos projets d'agrandissement ou d'aménagement de combles.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    <h2>La charpente, squelette de votre toiture</h2>
    <p>Qu'elle soit en bois, en métal ou en béton, la charpente supporte le poids de la couverture, la neige et le vent. Son bon état conditionne la durabilité de tout le toit. Chez JMC, charpente et couverture sont réalisées par la même entreprise : vous gagnez en coordination, en délais et en garantie.</p>

    <h2>Nos travaux de charpente</h2>
    <h3>Pose de charpente neuve traditionnelle ou industrielle</h3>
    <p>Pour une construction neuve, une extension ou une surélévation, nous posons des charpentes traditionnelles (assemblages en bois massif, pannes et chevrons) ou industrielles (fermettes), selon la portée, le budget et l'usage prévu des combles.</p>
    <h3>Renfort de charpente</h3>
    <p>Lorsque le bois a perdu de sa résistance (humidité, insectes xylophages, surcharge après changement de couverture), nous renforçons la structure : moisage, doublage de chevrons, ajout de pannes ou de jambes de force, puis traitement curatif et préventif.</p>
    <h3>Reprise et modification de charpente</h3>
    <p>Agrandissement, création de lucarnes, aménagement de combles : nous modifions la charpente existante pour l'adapter à votre projet, en toute sécurité.</p>

    <h2>Les signes qui doivent vous alerter</h2>
    <ul class="checks">
      <li>Ligne de faîtage ou versants qui se déforment</li>
      <li>Bois fendus, vermoulus ou présentant des galeries</li>
      <li>Traces d'humidité, de moisissure ou de champignons dans les combles</li>
      <li>Fuites récurrentes malgré des réparations de couverture</li>
    </ul>
    <p>Dans ces situations, un diagnostic complet s'impose avant toute <a href="/couverture/">réfection de couverture</a>.</p>

    <h2>Quelques chantiers de charpente</h2>
    <p>Rue de la Croix-Nivert et rue Raffet à Paris, pavillon à Maisons-Alfort, groupes scolaires à Montfermeil… Découvrez <a href="/nos-references/">nos références</a>.</p>
  </article>
  {aside()}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes sur la charpente")
    html += cta_band()
    html += footer()
    write("/charpente/", html)


def zinguerie():
    trail = [("/", "Accueil"), ("/zinguerie/", "Zinguerie")]
    faq = [
        ("Quel matériau choisir pour mes gouttières ?",
         "Le zinc est le plus courant en Île-de-France pour sa durabilité et son esthétique. Le cuivre est le plus noble et le plus durable. Le PVC et l'aluminium laqué sont des alternatives économiques ou décoratives. Nous vous conseillons selon votre maison et votre budget."),
        ("À quelle fréquence nettoyer ses gouttières ?",
         "Au minimum une fois par an, idéalement à l'automne après la chute des feuilles, et davantage si votre maison est entourée d'arbres. Des gouttières bouchées provoquent des débordements et des infiltrations en façade."),
        ("Pourquoi y a-t-il une fuite autour de ma cheminée ?",
         "L'entourage de cheminée (abergement) est l'un des points les plus sensibles d'une toiture. Un solin fissuré ou un abergement mal raccordé laisse passer l'eau : nous le reprenons en zinc ou en plomb."),
    ]
    desc = "Gouttières, descentes d'eaux pluviales, chéneaux, noues, entourages de cheminée et habillages en zinc et cuivre."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Zinguerie et gouttières", "/zinguerie/", desc), faq_ld(faq)]
    html = head("Zinguerie et gouttière zinc en Seine-et-Marne (77) | JMC Couverture",
                "Zingueur à Courtry (77) : pose et remplacement de gouttières zinc, descentes, chéneaux, noues, entourages de cheminée, habillages zinc et cuivre. Devis gratuit.",
                "/zinguerie/", lds)
    html += header("/zinguerie/")
    html += page_hero(trail, "Zinguerie", "Zinguerie et gouttières zinc : descentes, chéneaux et habillages",
                      "Évacuer l'eau de pluie et rendre étanches les points sensibles du toit : la zinguerie protège vos façades, vos fondations et votre charpente.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("mansarde", eager=True)}
    <h2>Le rôle essentiel de la zinguerie</h2>
    <p>La zinguerie regroupe tous les ouvrages métalliques qui recueillent et évacuent l'eau de pluie, ainsi que les raccords d'étanchéité entre la couverture et les autres éléments du bâtiment. Une gouttière percée ou un chéneau mal entretenu suffit à abîmer une façade, à créer des infiltrations ou à fragiliser les fondations.</p>
    <p>Nos zingueurs façonnent et posent sur mesure chaque élément, majoritairement en <strong>zinc</strong> et en <strong>cuivre</strong>, choisis pour leur résistance aux intempéries et leur longévité. Selon le projet et l'esthétique recherchée, nous proposons aussi le PVC et l'aluminium.</p>

    <h2>Nos prestations de zinguerie</h2>
    <h3>Gouttières et descentes d'eaux pluviales</h3>
    <p>Pose, remplacement et réparation de gouttières pendantes, havraises ou nantaises, et reprise des <a href="/etancheite-toiture-terrasse/">descentes d'eaux pluviales</a> avec leurs dauphins.</p>
    <h3>Chéneaux et noues</h3>
    <p>Réfection des <a href="/cheneau-noue-zinc/">chéneaux encaissés et des noues</a>, zones où l'eau se concentre et qui sont à l'origine de nombreuses fuites.</p>
    <h3>Entourages de cheminée et de fenêtres de toit</h3>
    <p>Abergements, <a href="/souche-cheminee-solin-abergement/">solins de cheminée</a> et bavettes pour assurer une étanchéité parfaite autour des cheminées, des lucarnes et des fenêtres de toit.</p>
    <h3>Habillages, rives et bardages zinc</h3>
    <p>Habillage de rives, de bandeaux, d'appuis de fenêtres et bardage de façade en zinc, pour une protection durable et une finition élégante.</p>
    <h3>Couvertures zinc et balcons en plomb</h3>
    <p>Nous réalisons également des <a href="/couverture/">couvertures en zinc</a> ainsi que des ouvrages en plomb, comme les balcons du boulevard de Sébastopol à Paris.</p>

    <h2>Entretien de vos gouttières</h2>
    <ul class="checks">
      <li>Nettoyage et débouchage des gouttières et descentes</li>
      <li>Contrôle des pentes et des fixations</li>
      <li>Reprise des soudures et des joints de dilatation</li>
      <li>Pose de crapaudines et de grilles pare-feuilles</li>
    </ul>
  {materiaux_block(["VMZINC", "Rheinzink"], "Les zincs que nous posons")}
  </article>
  {aside()}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes sur la zinguerie")
    html += cta_band()
    html += footer()
    write("/zinguerie/", html)


def renovation():
    trail = [("/", "Accueil"), ("/renovation-toiture/", "Rénovation de toiture")]
    faq = [
        ("Quand faut-il remplacer sa toiture plutôt que la réparer ?",
         "Quand les défauts se généralisent : tuiles poreuses ou gélives sur l'ensemble des versants, liteaux pourris, absence d'écran sous-toiture, réparations qui se succèdent. Au-delà de 30 à 50 ans pour une couverture en tuiles, une réfection complète revient souvent moins cher à terme qu'une succession de réparations."),
        ("Combien coûte le remplacement d'une toiture ?",
         "Le prix dépend de la surface, du matériau choisi, de la pente, de l'accès au chantier, de l'état de la charpente et des options (isolation, fenêtres de toit, zinguerie neuve). Nous établissons un devis gratuit, détaillé poste par poste, après une visite sur place."),
        ("Combien de temps durent les travaux ?",
         "Pour un pavillon, une réfection complète de couverture dure généralement d'une à trois semaines selon la surface, la complexité du toit et la météo. Votre maison reste protégée pendant toute la durée du chantier."),
        ("Faut-il une autorisation de la mairie ?",
         "Si vous changez l'aspect extérieur (matériau, couleur, ajout de fenêtres de toit), une déclaration préalable de travaux est en général nécessaire. Une réfection à l'identique en est souvent dispensée, mais les règles dépendent du PLU de votre commune : nous vérifions pour vous et pouvons gérer les démarches auprès de la mairie."),
        ("Peut-on bénéficier d'aides pour refaire sa toiture ?",
         "Le remplacement de la couverture seul n'est pas aidé, mais l'isolation de la toiture réalisée en même temps par une entreprise RGE comme JMC peut ouvrir droit à des aides à la rénovation énergétique (MaPrimeRénov', primes CEE, éco-prêt à taux zéro), selon vos revenus et les conditions en vigueur."),
    ]
    desc = "Remplacement et réfection complète de toiture : dépose, contrôle de charpente, écran sous-toiture, couverture neuve, zinguerie et isolation RGE."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Rénovation et remplacement de toiture", "/renovation-toiture/", desc), faq_ld(faq)]
    html = head("Rénovation de toiture en Seine-et-Marne et Île-de-France | JMC",
                "Remplacement et réfection complète de toiture en Île-de-France : tuiles, ardoise, zinc, isolation RGE. Couvreur depuis 1985. Devis gratuit.",
                "/renovation-toiture/", lds)
    html += header("/renovation-toiture/")
    html += page_hero(trail, "Rénovation de toiture", "Rénovation et remplacement de toiture en Seine-et-Marne et Île-de-France",
                      "Votre toiture a fait son temps ? Nous la remplaçons entièrement, de la charpente aux gouttières, avec une seule entreprise, un seul devis et une garantie décennale.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("meuliere", eager=True)}
    <h2>Pourquoi refaire sa toiture ?</h2>
    <p>Une toiture en tuiles dure en moyenne 30 à 50 ans, parfois davantage pour l'ardoise ou le zinc. Passé ce cap, les matériaux deviennent poreux, les liteaux se fragilisent et les réparations successives ne suffisent plus. Remplacer la couverture, c'est :</p>
    <ul class="checks">
      <li><strong>Protéger durablement</strong> la maison et sa charpente pour plusieurs décennies</li>
      <li><strong>Mieux isoler</strong> : la toiture représente jusqu'à 30 % des pertes de chaleur d'une maison mal isolée</li>
      <li><strong>Valoriser votre bien</strong> : une toiture neuve est un argument fort à la revente</li>
      <li><strong>Changer d'aspect</strong> : nouvelle teinte, nouveau matériau, ajout de fenêtres de toit</li>
    </ul>

    <h2>Les signes qu'il est temps de remplacer votre toiture</h2>
    <ul class="checks">
      <li>Tuiles poreuses, effritées ou cassées sur de grandes surfaces</li>
      <li>Toiture qui ondule ou s'affaisse</li>
      <li>Absence d'écran sous-toiture sur une couverture ancienne</li>
      <li>Combles mal isolés et factures de chauffage élevées</li>
      <li>Toiture de plus de 30 ans qui n'a jamais été rénovée</li>
    </ul>
    <p>Vous prévoyez des panneaux solaires ? Pensez à <a href="/toiture-avant-panneaux-photovoltaiques/">rénover la toiture avant leur installation</a>.</p>
    <p>Si votre couverture est saine mais simplement encrassée, un <a href="/nettoyage-toiture/">nettoyage et démoussage</a> peut suffire : nous vous le dirons honnêtement lors de la visite.</p>

    <h2>Les étapes d'une réfection complète</h2>
    <ol class="steps">
      <li><strong>Visite, diagnostic et devis gratuit</strong><br>État de la couverture, de la charpente, de la zinguerie et de l'isolation.</li>
      <li><strong>Installation du chantier</strong><br>Échafaudage, protections, benne à gravats.</li>
      <li><strong>Dépose de l'ancienne couverture</strong><br>Tuiles, liteaux et éléments usés sont retirés et évacués.</li>
      <li><strong>Contrôle et renfort de la charpente</strong><br>Remplacement des bois abîmés, traitement si nécessaire (voir <a href="/charpente/">charpente</a>).</li>
      <li><strong>Isolation (option RGE)</strong><br>Isolation par l'extérieur (sarking) ou sous rampants.</li>
      <li><strong>Écran sous-toiture, liteaunage et couverture neuve</strong><br>Pose dans les règles de l'art (DTU), faîtages et rives.</li>
      <li><strong>Finitions, zinguerie neuve et réception</strong><br>Débords de toit, sous-faces et peintures (voir <a href="/debord-de-toit-sous-face-finitions/">finitions</a>). Gouttières, descentes, noues et abergements (voir <a href="/zinguerie/">zinguerie</a>), nettoyage du chantier.</li>
    </ol>

    <h2>Quel matériau pour votre nouvelle toiture ?</h2>
    <p><a href="/toiture-tuile/">Tuiles</a> terre cuite plates ou mécaniques, ardoise naturelle ou synthétique, zinc, bac acier : nous vous conseillons selon le style de la maison, la pente et le PLU de votre commune. Découvrez le détail de chaque matériau sur notre page <a href="/couverture/">couverture</a>.</p>
    {reviews_block(['lily', 'richard'])}
  </article>
  {aside()}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes sur le remplacement de toiture")
    html += cta_band("Votre toiture a plus de 30 ans ?", "Faites-la diagnostiquer gratuitement par un couvreur certifié QUALIBAT et RGE.")
    html += footer()
    write("/renovation-toiture/", html)


def nettoyage():
    trail = [("/", "Accueil"), ("/nettoyage-toiture/", "Nettoyage de toiture")]
    faq = [
        ("À quelle fréquence faut-il nettoyer sa toiture ?",
         "En Île-de-France, un nettoyage avec traitement anti-mousse tous les 5 à 10 ans suffit généralement, davantage si la maison est entourée d'arbres ou si un versant est orienté au nord. Les gouttières, elles, se nettoient chaque année."),
        ("Le nettoyage haute pression abîme-t-il les tuiles ?",
         "Un jet trop puissant peut décaper la surface des tuiles en terre cuite et les rendre plus poreuses. Nous adaptons la méthode au matériau : brossage, pression modérée et produits adaptés, puis traitement."),
        ("Le démoussage suffit-il à prolonger la vie d'une toiture ?",
         "Sur une couverture saine, oui : un toit entretenu peut gagner de nombreuses années. Si les tuiles sont déjà poreuses, cassées ou si la toiture s'affaisse, un nettoyage ne suffira pas et nous vous conseillerons plutôt une rénovation."),
        ("Proposez-vous un entretien régulier de la toiture ?",
         "Oui. Nous réalisons des visites d'entretien : contrôle de la couverture et de la zinguerie, remplacement des tuiles abîmées, nettoyage des gouttières et démoussage si nécessaire, avec un compte rendu photo. La fréquence est adaptée à votre toiture."),
        ("Quelle est la meilleure période pour nettoyer son toit ?",
         "Le printemps et le début de l'automne sont idéaux : temps sec et températures douces permettent au traitement anti-mousse et à l'hydrofuge d'agir correctement."),
    ]
    desc = "Nettoyage de toiture, démoussage, traitement anti-mousse et hydrofuge, nettoyage des gouttières et entretien régulier par des couvreurs professionnels."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Nettoyage, démoussage et entretien de toiture", "/nettoyage-toiture/", desc), faq_ld(faq)]
    html = head("Nettoyage et démoussage de toiture en Seine-et-Marne (77) | JMC",
                "Nettoyage de toiture, démoussage, traitement hydrofuge et entretien en Seine-et-Marne et Île-de-France, par des couvreurs depuis 1985. Devis gratuit.",
                "/nettoyage-toiture/", lds)
    html += header("/nettoyage-toiture/")
    html += page_hero(trail, "Nettoyage et entretien", "Nettoyage et démoussage de toiture par des couvreurs",
                      "Mousses, lichens, traces noires : redonnez à votre toit son aspect d'origine et prolongez sa durée de vie, avec une entreprise de couverture qui sait aussi vérifier et remplacer les tuiles abîmées.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("pavillon", eager=True)}
    <h2>Pourquoi faire nettoyer sa toiture ?</h2>
    <p>Les mousses et lichens retiennent l'humidité dans les tuiles. Avec le gel, l'eau fait éclater la terre cuite, les tuiles deviennent poreuses et la couverture vieillit prématurément. Un nettoyage régulier :</p>
    <ul class="checks">
      <li>prolonge la durée de vie de votre couverture ;</li>
      <li>évite que les débris bouchent les gouttières et les descentes ;</li>
      <li>redonne à la maison un aspect propre et soigné, un atout pour sa valeur.</li>
    </ul>

    <h2>Notre prestation de nettoyage de toit</h2>
    <ol class="steps">
      <li><strong>Inspection de la toiture</strong><br>Nous vérifions l'état des tuiles, des faîtages et de la zinguerie avant d'intervenir.</li>
      <li><strong>Démoussage</strong><br>Retrait des mousses par brossage et nettoyage à pression adaptée au matériau.</li>
      <li><strong>Remplacement des tuiles abîmées</strong><br>Les tuiles cassées ou poreuses repérées sont remplacées : c'est l'avantage de faire appel à un couvreur.</li>
      <li><strong>Traitement anti-mousse et hydrofuge</strong><br>Pour retarder la repousse et protéger les tuiles de l'humidité.</li>
      <li><strong>Nettoyage des gouttières</strong><br>Évacuation des débris, contrôle des descentes et des fixations.</li>
    </ol>

    <h2>L'entretien régulier de votre toiture</h2>
    <p>Une toiture bien entretenue dure beaucoup plus longtemps. Nous proposons un entretien régulier, à la fréquence adaptée à votre toiture et à son environnement :</p>
    <ul class="checks">
      <li>Visite de contrôle de la couverture, des faîtages, des rives et des fenêtres de toit</li>
      <li>Remplacement des tuiles ou ardoises cassées ou déplacées</li>
      <li>Nettoyage des gouttières, chéneaux et descentes</li>
      <li>Vérification de la zinguerie : noues, solins, abergements</li>
      <li>Démoussage et traitement lorsque c'est nécessaire</li>
      <li>Compte rendu avec photos et conseils pour anticiper les travaux</li>
    </ul>
    <h2>Tous types de toitures</h2>
    <p>Tuiles mécaniques ou plates en terre cuite, tuiles béton, ardoises, toitures terrasses : chaque matériau demande une méthode et des produits spécifiques. Nos couvreurs les connaissent tous (voir nos <a href="/couverture/">types de couverture</a>).</p>

    <h2>Nettoyer ou remplacer ?</h2>
    <p>Un nettoyage est efficace sur une toiture saine. Si nous constatons que les tuiles sont trop dégradées, que la toiture s'affaisse ou qu'elle n'a pas d'écran sous-toiture, nous vous le dirons et vous proposerons un devis de <a href="/renovation-toiture/">rénovation de toiture</a>. Vous pourrez comparer les deux options en toute transparence.</p>
  </article>
  {aside()}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes sur le nettoyage de toiture")
    html += cta_band("Votre toit est envahi par la mousse ?", "Demandez un devis de nettoyage gratuit et sans engagement.")
    html += footer()
    write("/nettoyage-toiture/", html)


def maison_neuve():
    trail = [("/", "Accueil"), ("/toiture-maison-neuve/", "Toiture de maison neuve")]
    faq = [
        ("Je fais construire ma maison : puis-je choisir mon couvreur ?",
         "Oui si vous construisez avec un architecte, un maître d'œuvre ou en lots séparés : vous signez directement avec chaque entreprise. Avec un contrat de construction de maison individuelle (CCMI), c'est en principe le constructeur qui choisit ses sous-traitants, mais vous pouvez lui demander de travailler avec nous."),
        ("À quel moment du chantier intervenez-vous ?",
         "Dès que la maçonnerie est arasée et les murs prêts : nous posons la charpente, puis la couverture et la zinguerie pour mettre la maison hors d'eau, avant l'intervention des menuisiers et des plaquistes. Contactez-nous dès l'obtention du permis de construire pour réserver votre créneau."),
        ("Quels documents fournissez-vous pour mon assurance dommages-ouvrage ?",
         "Nous vous remettons notre attestation d'assurance décennale et de responsabilité civile en cours de validité, ainsi que nos qualifications QUALIBAT et RGE, avant le démarrage du chantier."),
        ("Pouvez-vous aussi réaliser l'isolation de la toiture ?",
         "Oui. Entreprise RGE, nous pouvons intégrer l'isolation de la toiture à votre construction, en cohérence avec les exigences de la réglementation environnementale RE2020 définies par votre bureau d'études thermiques."),
        ("Travaillez-vous aussi sur les extensions et surélévations ?",
         "Oui, nous réalisons la charpente, la couverture et la zinguerie des extensions, surélévations et aménagements de combles, avec le même niveau d'exigence que pour une maison neuve."),
    ]
    desc = "Charpente, couverture et zinguerie de maisons neuves pour les particuliers qui font construire, avec le savoir-faire acquis sur les programmes des promoteurs immobiliers."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Toiture de maison neuve", "/toiture-maison-neuve/", desc), faq_ld(faq)]
    html = head("Toiture de maison neuve : charpente et couverture | JMC",
                "Vous faites construire ? JMC, couvreur des promoteurs depuis 1985, réalise la charpente, la couverture et la zinguerie de votre maison neuve. Devis gratuit.",
                "/toiture-maison-neuve/", lds)
    html += header("/toiture-maison-neuve/")
    html += page_hero(trail, "Maison neuve · Construction", "Toiture de maison neuve : l'expertise des promoteurs au service des particuliers",
                      "Depuis 1985, les grands promoteurs immobiliers nous confient la charpente et la couverture de leurs programmes neufs. Vous faites construire votre maison ? Profitez du même savoir-faire, en direct.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("equipe", eager=True)}
    <h2>Le savoir-faire de la promotion immobilière, pour votre maison</h2>
    <p>Bouygues Immobilier, Kaufman &amp; Broad, Nexity : la société JMC intervient depuis des années dans la <a href="/couvreur-promotion-immobiliere/">promotion immobilière</a>, pour des promoteurs et des architectes, sur des programmes de logements neufs en Île-de-France. Ces chantiers exigent une rigueur particulière : respect strict des plannings, conformité aux normes, contrôles de bureaux de contrôle, finitions irréprochables.</p>
    <p>C'est cette même organisation que nous mettons au service des <strong>particuliers qui font construire leur maison</strong>. Vous bénéficiez d'une entreprise structurée, équipée et assurée, avec l'écoute et la souplesse d'une entreprise familiale.</p>

    <h2>Ce que nous réalisons sur votre maison neuve</h2>
    <ul class="checks">
      <li><strong>Charpente</strong> traditionnelle ou industrielle (fermettes), adaptée à vos plans et à l'usage des combles (voir <a href="/charpente/">charpente</a>)</li>
      <li><strong>Couverture</strong> en tuiles, ardoise, zinc ou bac acier, selon le PLU et le style de la maison (voir <a href="/couverture/">couverture</a>)</li>
      <li><strong>Zinguerie</strong> : gouttières, descentes, noues, abergements, habillages (voir <a href="/zinguerie/">zinguerie</a>)</li>
      <li><strong>Fenêtres de toit</strong> et lucarnes</li>
      <li><strong>Isolation de toiture</strong> par une entreprise RGE, en cohérence avec la RE2020</li>
      <li><strong>Mise hors d'eau</strong> rapide pour ne pas retarder les autres corps de métier</li>
      <li><strong>Finitions</strong> : débords de toit, sous-faces et <a href="/auvent-marquise-sur-mesure/">auvent sur mesure</a> pour l'entrée</li>
    </ul>

    <h2>Pourquoi nous confier la toiture de votre construction</h2>
    <ul class="checks">
      <li><strong>Une seule entreprise</strong> pour la charpente, la couverture et la zinguerie : moins d'interfaces, moins de risques</li>
      <li><strong>Des délais tenus</strong> : nos équipes et notre flotte de véhicules sont dimensionnées pour les plannings exigeants de la promotion immobilière</li>
      <li><strong>Une coordination facilitée</strong> avec votre architecte, votre maçon et votre menuisier</li>
      <li><strong>Des garanties solides</strong> : assurance décennale, QUALIBAT et RGE, attestations fournies pour votre dommages-ouvrage</li>
      <li><strong>Couvreur depuis 1985</strong> et plus de 1 500 chantiers réalisés</li>
    </ul>

    <h2>Comment ça se passe ?</h2>
    <ol class="steps">
      <li><strong>Envoyez-nous vos plans</strong><br>Plans du permis de construire, coupes et notice descriptive suffisent pour un premier chiffrage.</li>
      <li><strong>Étude et devis gratuit</strong><br>Choix du type de charpente, du matériau de couverture et des options, devis détaillé.</li>
      <li><strong>Planification</strong><br>Nous calons notre intervention avec votre maçon pour enchaîner sans temps mort.</li>
      <li><strong>Pose et mise hors d'eau</strong><br>Charpente, couverture et zinguerie, puis réception des travaux.</li>
      <li><strong>Contrôle qualité et SAV</strong><br>Vérification par notre équipe qualité interne avant réception, puis suivi par notre SAV.</li>
    </ol>
    <p>Également pour vos <strong>extensions, surélévations et aménagements de combles</strong>. Découvrez nos <a href="/nos-references/">références</a>.</p>
  </article>
  {aside("Vous faites construire ?")}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes sur la toiture d'une maison neuve")
    html += cta_band("Vous avez obtenu votre permis de construire ?", "Envoyez-nous vos plans : étude et devis gratuits pour la toiture de votre maison.")
    html += footer()
    write("/toiture-maison-neuve/", html)


def isolation():
    trail = [("/", "Accueil"), ("/isolation-toiture/", "Isolation de toiture")]
    faq = [
        ("Quelle est la différence entre le sarking et l'isolation sous rampants ?",
         "Le sarking consiste à poser l'isolant par l'extérieur, au-dessus des chevrons, lors de la réfection de la couverture : il supprime les ponts thermiques et préserve le volume habitable. L'isolation sous rampants se pose par l'intérieur, entre et sous les chevrons : elle est adaptée quand la couverture est en bon état."),
        ("Quelles aides pour isoler sa toiture ?",
         "Réalisés par une entreprise RGE comme JMC, vos travaux d'isolation peuvent ouvrir droit à MaPrimeRénov', aux primes CEE, à l'éco-prêt à taux zéro et à une TVA réduite à 5,5 %, selon vos revenus, votre logement et les conditions en vigueur au moment des travaux. Une résistance thermique minimale est exigée (en général R ≥ 6 m².K/W en rampants et R ≥ 7 m².K/W en combles perdus)."),
        ("Isoler la toiture, est-ce utile aussi en été ?",
         "Oui. Avec un isolant dense comme la fibre de bois, la chaleur met plus longtemps à traverser la toiture : les pièces sous les combles restent nettement plus fraîches pendant les fortes chaleurs."),
        ("Peut-on isoler sans refaire la couverture ?",
         "Oui, par l'intérieur (sous rampants ou combles perdus). Mais si votre couverture doit être refaite dans les prochaines années, il est plus judicieux de combiner les deux chantiers : l'échafaudage est mutualisé et l'isolation par l'extérieur devient possible."),
    ]
    desc = "Isolation de toiture par l'extérieur (sarking), sous rampants et combles, par une entreprise RGE : confort, économies d'énergie et aides financières."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Isolation de toiture", "/isolation-toiture/", desc), faq_ld(faq)]
    html = head("Isolation de toiture et sarking par un couvreur RGE | JMC",
                "Isolation de toiture par l'extérieur (sarking) ou sous rampants par un couvreur RGE en Île-de-France. Confort, économies, aides possibles. Devis gratuit.",
                "/isolation-toiture/", lds)
    html += header("/isolation-toiture/")
    html += page_hero(trail, "Isolation · Entreprise RGE", "Isolation de toiture et sarking par un couvreur RGE en Île-de-France",
                      "Jusqu'à 30 % des pertes de chaleur d'une maison mal isolée passent par le toit. Nous isolons votre toiture par l'extérieur ou par l'intérieur, idéalement en même temps que sa rénovation.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("drone", eager=True)}
    <h2>Pourquoi isoler votre toiture ?</h2>
    <ul class="checks">
      <li><strong>Moins de dépenses de chauffage</strong> : la toiture est le premier poste de déperdition d'une maison non isolée.</li>
      <li><strong>Un vrai confort d'été</strong> : des combles habitables enfin vivables pendant les canicules.</li>
      <li><strong>Une maison mieux valorisée</strong> : l'isolation améliore l'étiquette du DPE, déterminante à la vente comme à la location.</li>
      <li><strong>Des aides financières</strong> : parce que nous sommes certifiés RGE (voir <a href="/aides-renovation-energetique/">aides et financement</a>).</li>
    </ul>

    <h2>Nos techniques d'isolation de toiture</h2>
    <h3>Isolation par l'extérieur (sarking)</h3>
    <p>Lors d'une <a href="/renovation-toiture/">rénovation de toiture</a>, la couverture est déposée et des panneaux isolants rigides (fibre de bois, polyuréthane) sont posés en continu au-dessus des chevrons, avant la nouvelle couverture. Avantages : aucun pont thermique, aucun volume perdu à l'intérieur, charpente apparente préservée.</p>
    <h3><a href="/isolation-rampants/">Isolation sous rampants</a></h3>
    <p>Pour des combles aménagés dont la couverture est saine, nous posons l'isolant entre et sous les chevrons (laine minérale, fibre de bois, ouate de cellulose), avec un pare-vapeur soigneusement raccordé pour garantir l'étanchéité à l'air.</p>
    <h3><a href="/isolation-combles-perdus/">Isolation des combles perdus</a></h3>
    <p>Pour des combles non aménagés, l'isolant est déroulé ou soufflé sur le plancher : une solution rapide et très rentable. Voir notre page dédiée à l'<a href="/isolation-combles-perdus/">isolation des combles perdus par soufflage</a>.</p>

    <h2>Isolation et rénovation : le bon moment</h2>
    <p>Le meilleur moment pour isoler, c'est quand on refait la couverture. L'échafaudage est déjà en place, la charpente est accessible et l'isolation par l'extérieur devient possible. C'est aussi le cas avant l'installation de <a href="/toiture-avant-panneaux-photovoltaiques/">panneaux photovoltaïques</a>, ou pour une <a href="/toiture-maison-neuve/">maison neuve</a>, où nous intégrons l'isolation de la toiture aux exigences de la RE2020.</p>

    {reviews_block(['richard', 'lily'])}
    <h2>Aides financières</h2>
    <p>Entreprise <strong>RGE</strong>, JMC vous permet de prétendre aux aides à la rénovation énergétique : MaPrimeRénov', primes CEE, éco-prêt à taux zéro et TVA à 5,5 %, selon votre situation et les règles en vigueur. Nous vous remettons un devis conforme aux exigences de ces dispositifs.</p>
  </article>
  {aside("Isolation par un couvreur RGE")}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes sur l'isolation de toiture")
    html += cta_band("Envie d'une maison plus confortable ?", "Étude gratuite de l'isolation de votre toiture, aides comprises.")
    html += footer()
    write("/isolation-toiture/", html)


def zinc_bardage():
    trail = [("/", "Accueil"), ("/couverture-zinc-bardage/", "Couverture zinc et bardage")]
    faq = [
        ("Quelle est la durée de vie d'une couverture en zinc ?",
         "Bien conçue et bien posée, une couverture en zinc dure couramment de 50 à 100 ans. Le zinc se protège naturellement par sa patine et demande très peu d'entretien."),
        ("Le zinc convient-il à une toiture à faible pente ?",
         "Oui, c'est l'un de ses grands atouts : posé à joint debout, le zinc s'adapte aux toitures à faible pente, aux monopentes et aux formes courbes, très prisées en architecture contemporaine."),
        ("Peut-on associer bardage zinc et isolation par l'extérieur ?",
         "Oui. Le bardage zinc se pose en façade ventilée : l'isolant est fixé sur le mur, une lame d'air circule derrière le zinc, ce qui protège l'isolant et assure la durabilité de l'ensemble."),
        ("Quelles précautions avec le zinc ?",
         "Le zinc ne doit pas recevoir l'eau de ruissellement d'une surface en cuivre, ni être en contact direct avec certains bois acides (chêne, châtaignier, red cedar), le plâtre ou le ciment frais. Ces points font partie de notre étude de détail."),
        ("Travaillez-vous avec mon architecte ?",
         "Oui, c'est notre quotidien. Nous étudions les plans, proposons des solutions techniques, réalisons le calepinage et les échantillons, et respectons les intentions architecturales jusque dans les détails d'exécution."),
    ]
    desc = "Couverture zinc à joint debout, bardage zinc de façade et habillages pour maisons d'architecte, en neuf comme en rénovation."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Couverture zinc et bardage zinc", "/couverture-zinc-bardage/", desc), faq_ld(faq)]
    html = head("Toiture zinc, couverture zinc et bardage zinc en Île-de-France | JMC",
                "Couvreur-zingueur pour maisons d'architecte : couverture zinc à joint debout, bardage de façade, lucarnes et habillages, en Île-de-France.",
                "/couverture-zinc-bardage/", lds)
    html += header("/couverture-zinc-bardage/")
    html += page_hero(trail, "Maison d'architecte", "Toiture zinc et bardage zinc pour maisons d'architecte",
                      "Toitures à joint debout, façades en zinc, lucarnes et habillages sur mesure : nos couvreurs-zingueurs donnent forme aux projets des architectes, en neuf comme en rénovation.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("mansarde", eager=True)}
    <h2>Le zinc, matériau de prédilection des architectes</h2>
    <p>Durable, léger, recyclable, le zinc se plie à toutes les formes : toitures à faible pente, monopentes, courbes, brisis de mansardes, façades entières. Sa patine naturelle, ou ses versions prépatinées gris clair et anthracite, s'accordent aussi bien avec une maison bourgeoise qu'avec une architecture contemporaine.</p>
    <p>C'est aussi un savoir-faire profondément francilien : celui des <a href="/couvreur-paris/">couvreurs-zingueurs parisiens</a> est inscrit depuis 2024 au patrimoine culturel immatériel de l'UNESCO.</p>

    <h2>Nos réalisations en zinc</h2>
    <h3>Couverture zinc à joint debout ou à tasseaux</h3>
    <p>Pose traditionnelle sur voligeage ventilé, pour toitures neuves, extensions et surélévations, avec tous les accessoires : faîtages, rives, noues, chéneaux encaissés.</p>
    <h3>Bardage zinc de façade</h3>
    <p>Joint debout vertical ou horizontal, cassettes, clins : nous habillons vos façades en zinc sur ossature ventilée, compatible avec l'isolation thermique par l'extérieur.</p>
    <h3>Zinc naturel, quartz, anthracite ou coloré</h3>
    <p>Zinc naturel qui se patine avec le temps, zinc prépatiné gris clair (type quartz) ou anthracite, zinc pigmenté de couleur : nous vous présentons les aspects possibles et réalisons des échantillons avec votre architecte.</p>
    <h3>Extension et surélévation en zinc</h3>
    <p>Pour une extension contemporaine ou une surélévation, le zinc à joint debout habille toiture et façades d'un seul matériau, avec une grande légèreté pour la structure existante.</p>
    <h3>Lucarnes, brisis et habillages</h3>
    <p>Lucarnes et brisis de <a href="/toiture-mansardee-brisis-terrasson/">toitures mansardées</a>, <a href="/chien-assis-lucarne/">chiens-assis</a>, couronnements d'acrotères, encadrements de baies, avancées de toit et ornements : le zinc permet des finitions d'une grande précision.</p>
    {photo("drone")}

    <h2>Une méthode pensée pour les projets d'architecte</h2>
    <ul class="checks">
      <li><strong>Étude des plans</strong> et des détails avec l'architecte dès la conception</li>
      <li><strong>Choix des finitions</strong> : aspect, teinte, largeur des bacs, sens de pose</li>
      <li><strong>Calepinage</strong> et échantillons avant fabrication</li>
      <li><strong>Façonnage sur mesure</strong> et pose par nos propres zingueurs</li>
      <li><strong>Respect des règles de l'art</strong> (DTU) : ventilation, dilatation, compatibilité des matériaux</li>
    </ul>
    <p>Ce même savoir-faire sert aussi aux <a href="/toiture-maison-neuve/">maisons neuves</a> plus classiques et à la <a href="/zinguerie/">zinguerie</a> de tous types de toitures.</p>
  {materiaux_block(["VMZINC", "Rheinzink"], "Les zincs que nous posons")}
  </article>
  {aside("Votre projet en zinc")}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes sur le zinc et le bardage")
    html += cta_band("Un projet d'architecte en zinc ?", "Envoyez-nous vos plans : étude technique et devis gratuits.")
    html += footer()
    write("/couverture-zinc-bardage/", html)


VILLES = [
    {"slug": "couvreur-saint-maur-des-fosses", "name": "Saint-Maur-des-Fossés", "dept": "Val-de-Marne", "num": "94",
     "cp": "94100 / 94210",
     "lead": "Maisons bourgeoises, villas du début du XXe siècle et pavillons en meulière : nous rénovons, isolons et entretenons les toitures de Saint-Maur-des-Fossés, de La Varenne au Parc-Saint-Maur.",
     "texte": [
         "Nichée dans une boucle de la Marne, Saint-Maur-des-Fossés compte parmi les communes les plus résidentielles du Val-de-Marne. Ses rues bordées de villas et de maisons de maître offrent une grande variété de toitures : ardoise, tuile plate, tuile mécanique, brisis en zinc, lucarnes ouvragées et épis de faîtage.",
         "Ces couvertures anciennes demandent un vrai savoir-faire de couvreur-zingueur : respecter le caractère de la maison tout en lui apportant l'étanchéité et l'isolation d'aujourd'hui. C'est exactement ce que nous faisons depuis 1985.",
     ],
     "quartiers": ["La Varenne-Saint-Hilaire", "Le Parc-Saint-Maur", "Adamville", "Champignol", "La Pie", "Saint-Maur-Créteil", "Les Mûriers"],
     "voisines": ["Joinville-le-Pont", "Champigny-sur-Marne", "Créteil", "Bonneuil-sur-Marne", "Chennevières-sur-Marne"]},
    {"slug": "couvreur-nogent-sur-marne", "name": "Nogent-sur-Marne", "dept": "Val-de-Marne", "num": "94", "cp": "94130",
     "lead": "Maisons de maître, villas Belle Époque et pavillons en meulière des coteaux de la Marne : votre couvreur à Nogent-sur-Marne pour la rénovation, l'isolation et les toitures en zinc.",
     "texte": [
         "Sur les coteaux qui dominent la Marne, Nogent-sur-Marne mêle demeures bourgeoises, villas du début du XXe siècle, pavillons en meulière et petits immeubles de caractère. Les toitures y sont souvent complexes : fortes pentes, brisis d'ardoise, lucarnes, chéneaux et ornements en zinc.",
         "Nous intervenons à Nogent-sur-Marne pour des réfections complètes, des isolations par l'extérieur, des travaux de zinguerie fine et l'entretien de toitures anciennes, avec le souci de préserver l'élégance de ces maisons.",
     ],
     "quartiers": [],
     "voisines": ["Le Perreux-sur-Marne", "Fontenay-sous-Bois", "Vincennes", "Joinville-le-Pont", "Champigny-sur-Marne"]},
    {"slug": "couvreur-le-perreux-sur-marne", "name": "Le Perreux-sur-Marne", "dept": "Val-de-Marne", "num": "94", "cp": "94170",
     "lead": "Maisons en meulière, villas des bords de Marne et maisons contemporaines : votre couvreur au Perreux-sur-Marne pour rénover, isoler et entretenir votre toiture.",
     "texte": [
         "Commune résidentielle des bords de Marne, Le Perreux-sur-Marne est réputé pour ses maisons en meulière, ses villas du début du XXe siècle et ses rues pavillonnaires arborées. Beaucoup de ces toitures en tuiles mécaniques ou en ardoise approchent de l'âge d'une réfection complète.",
         "Nous accompagnons les propriétaires perreuxiens dans la rénovation de leur couverture, l'isolation de leurs combles et la réalisation d'extensions et de surélévations en zinc, en respectant l'architecture de chaque maison.",
     ],
     "quartiers": [],
     "voisines": ["Nogent-sur-Marne", "Bry-sur-Marne", "Neuilly-Plaisance", "Fontenay-sous-Bois", "Champigny-sur-Marne"]},
    {"slug": "couvreur-lagny-sur-marne", "name": "Lagny-sur-Marne", "dept": "Seine-et-Marne", "num": "77", "cp": "77400",
     "lead": "Centre historique, maisons bourgeoises des bords de Marne et quartiers pavillonnaires : votre couvreur à Lagny-sur-Marne, tout près de notre siège de Courtry.",
     "texte": [
         "Ville historique des bords de Marne, Lagny-sur-Marne associe un centre ancien aux toitures de tuiles plates, des maisons bourgeoises et des quartiers pavillonnaires plus récents. Chaque époque a ses matériaux et ses points faibles, que nos couvreurs connaissent bien.",
         "Implantés à quelques kilomètres, à Courtry, nous intervenons rapidement à Lagny-sur-Marne et dans les communes voisines pour la rénovation, l'isolation, le nettoyage de toiture et la construction de maisons neuves.",
     ],
     "quartiers": [],
     "voisines": ["Thorigny-sur-Marne", "Saint-Thibault-des-Vignes", "Pomponne", "Montévrain", "Conches-sur-Gondoire", "Chanteloup-en-Brie"]},
    {"slug": "couvreur-ozoir-la-ferriere", "name": "Ozoir-la-Ferrière", "dept": "Seine-et-Marne", "num": "77", "cp": "77330",
     "lead": "Villas, maisons individuelles et constructions récentes en bordure de la forêt d'Armainvilliers : votre couvreur à Ozoir-la-Ferrière pour rénover, isoler et construire.",
     "texte": [
         "Commune résidentielle en bordure de la forêt d'Armainvilliers, Ozoir-la-Ferrière est composée en grande partie de maisons individuelles, des villas anciennes aux maisons contemporaines. L'environnement boisé favorise les mousses et l'encrassement des gouttières : l'entretien de la toiture y est essentiel.",
         "Nous intervenons à Ozoir-la-Ferrière pour le nettoyage et le démoussage, la rénovation complète de toitures, l'isolation par l'extérieur et la toiture des maisons neuves, avec des finitions dignes des plus belles propriétés.",
     ],
     "quartiers": [],
     "voisines": ["Gretz-Armainvilliers", "Lésigny", "Pontault-Combault", "Roissy-en-Brie", "Férolles-Attilly", "Tournan-en-Brie"]},
    {"slug": "couvreur-bussy-saint-georges", "name": "Bussy-Saint-Georges", "dept": "Seine-et-Marne", "num": "77", "cp": "77600",
     "lead": "Maisons individuelles récentes, programmes neufs et constructions d'architecte : votre couvreur à Bussy-Saint-Georges, au cœur du Val de Marne-la-Vallée.",
     "texte": [
         "Ville nouvelle du secteur de Marne-la-Vallée, Bussy-Saint-Georges s'est fortement développée depuis les années 1990. Ses nombreuses maisons individuelles arrivent à l'âge du premier gros entretien de toiture, tandis que de nouvelles constructions continuent de sortir de terre.",
         "Notre expérience des programmes de promotion immobilière est un atout pour les Buxangeorgiens : toiture de maison neuve, extensions, nettoyage et traitement des toitures des années 1990-2000, isolation et zinguerie.",
     ],
     "quartiers": [],
     "voisines": ["Ferrières-en-Brie", "Collégien", "Jossigny", "Montévrain", "Bussy-Saint-Martin", "Lagny-sur-Marne"]},
]



def _v(name, dept, num, cp, lead, p1, p2, voisines):
    import unicodedata
    slug = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    slug = "couvreur-" + "".join(c if c.isalnum() else "-" for c in slug).strip("-").replace("--", "-")
    return {"slug": slug, "name": name, "dept": dept, "num": num, "cp": cp, "lead": lead,
            "texte": [p1, p2], "quartiers": [], "voisines": voisines}


ABF = ("Une grande partie de la commune est couverte par des protections patrimoniales : les travaux de toiture y sont "
       "souvent soumis à l'avis de l'Architecte des Bâtiments de France. Nous connaissons ces exigences (matériaux, teintes, "
       "lucarnes, zinguerie) et pouvons gérer pour vous le dossier de déclaration préalable.")

VILLES += [
    _v("Fontainebleau", "Seine-et-Marne", "77", "77300",
       "Hôtels particuliers, maisons bourgeoises et villas en lisière de forêt : votre couvreur à Fontainebleau pour des toitures dignes de la cité impériale.",
       "Autour de son château, inscrit au patrimoine mondial de l'UNESCO, Fontainebleau aligne hôtels particuliers, maisons de maître et villas cachées dans la verdure de la forêt. Ardoise, tuile plate de pays, brisis, lucarnes ouvragées et zinguerie fine composent des toitures exigeantes.",
       ABF, ["Avon", "Samois-sur-Seine", "Bois-le-Roi", "Barbizon", "Héricy", "Thomery"]),
    _v("Barbizon", "Seine-et-Marne", "77", "77630",
       "Maisons en pierre, longères et propriétés du village des peintres : votre couvreur à Barbizon pour rénover et préserver les toitures anciennes.",
       "Village des peintres de l'École de Barbizon, à l'orée de la forêt de Fontainebleau, Barbizon a conservé ses maisons en pierre, ses longères et ses belles propriétés aux toitures de tuiles plates anciennes. Leur rénovation exige de respecter le caractère des lieux, des matériaux à la pose.",
       ABF, ["Fontainebleau", "Chailly-en-Bière", "Saint-Martin-en-Bière", "Arbonne-la-Forêt", "Cély"]),
    _v("Neuilly-sur-Seine", "Hauts-de-Seine", "92", "92200",
       "Hôtels particuliers, villas et immeubles haussmanniens : votre couvreur-zingueur à Neuilly-sur-Seine pour les particuliers et les copropriétés.",
       "Entre le bois de Boulogne et la Seine, Neuilly-sur-Seine réunit hôtels particuliers, villas et immeubles de standing aux toitures en zinc et en ardoise, avec combles mansardés, lucarnes et terrassons. Ces couvertures exigent le savoir-faire des couvreurs-zingueurs parisiens.",
       "Nous intervenons pour les propriétaires comme pour les syndics de copropriété : réfection de couverture zinc, isolation des combles, remplacement de fenêtres de toit et restauration de lucarnes.",
       ["Levallois-Perret", "Courbevoie", "Puteaux", "Paris 16e", "Paris 17e"]),
    _v("Boulogne-Billancourt", "Hauts-de-Seine", "92", "92100",
       "Villas des années 1920-1930, maisons de ville et immeubles : votre couvreur à Boulogne-Billancourt.",
       "Boulogne-Billancourt est connue pour ses villas modernistes des années 1920-1930, dont plusieurs signées Le Corbusier ou Mallet-Stevens, mais aussi pour ses maisons de ville, ses quartiers résidentiels proches du bois de Boulogne et ses nombreux immeubles en copropriété.",
       "Toitures-terrasses, couvertures zinc, ardoise ou tuiles : nous rénovons, isolons et entretenons tous les types de toits, pour les particuliers comme pour les syndics.",
       ["Paris 16e", "Issy-les-Moulineaux", "Saint-Cloud", "Sèvres", "Meudon"]),
    _v("Saint-Cloud", "Hauts-de-Seine", "92", "92210",
       "Villas de Montretout, maisons bourgeoises et immeubles de caractère : votre couvreur à Saint-Cloud.",
       "Accrochée aux coteaux face à Paris, à côté de son domaine national, Saint-Cloud est une commune résidentielle prisée, des villas du quartier de Montretout aux maisons bourgeoises et immeubles du centre. Ardoise, zinc, tuiles et lucarnes composent des toitures variées.",
       ABF, ["Garches", "Vaucresson", "Sèvres", "Boulogne-Billancourt", "Suresnes"]),
    _v("Sceaux", "Hauts-de-Seine", "92", "92330",
       "Maisons bourgeoises, villas et centre ancien près du parc : votre couvreur à Sceaux.",
       "Autour de son célèbre parc dessiné par Le Nôtre, Sceaux offre un cadre résidentiel recherché : maisons bourgeoises, villas en meulière et centre ancien aux toitures de tuiles et d'ardoise. Beaucoup de ces couvertures centenaires arrivent à l'âge d'une rénovation complète.",
       ABF, ["Bourg-la-Reine", "Antony", "Fontenay-aux-Roses", "Châtenay-Malabry", "Le Plessis-Robinson"]),
    _v("Ville-d'Avray", "Hauts-de-Seine", "92", "92410",
       "Villas et propriétés entre étangs et forêt : votre couvreur à Ville-d'Avray.",
       "Nichée entre la forêt de Fausses-Reposes et les étangs peints par Corot, Ville-d'Avray est une commune résidentielle et boisée, faite de villas et de propriétés aux toitures souvent anciennes. L'environnement forestier favorise mousses et encrassement des gouttières.",
       "Nous assurons la rénovation de ces toitures, leur isolation, mais aussi leur nettoyage et l'entretien de la zinguerie, pour préserver durablement votre maison.",
       ["Sèvres", "Chaville", "Marnes-la-Coquette", "Saint-Cloud"]),
    _v("Marnes-la-Coquette", "Hauts-de-Seine", "92", "92430",
       "Grandes propriétés et villas en lisière du parc de Saint-Cloud : votre couvreur à Marnes-la-Coquette.",
       "Petite commune très résidentielle en lisière du domaine national de Saint-Cloud, Marnes-la-Coquette se compose de grandes propriétés et de villas entourées de verdure. Leurs toitures, souvent d'exception, demandent une exécution irréprochable.",
       "Ardoise, zinc, tuile plate, lucarnes et zinguerie décorative : nous réalisons des travaux soignés, avec un interlocuteur unique du diagnostic à la réception.",
       ["Vaucresson", "Garches", "Ville-d'Avray", "Saint-Cloud"]),
    _v("Vaucresson", "Hauts-de-Seine", "92", "92420",
       "Villas, maisons individuelles et propriétés arborées : votre couvreur à Vaucresson.",
       "Commune résidentielle et verdoyante de l'ouest parisien, Vaucresson est composée majoritairement de villas et de maisons individuelles entourées de jardins. Ces toitures, de la villa ancienne à la maison d'architecte, appellent des travaux de qualité.",
       "Rénovation, isolation par l'extérieur, couverture zinc pour extensions contemporaines, fenêtres de toit : nous prenons en charge l'ensemble de votre projet de toiture.",
       ["Garches", "Marnes-la-Coquette", "Rueil-Malmaison"]),
    _v("Garches", "Hauts-de-Seine", "92", "92380",
       "Villas, maisons bourgeoises et résidences : votre couvreur à Garches.",
       "Entre le domaine de Saint-Cloud et le golf de Saint-Cloud situé sur son territoire, Garches est une commune résidentielle où dominent villas, maisons bourgeoises et petites résidences. Les toitures y sont souvent en tuiles ou en ardoise, avec lucarnes et zinguerie.",
       "Nous intervenons pour les particuliers comme pour les copropriétés : réfection, isolation des combles, fenêtres de toit et entretien.",
       ["Vaucresson", "Saint-Cloud", "Rueil-Malmaison", "Marnes-la-Coquette", "Suresnes"]),
    _v("Rueil-Malmaison", "Hauts-de-Seine", "92", "92500",
       "Villas de Buzenval, maisons de caractère et résidences : votre couvreur à Rueil-Malmaison.",
       "Ville de l'impératrice Joséphine et de son château de Malmaison, Rueil-Malmaison mêle quartiers résidentiels recherchés comme Buzenval ou la Malmaison, villas des bords de Seine et nombreuses copropriétés. Une grande diversité de toitures, de la tuile à l'ardoise et au zinc.",
       "Nous accompagnons les propriétaires et les syndics de Rueil-Malmaison dans la rénovation, l'isolation et l'entretien de leurs toitures.",
       ["Nanterre", "Suresnes", "Garches"]),
    _v("Meudon", "Hauts-de-Seine", "92", "92190",
       "Villas de Bellevue, maisons en meulière et résidences : votre couvreur à Meudon.",
       "Entre la forêt de Meudon et les coteaux de Seine, Meudon offre des quartiers résidentiels prisés comme Bellevue ou Meudon-sur-Seine, avec leurs villas, leurs maisons en meulière et de nombreuses résidences. Les toitures anciennes y sont nombreuses.",
       "Rénovation de couverture, isolation des combles, lucarnes et fenêtres de toit : nous intervenons pour les particuliers et les copropriétés de Meudon.",
       ["Sèvres", "Issy-les-Moulineaux", "Clamart", "Chaville"]),
]

# Sections complémentaires des pages villes, d'après les recherches Search Console (décembre 2026)
VILLE_EXTRA = {
    "Évry-Courcouronnes": """
    <h2>Entretien, contrôle et inspection de toiture à Évry</h2>
    <p>Un contrôle régulier évite les mauvaises surprises : nous inspectons votre toiture (tuiles, ardoises, faîtage, rives, solins, gouttières), vous remettons un état des lieux clair et réalisons l'entretien nécessaire : remplacement des éléments abîmés, reprise des rives, <a href="/nettoyage-toiture/">nettoyage et démoussage</a>.</p>
    <h2>Toitures en tuiles, ardoise, zinc et bâtiments professionnels</h2>
    <p>À Évry-Courcouronnes, nous intervenons sur les <a href="/toiture-tuile/">toitures en tuiles</a> des pavillons, les couvertures en ardoise et en <a href="/couverture-zinc-bardage/">zinc</a>, les couvertines et entablements zinc des immeubles, ainsi que sur les toitures des copropriétés et des bâtiments professionnels.</p>
    <h2>Garantie et devis de toiture à Évry</h2>
    <p>Tous nos travaux sont couverts par la garantie décennale. Le devis est gratuit, détaillé poste par poste et établi après une visite sur place.</p>""",
    "Fontainebleau": """
    <h2>Couverture en ardoise, tuile, zinc, cuivre et plomb à Fontainebleau</h2>
    <ul class="checks">
      <li><strong>Ardoise</strong> : brisis et toitures des maisons de maître et des villas, posées au crochet ou au clou.</li>
      <li><strong>Tuile</strong> : tuile plate et tuile mécanique, en neuf ou en <a href="/renovation-toiture/">rénovation de toiture</a>.</li>
      <li><strong>Zinc et cuivre</strong> : <a href="/couverture-zinc-bardage/">couverture zinc</a> à joint debout, terrassons, habillages et ornements.</li>
      <li><strong>Plomb</strong> : raccords, solins et abergements sur les toitures anciennes.</li>
    </ul>
    <h2>Rénovation, entretien et charpente à Fontainebleau</h2>
    <p>Rénovation complète de couverture, couverture neuve, <a href="/charpente/">réalisation et rénovation de charpente bois</a>, entretien régulier et <a href="/isolation-toiture/">isolation de toiture</a> : nous intervenons sur toute la toiture, en respectant les exigences des secteurs protégés de Fontainebleau et de ses environs.</p>""",
    "Le Perreux-sur-Marne": """
    <h2>Rénovation, isolation et zinguerie au Perreux-sur-Marne</h2>
    <ul class="checks">
      <li><a href="/renovation-toiture/"><strong>Rénovation de toiture</strong></a> : réfection complète des couvertures en tuiles, ardoise ou zinc des maisons du Perreux.</li>
      <li><a href="/isolation-toiture/"><strong>Isolation de toiture</strong></a> : combles, rampants ou isolation par l'extérieur, par une entreprise RGE.</li>
      <li><a href="/zinguerie/"><strong>Installation de gouttières</strong></a> et zinguerie : gouttières zinc, descentes, chéneaux, habillages.</li>
    </ul>
    <p>Entreprise de couverture fondée en 1985, nous intervenons au Perreux-sur-Marne pour les particuliers comme pour les copropriétés.</p>""",
    "Eaubonne": """
    <h2>Rénovation de toiture, isolation et zinguerie à Eaubonne</h2>
    <ul class="checks">
      <li><a href="/renovation-toiture/"><strong>Rénovation de toiture</strong></a> : réfection des couvertures en tuiles et en ardoise des maisons en meulière et des pavillons d'Eaubonne.</li>
      <li><a href="/isolation-combles-perdus/"><strong>Isolation des combles</strong></a> et <a href="/isolation-toiture/">isolation de toiture par l'extérieur</a>, par une entreprise RGE.</li>
      <li><a href="/zinguerie/"><strong>Zinguerie et gouttières</strong></a> : pose et remplacement de gouttières, descentes et habillages en zinc.</li>
    </ul>""",
    "Boulogne-Billancourt": """
    <h2>Couverture de toiture et zinguerie à Boulogne-Billancourt</h2>
    <p>Toits d'immeubles et de maisons de ville, terrassons en zinc, brisis en ardoise, toitures-terrasses : nous réalisons la <a href="/couverture/">couverture de toiture</a> et l'<a href="/zinguerie/">installation de zinguerie</a> (gouttières, chéneaux, habillages) à Boulogne-Billancourt, pour les copropriétés comme pour les particuliers.</p>""",
}


def a_ville(n):
    """« à Chelles », « au Raincy », « aux Lilas »."""
    if n.startswith("Le "): return "au " + n[3:]
    if n.startswith("Les "): return "aux " + n[4:]
    return "à " + n


def de_ville(n):
    """« de Chelles », « d'Évry », « du Perreux », « des Lilas »."""
    if n.startswith("Le "): return "du " + n[3:]
    if n.startswith("Les "): return "des " + n[4:]
    if n[0] in "AEIOUYÉÈÊHaeiouyéh" and not n.startswith("Hauts"): return "d'" + n
    return "de " + n


def ville(v):
    url = f"/{v['slug']}/"
    name = v["name"]
    A, DE = a_ville(name), de_ville(name)
    dd = dept_of(v["num"])
    trail = [("/", "Accueil"), (f"/{dd['slug']}/", f"Couvreur {dd['name']} ({v['num']})"), (url, f"Couvreur {name}")]
    near = nearest_villes(v)
    near_html = "".join(f'<a href="/{o["slug"]}/">Couvreur {o["name"]} <small>({round(_dist(name, o["name"]))} km)</small></a>' for o in near)
    page_of = {o["name"]: o["slug"] for o in VILLES}
    vois = ", ".join(f'<a href="/{page_of[c]}/">{c}</a>' if c in page_of else c for c in v["voisines"])
    faq = [
        (f"Intervenez-vous {A} ?",
         f"Oui. Depuis notre siège de Courtry, nos équipes interviennent {A} ({v['num']}) et dans les communes voisines : {', '.join(v['voisines'][:4])}. Le déplacement et le devis sont gratuits."),
        (f"Faut-il une autorisation pour refaire sa toiture {A} ?",
         f"Si les travaux modifient l'aspect extérieur (matériau, couleur, fenêtres de toit), une déclaration préalable doit généralement être déposée en mairie {DE}. Dans un secteur protégé, l'avis de l'Architecte des Bâtiments de France peut être requis. Nous pouvons gérer ces démarches pour vous, du dossier au dépôt en mairie."),
        ("Quels travaux réalisez-vous ?",
         "Rénovation et remplacement de toiture, isolation des combles (entreprise RGE), fenêtres de toit VELUX et lucarnes, toiture de maison neuve, couverture zinc et bardage pour maisons d'architecte, travaux pour copropriétés et syndics, nettoyage, charpente et zinguerie."),
    ]
    svc = {"@context": "https://schema.org", "@type": "Service", "name": f"Couvreur {A}",
           "serviceType": "Couverture, charpente et zinguerie", "url": SITE + url,
           "provider": {"@id": SITE + "/#entreprise"},
           "areaServed": {"@type": "City", "name": name,
                          "containedInPlace": {"@type": "AdministrativeArea", "name": v["dept"]}}}
    lds = [org_ld(), crumbs_ld(trail), svc, faq_ld(faq)]
    title = f"Couvreur {name} ({v['num']}) : rénovation de toiture, isolation | JMC"
    if len(title) > 65:
        title = title.replace(", isolation", "")
    html = head(title,
                f"Couvreur zingueur {A} depuis 1985 : rénovation de toiture, isolation RGE, zinc, nettoyage. Devis gratuit ☎ {BIZ['phone']}.",
                url, lds)
    html += header(url)
    dk = round(_dist("Courtry", name))
    loin = f", à environ {dk} km de son siège" if dk < 9999 and name != "Courtry" else ""
    _PAGE["bref"] = (f"JMC Couverture, entreprise de couverture, charpente et zinguerie fondée en 1985 à Courtry (77), "
                     f"intervient {A} ({v['cp']}){loin}. Spécialités : couverture zinc et tuiles, rénovation et isolation "
                     f"de toiture (RGE), fenêtres de toit VELUX, maisons neuves et copropriétés. Devis gratuit au {BIZ['phone']}.")
    html += page_hero(trail, f"{v['dept']} ({v['num']}) · {v['cp']}", f"Couvreur {A}", v["lead"])
    paras = "".join(f"<p>{t}</p>" for t in v["texte"])
    quartiers = (f"<h3>Quartiers où nous intervenons</h3><p>{', '.join(v['quartiers'])}.</p>" if v["quartiers"] else "")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    <h2>Les toitures {DE}</h2>
    {paras}
    {VILLE_EXTRA.get(name, "")}
    {commune_block(name)}
    <h2>Nos services de couverture {A}</h2>
    <ul class="checks">
      <li><a href="/renovation-toiture/"><strong>Rénovation et remplacement de toiture</strong></a> : réfection complète en <a href="/toiture-tuile/">tuiles</a>, ardoise ou zinc, de la charpente aux gouttières.</li>
      <li><a href="/isolation-toiture/"><strong>Isolation de toiture</strong></a> par l'extérieur, <a href="/isolation-rampants/">sous rampants</a> ou <a href="/isolation-combles-perdus/">combles perdus</a>, par une entreprise RGE.</li>
      <li><a href="/couverture-zinc-bardage/"><strong>Couverture zinc et bardage</strong></a> pour maisons d'architecte, extensions et surélévations.</li>
      <li><a href="/toiture-maison-neuve/"><strong>Toiture de maison neuve</strong></a> : charpente, couverture et zinguerie de votre construction.</li>
      <li><a href="/fenetre-de-toit-velux-lucarnes/"><strong>Fenêtres de toit VELUX et lucarnes</strong></a> : remplacement, création et restauration.</li>
      <li><a href="/couvreur-copropriete-syndic/"><strong>Copropriétés et syndics</strong></a> : réfection, réparation, isolation des combles.</li>
      <li><a href="/nettoyage-toiture/"><strong>Nettoyage et démoussage</strong></a> avec traitement anti-mousse et hydrofuge.</li>
      <li><a href="/charpente/">Charpente</a> et <a href="/zinguerie/">zinguerie</a> : gouttières, chéneaux, lucarnes, habillages.</li>
    </ul>
    {photo("mansarde")}
    {cta_inline(f"Un projet de toiture {A} ?", "Visite sur place et devis gratuits, par une équipe basée à Courtry.")}
    {quartiers}
    <h3>Communes voisines</h3>
    <p>Nous intervenons aussi à {vois}, et dans tout le département : voir notre page <a href="/{dd['slug']}/">couvreur {dd['art']} {dd['name']}</a>.</p>
    <h2>Votre couvreur dans les villes proches {DE}</h2>
    <div class="city-links">{near_html}</div>
  </article>
  {aside(f"Votre couvreur {A}")}
</div></section>
"""
    html += faq_html(faq, f"Questions fréquentes – couvreur {A}")
    html += cta_band(f"Un projet de toiture {A} ?", "Visite sur place et devis détaillé gratuits, sans engagement.")
    html += footer()
    write(url, html)


VILLES += [
    _v("Chelles", "Seine-et-Marne", "77", "77500",
       "Pavillons, maisons en meulière et résidences : votre couvreur à Chelles, à deux pas de notre siège de Courtry.",
       "Voisine directe de Courtry, Chelles est l'une des plus grandes villes de Seine-et-Marne. Pavillons des années 1930 aux années 1980, maisons en meulière, maisons de ville et copropriétés : nous connaissons parfaitement ses toitures, pour y intervenir depuis 1985.",
       "Notre proximité est un atout : visites et devis rapides, suivi de chantier facilité et une équipe SAV toute proche. Rénovation, isolation, nettoyage, fenêtres de toit et zinguerie : nous prenons en charge tous vos travaux de toiture à Chelles.",
       ["Courtry", "Brou-sur-Chantereine", "Vaires-sur-Marne", "Montfermeil", "Gagny", "Le Pin"]),
    _v("Le Raincy", "Seine-Saint-Denis", "93", "93340",
       "Villas, maisons bourgeoises et demeures de caractère : votre couvreur au Raincy, à quelques minutes de Courtry.",
       "Commune résidentielle réputée pour ses villas et ses maisons bourgeoises entourées de jardins, Le Raincy abrite aussi l'église Notre-Dame construite par Auguste Perret. Ses toitures anciennes, en tuiles, en ardoise ou en zinc, demandent un savoir-faire traditionnel.",
       "Tout proches, nous intervenons au Raincy pour la rénovation complète de toitures, l'isolation, la restauration de lucarnes et de zinguerie, ainsi que pour les copropriétés de la commune.",
       ["Villemomble", "Gagny", "Montfermeil", "Clichy-sous-Bois", "Livry-Gargan"]),
]

DEPTS_PAGES = [
    {"num": "77", "name": "Seine-et-Marne", "slug": "couvreur-seine-et-marne-77", "art": "en",
     "lead": "Notre siège est à Courtry : la Seine-et-Marne est notre territoire depuis 1985. Couverture zinc et tuiles, rénovation, isolation et maisons neuves, de Meaux à Melun et de Chelles à Fontainebleau.",
     "texte": ["Plus grand département d'Île-de-France, la Seine-et-Marne réunit des réalités très différentes : pavillons et maisons en meulière de l'ouest du département, villes nouvelles de Marne-la-Vallée aux nombreuses maisons récentes, bourgs anciens et belles propriétés du sud autour de Fontainebleau et de Barbizon.",
               "Basés à Courtry, nous intervenons rapidement dans tout le département avec nos équipes et notre flotte de véhicules : rénovation et isolation de toitures anciennes, toitures de maisons neuves dans les nouveaux quartiers, nettoyage et démoussage des toitures des années 1990-2000, travaux pour les copropriétés."],
     "autres": ["Noisiel", "Roissy-en-Brie", "Lognes", "Serris", "Combs-la-Ville", "Savigny-le-Temple", "Le Mée-sur-Seine", "Gretz-Armainvilliers", "Lésigny", "Bois-le-Roi", "Avon"]},
    {"num": "94", "name": "Val-de-Marne", "slug": "couvreur-val-de-marne-94", "art": "dans le",
     "lead": "Maisons bourgeoises des bords de Marne, villas en meulière et copropriétés : votre couvreur dans le Val-de-Marne, de Saint-Maur-des-Fossés à Nogent-sur-Marne.",
     "texte": ["Le Val-de-Marne concentre certaines des plus belles communes résidentielles de l'est parisien : Saint-Maur-des-Fossés et La Varenne, Nogent-sur-Marne, Le Perreux-sur-Marne, Vincennes, Saint-Mandé, Bry-sur-Marne. Villas Belle Époque, maisons en meulière et immeubles de caractère y portent des toitures riches et complexes.",
               "Ardoise, tuile plate, brisis et lucarnes en zinc, chéneaux et ornements : nous rénovons ces toitures dans le respect de leur architecture, avec une isolation performante et une zinguerie neuve. Nous intervenons aussi pour les syndics des nombreuses copropriétés du département."],
     "autres": ["Vincennes", "Saint-Mandé", "Bry-sur-Marne", "Joinville-le-Pont", "Champigny-sur-Marne", "Le Plessis-Trévise", "Chennevières-sur-Marne", "Fontenay-sous-Bois", "Maisons-Alfort", "Créteil", "Charenton-le-Pont", "Villiers-sur-Marne"]},
    {"num": "92", "name": "Hauts-de-Seine", "slug": "couvreur-hauts-de-seine-92", "art": "dans les",
     "lead": "Hôtels particuliers de Neuilly, villas de Saint-Cloud et Ville-d'Avray, immeubles en zinc : votre couvreur-zingueur dans les Hauts-de-Seine.",
     "texte": ["Des immeubles haussmanniens de Neuilly-sur-Seine aux villas modernistes de Boulogne-Billancourt, des coteaux de Saint-Cloud aux propriétés de Marnes-la-Coquette, de Vaucresson ou de Ville-d'Avray, les Hauts-de-Seine offrent une grande variété de toitures, souvent en zinc et en ardoise.",
               "Nous y intervenons pour les particuliers comme pour les syndics de copropriété : réfection de couverture zinc et ardoise, isolation des combles, fenêtres de toit VELUX, restauration de lucarnes, bardage zinc pour les extensions et les maisons d'architecte."],
     "autres": ["Sèvres", "Chaville", "Bourg-la-Reine", "Levallois-Perret", "Issy-les-Moulineaux", "Antony", "Suresnes", "Puteaux", "Courbevoie", "Clamart", "Le Plessis-Robinson", "Châtenay-Malabry"]},
    {"num": "93", "name": "Seine-Saint-Denis", "slug": "couvreur-seine-saint-denis-93", "art": "en",
     "lead": "Villas du Raincy, pavillons de Villemomble et de Gagny, copropriétés et équipements publics : votre couvreur en Seine-Saint-Denis, à la porte de notre siège.",
     "texte": ["Courtry est à la frontière de la Seine-Saint-Denis : nous y intervenons depuis 1985, pour les particuliers, les copropriétés et les collectivités, comme les groupes scolaires de Montfermeil. Villas du Raincy, maisons bourgeoises de Villemomble, pavillons de Gagny ou de Livry-Gargan : nous connaissons chaque type de toiture du département.",
               "Notre proximité nous permet des visites rapides, un suivi de chantier attentif et un SAV réactif. Rénovation, isolation des combles, nettoyage, fenêtres de toit et zinguerie : tous vos travaux de toiture avec un seul interlocuteur."],
     "autres": ["Villemomble", "Gagny", "Vaujours", "Clichy-sous-Bois", "Neuilly-Plaisance", "Neuilly-sur-Marne", "Sevran", "Bondy", "Les Pavillons-sous-Bois", "Rosny-sous-Bois"]},
    {"num": "75", "name": "Paris", "slug": "couvreur-paris", "art": "à",
     "lead": "Toitures en zinc et en ardoise, combles mansardés, lucarnes et balcons : un couvreur-zingueur à Paris pour les copropriétés, les syndics et les propriétaires.",
     "texte": ["Les toits de Paris sont un patrimoine à part : couvertures en zinc, brisis d'ardoise, lucarnes, chiens-assis, terrassons et balcons en plomb. Le savoir-faire des couvreurs-zingueurs parisiens est d'ailleurs inscrit au patrimoine culturel immatériel de l'UNESCO depuis 2024.",
               "Nous intervenons à Paris depuis de nombreuses années, rue de la Croix-Nivert, rue Raffet pour Nexity ou boulevard de Sébastopol : réfection de couvertures zinc, charpente, isolation des combles, fenêtres de toit, restauration de lucarnes et de balcons, en lien avec les syndics et les architectes."],
     "autres": ["Paris 7e", "Paris 8e", "Paris 11e", "Paris 12e", "Paris 15e", "Paris 16e", "Paris 17e", "Paris 20e"]},
]


def dept_page(d):
    url = f"/{d['slug']}/"
    label = f"{d['name']} ({d['num']})" if d["num"] != "75" else "Paris"
    trail = [("/", "Accueil"), ("/zones-intervention/", "Zones d'intervention"), (url, f"Couvreur {label}")]
    villes_dept = sorted([v for v in VILLES if v["num"] == d["num"]], key=lambda v: -VOL.get(v["name"], 50))
    faq = [
        (f"Intervenez-vous partout {d['art']} {d['name']} ?",
         (f"Oui. Depuis notre siège de Courtry, nos équipes interviennent dans tous les arrondissements de Paris" if d["num"] == "75" else f"Oui. Depuis notre siège de Courtry, nos équipes interviennent dans tout le département ({label})") + ", pour les particuliers, les copropriétés et les professionnels. Le déplacement et le devis sont gratuits."),
        ("Quels travaux de toiture réalisez-vous ?",
         "Rénovation et remplacement de toiture, isolation des combles et de la toiture (entreprise RGE), toiture de maison neuve, couverture zinc et bardage, fenêtres de toit VELUX et lucarnes, nettoyage et démoussage, charpente et zinguerie, travaux pour copropriétés."),
        ("Quelles garanties proposez-vous ?",
         "Nos travaux sont couverts par la garantie décennale. Nous sommes certifiés QUALIBAT et RGE, et une équipe SAV et qualité interne assure le suivi après le chantier."),
    ]
    svc = {"@context": "https://schema.org", "@type": "Service", "name": f"Couvreur {label}",
           "serviceType": "Couverture, charpente et zinguerie", "url": SITE + url,
           "provider": {"@id": SITE + "/#entreprise"},
           "areaServed": {"@type": "AdministrativeArea", "name": d["name"]}}
    lds = [org_ld(), crumbs_ld(trail), svc, faq_ld(faq)]
    title = (f"Couvreur {d['num']} – {d['name']} : rénovation de toiture, isolation | JMC" if d["num"] != "75"
             else "Couvreur zingueur Paris : toiture zinc, ardoise, copropriété | JMC")
    if len(title) > 65:
        title = title.replace(", isolation", "")
    html = head(title,
                f"Couvreur {d['art']} {d['name']} depuis 1985 : rénovation, isolation RGE, zinc, VELUX, copropriétés. Noté 4,9/5 sur Google. Devis gratuit ☎ {BIZ['phone']}.",
                url, lds)
    html += header(url)
    _PAGE["bref"] = (f"JMC Couverture, couvreur-zingueur fondé en 1985 à Courtry (77), intervient {d['art']} {d['name']}"
                     + (f" ({d['num']})" if d['num'] != '75' else '') + f" pour les particuliers, les copropriétés et les professionnels : "
                     f"couverture zinc et tuiles, rénovation, isolation RGE, VELUX, étanchéité et entretien. "
                     + (f"{len(villes_dept)} villes du département ont une page dédiée. " if villes_dept else "") + f"Devis gratuit au {BIZ['phone']}.")
    html += page_hero(trail, f"{d['name']} · {d['num']}", f"Couvreur {d['art']} {d['name']}" + (f" ({d['num']})" if d["num"] != "75" else ""), d["lead"])
    links = "".join(f'<a href="/{v["slug"]}/">Couvreur {v["name"]}</a>' for v in villes_dept)
    paras = "".join(f"<p>{t}</p>" for t in d["texte"])
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    <h2>Vos toitures {d['art']} {d['name']}</h2>
    {paras}
    {('<h2>Nos pages par ville</h2><div class="city-links">' + links + '</div>') if links else ''}
    <h2>Nos services de couverture {d['art']} {d['name']}</h2>
    <ul class="checks">
      <li><a href="/renovation-toiture/"><strong>Rénovation et remplacement de toiture</strong></a>, <a href="/toiture-tuile/">toitures en tuiles</a></li>
      <li><a href="/isolation-toiture/"><strong>Isolation de toiture</strong></a>, <a href="/isolation-rampants/">des rampants</a> et <a href="/isolation-combles-perdus/">des combles perdus</a> (entreprise RGE)</li>
      <li><a href="/fenetre-de-toit-velux-lucarnes/"><strong>Pose et remplacement de VELUX</strong>, lucarnes</a></li>
      <li><a href="/couverture-zinc-bardage/"><strong>Couverture zinc et bardage</strong></a> pour maisons d'architecte</li>
      <li><a href="/couvreur-copropriete-syndic/"><strong>Travaux pour copropriétés et syndics</strong></a></li>
      <li><a href="/toiture-maison-neuve/"><strong>Toiture de maison neuve</strong></a></li>
      <li><a href="/nettoyage-toiture/"><strong>Nettoyage et démoussage</strong></a></li>
    </ul>
    {cta_inline(f"Un projet {d['art']} {d['name']} ?", "Visite sur place et devis détaillé gratuits, sans engagement.")}
    {photo("drone")}
    <h3>Autres communes où nous intervenons</h3>
    <p>{', '.join(d['autres'])}, et toutes les communes {('de Paris' if d['num'] == '75' else 'du département')}.</p>
  </article>
  {aside(f"Votre couvreur {d['art']} {d['name']}")}
</div></section>
"""
    html += faq_html(faq, f"Questions fréquentes – couvreur {d['art']} {d['name']}")
    html += cta_band(f"Un projet de toiture {d['art']} {d['name']} ?", "Visite sur place et devis détaillé gratuits, sans engagement.")
    html += footer()
    write(url, html)


def depts():
    for d in DEPTS_PAGES:
        dept_page(d)



VILLES += [
    # ---------- Seine-et-Marne (77) : axe Melun – Meaux ----------
    _v("Meaux", "Seine-et-Marne", "77", "77100",
       "Centre historique, maisons bourgeoises des bords de Marne et pavillons : votre couvreur à Meaux pour la couverture zinc et tuiles, la rénovation et l'isolation.",
       "Autour de sa cathédrale Saint-Étienne et de sa cité épiscopale, Meaux associe un centre ancien aux toitures en tuiles plates et en ardoise, des maisons bourgeoises des bords de Marne et de vastes quartiers pavillonnaires. Chaque époque a ses matériaux, et nos couvreurs les connaissent tous.",
       "Nous intervenons à Meaux pour les particuliers comme pour les copropriétés : réfection de toiture en tuiles, couverture zinc, isolation des combles, fenêtres de toit et zinguerie, avec un suivi de chantier rigoureux.",
       ["Trilport", "Nanteuil-lès-Meaux", "Crégy-lès-Meaux", "Villenoy", "Poincy", "Chauconin-Neufmontiers"]),
    _v("Melun", "Seine-et-Marne", "77", "77000",
       "Maisons de ville, demeures des bords de Seine et pavillons : votre couvreur à Melun, préfecture de Seine-et-Marne.",
       "Préfecture de Seine-et-Marne, Melun s'est développée autour de l'île Saint-Étienne et des bords de Seine. Son centre ancien, ses maisons bourgeoises et ses quartiers pavillonnaires présentent des toitures très variées : tuiles mécaniques et plates, ardoise, zinc.",
       "Rénovation complète, couverture zinc, isolation, nettoyage et entretien : nos équipes interviennent à Melun et dans toute son agglomération, avec les mêmes exigences de sécurité, de propreté et de suivi.",
       ["Dammarie-les-Lys", "Le Mée-sur-Seine", "Vaux-le-Pénil", "Rubelles", "La Rochette", "Boissise-le-Roi"]),
    _v("Pontault-Combault", "Seine-et-Marne", "77", "77340",
       "Pavillons, maisons individuelles et résidences : votre couvreur à Pontault-Combault pour la rénovation, les tuiles et l'isolation.",
       "Grande commune résidentielle née de la réunion des bourgs de Pontault et de Combault, Pontault-Combault est majoritairement composée de pavillons et de maisons individuelles, dont beaucoup de toitures en tuiles arrivent à l'âge de la rénovation.",
       "Nous intervenons à Pontault-Combault pour la réfection de toitures en tuiles, l'isolation des combles, le remplacement de VELUX, le nettoyage et l'entretien, ainsi que pour les copropriétés de la commune.",
       ["Roissy-en-Brie", "Émerainville", "Ozoir-la-Ferrière", "Lésigny", "Le Plessis-Trévise", "Chennevières-sur-Marne"]),
    _v("Brie-Comte-Robert", "Seine-et-Marne", "77", "77170",
       "Centre médiéval, maisons anciennes et pavillons : votre couvreur à Brie-Comte-Robert pour des toitures dans les règles de l'art.",
       "Ville historique de la Brie, Brie-Comte-Robert a conservé les vestiges de son château fort, son église Saint-Étienne et un centre ancien aux toitures de tuiles plates. Autour, les quartiers pavillonnaires et les maisons plus récentes complètent un patrimoine varié.",
       ABF, ["Servon", "Grisy-Suisnes", "Chevry-Cossigny", "Combs-la-Ville", "Coubert"]),
    _v("Montévrain", "Seine-et-Marne", "77", "77144",
       "Quartiers neufs, maisons individuelles et constructions récentes : votre couvreur à Montévrain, au cœur de Marne-la-Vallée.",
       "Commune en plein essor du secteur de Marne-la-Vallée, Montévrain a vu naître de nombreux quartiers neufs à côté de son centre ancien. Maisons individuelles récentes, programmes neufs et extensions y composent l'essentiel du bâti.",
       "Notre expérience de la promotion immobilière est un atout à Montévrain : toiture de maison neuve, extensions, couverture zinc, isolation, fenêtres de toit et entretien des toitures plus anciennes.",
       ["Lagny-sur-Marne", "Chessy", "Chanteloup-en-Brie", "Serris", "Jossigny"]),
    _v("Claye-Souilly", "Seine-et-Marne", "77", "77410",
       "Pavillons, maisons de bourg et résidences : votre couvreur à Claye-Souilly, à quelques minutes de notre siège de Courtry.",
       "Traversée par le canal de l'Ourcq et la Beuvronne, Claye-Souilly associe un bourg ancien, des quartiers pavillonnaires et des lotissements plus récents. Toitures en tuiles mécaniques ou plates, zinguerie et fenêtres de toit y sont nos interventions les plus fréquentes.",
       "Toute proche de Courtry, la commune bénéficie de notre réactivité : visites et devis rapides, suivi de chantier attentif et SAV à proximité.",
       ["Annet-sur-Marne", "Le Pin", "Mitry-Mory", "Villevaudé", "Fresnes-sur-Marne", "Gressy"]),
    _v("Dammarie-les-Lys", "Seine-et-Marne", "77", "77190",
       "Pavillons, maisons des bords de Seine et résidences : votre couvreur à Dammarie-les-Lys, aux portes de Melun.",
       "Voisine de Melun, Dammarie-les-Lys s'étend entre les bords de Seine et la forêt, autour des vestiges de l'abbaye du Lys. On y trouve des maisons anciennes, de nombreux pavillons et des résidences en copropriété.",
       "Nous y réalisons la rénovation et l'isolation des toitures, le remplacement des tuiles, la zinguerie et l'entretien, pour les particuliers comme pour les syndics.",
       ["Melun", "Le Mée-sur-Seine", "Boissise-le-Roi", "Saint-Fargeau-Ponthierry", "Chartrettes", "Villiers-en-Bière"]),
    _v("Coulommiers", "Seine-et-Marne", "77", "77120",
       "Maisons briardes, centre ancien et pavillons : votre couvreur à Coulommiers, au cœur de la Brie.",
       "Capitale de la Brie laitière, Coulommiers a conservé sa commanderie des Templiers et un centre ancien au bord du Grand Morin. Maisons briardes en tuiles plates, maisons de bourg et pavillons composent un patrimoine aux toitures variées.",
       "Tuiles plates traditionnelles, tuiles mécaniques, zinguerie : nous rénovons ces toitures dans le respect du caractère des maisons de la Brie, avec une isolation adaptée.",
       ["Mouroux", "Boissy-le-Châtel", "Saint-Augustin", "Aulnoy", "Chailly-en-Brie", "Pommeuse"]),
    _v("Champs-sur-Marne", "Seine-et-Marne", "77", "77420",
       "Maisons de bourg, pavillons et résidences : votre couvreur à Champs-sur-Marne, en bord de Marne.",
       "Connue pour son château et ses jardins, ainsi que pour la cité Descartes, Champs-sur-Marne mêle un bourg ancien, des quartiers pavillonnaires et des résidences récentes de Marne-la-Vallée.",
       "Nous intervenons à Champs-sur-Marne pour la rénovation des toitures en tuiles, la couverture zinc des extensions, l'isolation des combles et l'entretien, ainsi que pour les copropriétés.",
       ["Noisiel", "Torcy", "Noisy-le-Grand", "Émerainville", "Croissy-Beaubourg"]),
    _v("Villeparisis", "Seine-et-Marne", "77", "77270",
       "Pavillons et maisons individuelles : votre couvreur à Villeparisis, à deux pas de notre siège de Courtry.",
       "Commune résidentielle traversée par le canal de l'Ourcq, Villeparisis est composée en grande partie de pavillons, des maisons anciennes en meulière aux constructions plus récentes. Beaucoup de leurs toitures en tuiles demandent aujourd'hui rénovation ou isolation.",
       "Voisins de Villeparisis, nous y intervenons très régulièrement : réfection de toiture, isolation, remplacement de VELUX, nettoyage et entretien, avec un SAV tout proche.",
       ["Courtry", "Mitry-Mory", "Vaujours", "Le Pin", "Claye-Souilly", "Tremblay-en-France"]),
    _v("Esbly", "Seine-et-Marne", "77", "77450",
       "Maisons de bourg, pavillons et maisons de caractère : votre couvreur à Esbly, entre Marne et Grand Morin.",
       "Située près de la confluence du Grand Morin et de la Marne, Esbly est une commune résidentielle appréciée pour son cadre et sa gare. Ses maisons de bourg et ses pavillons sont couverts en majorité de tuiles plates ou mécaniques.",
       "Nous y réalisons la rénovation complète des toitures, le remplacement des tuiles, l'isolation, la zinguerie et l'entretien, avec un interlocuteur unique.",
       ["Coupvray", "Montry", "Condé-Sainte-Libiaire", "Couilly-Pont-aux-Dames", "Isles-lès-Villenoy", "Saint-Germain-sur-Morin"]),
    _v("Mitry-Mory", "Seine-et-Marne", "77", "77290",
       "Pavillons, maisons anciennes et résidences : votre couvreur à Mitry-Mory, tout près de Courtry.",
       "Formée des bourgs de Mitry et de Mory, la commune associe maisons anciennes, quartiers pavillonnaires et résidences. Les toitures en tuiles y dominent, souvent accompagnées de fenêtres de toit et de lucarnes.",
       "À quelques minutes de notre siège, nous y assurons rénovation, isolation des combles, remplacement de VELUX, zinguerie et entretien régulier.",
       ["Villeparisis", "Claye-Souilly", "Compans", "Tremblay-en-France", "Gressy"]),
    # ---------- Val-d'Oise (95) ----------
    _v("Argenteuil", "Val-d'Oise", "95", "95100",
       "Pavillons, maisons en meulière et copropriétés : votre couvreur à Argenteuil, première ville du Val-d'Oise.",
       "Ville des bords de Seine chère à Claude Monet, Argenteuil est la commune la plus peuplée du Val-d'Oise. Des coteaux d'Orgemont aux quartiers pavillonnaires, on y trouve des maisons en meulière, des pavillons en tuiles et de nombreuses copropriétés.",
       "Nous intervenons à Argenteuil pour la rénovation et l'isolation des toitures, la couverture zinc, les fenêtres de toit et la zinguerie, pour les particuliers comme pour les syndics de copropriété.",
       ["Sannois", "Bezons", "Cormeilles-en-Parisis", "Épinay-sur-Seine", "Colombes", "Gennevilliers"]),
    _v("Pontoise", "Val-d'Oise", "95", "95000",
       "Centre historique, maisons de caractère et pavillons : votre couvreur à Pontoise, ville d'art et d'histoire.",
       "Ville d'art et d'histoire chère à Camille Pissarro, Pontoise a gardé autour de sa cathédrale Saint-Maclou un centre ancien aux toitures de tuiles plates et d'ardoise, entouré de maisons de caractère et de quartiers pavillonnaires.",
       ABF, ["Cergy", "Osny", "Saint-Ouen-l'Aumône", "Ennery", "Éragny", "Auvers-sur-Oise"]),
    _v("Ermont", "Val-d'Oise", "95", "95120",
       "Pavillons et maisons de la vallée de Montmorency : votre couvreur à Ermont.",
       "Au cœur de la vallée de Montmorency, Ermont est une commune résidentielle où dominent les pavillons et les maisons individuelles, des maisons en meulière du début du XXe siècle aux constructions plus récentes.",
       "Rénovation de toiture en tuiles, isolation des combles, remplacement de VELUX, nettoyage et entretien : nous intervenons à Ermont et dans toute la vallée de Montmorency.",
       ["Eaubonne", "Franconville", "Sannois", "Saint-Gratien", "Le Plessis-Bouchard"]),
    _v("Eaubonne", "Val-d'Oise", "95", "95600",
       "Maisons bourgeoises, villas et pavillons : votre couvreur à Eaubonne, dans la vallée de Montmorency.",
       "Commune verdoyante de la vallée de Montmorency, Eaubonne compte de belles maisons bourgeoises, des villas entourées de jardins et des quartiers pavillonnaires. L'environnement arboré favorise mousses et encrassement des gouttières.",
       "Nous assurons la rénovation des toitures, l'isolation, la zinguerie, mais aussi le nettoyage, le démoussage et l'entretien régulier des couvertures.",
       ["Ermont", "Montmorency", "Soisy-sous-Montmorency", "Margency", "Saint-Prix", "Andilly"]),
    _v("Herblay-sur-Seine", "Val-d'Oise", "95", "95220",
       "Maisons des bords de Seine, pavillons et maisons récentes : votre couvreur à Herblay-sur-Seine.",
       "Entre Seine et plateau, Herblay-sur-Seine est une commune résidentielle appréciée pour ses bords de Seine et son cadre préservé. Maisons anciennes, pavillons et constructions récentes y présentent des toitures en tuiles, en ardoise ou en zinc.",
       "Nous intervenons à Herblay-sur-Seine pour la rénovation, l'isolation, la couverture zinc des extensions, les fenêtres de toit et l'entretien.",
       ["Montigny-lès-Cormeilles", "Pierrelaye", "Beauchamp", "Cormeilles-en-Parisis", "La Frette-sur-Seine"]),
    _v("Cergy", "Val-d'Oise", "95", "95000",
       "Maisons individuelles, quartiers récents et copropriétés : votre couvreur à Cergy, préfecture du Val-d'Oise.",
       "Préfecture du Val-d'Oise et cœur de la ville nouvelle de Cergy-Pontoise, Cergy s'est développée dans la boucle de l'Oise avec de nombreux quartiers de maisons individuelles et de copropriétés construits depuis les années 1970.",
       "Ces toitures arrivent à l'âge du premier gros entretien ou de la rénovation : réfection, isolation des combles, remplacement de VELUX, nettoyage et travaux pour les copropriétés.",
       ["Pontoise", "Osny", "Éragny", "Vauréal", "Jouy-le-Moutier", "Saint-Ouen-l'Aumône"]),
    _v("Montmorency", "Val-d'Oise", "95", "95160",
       "Maisons anciennes du centre, villas et propriétés de coteau : votre couvreur à Montmorency.",
       "Perchée sur son coteau au pied de la forêt, Montmorency a conservé sa collégiale Saint-Martin, la maison de Jean-Jacques Rousseau et un centre ancien aux toitures de tuiles plates, entouré de villas et de belles propriétés.",
       ABF, ["Enghien-les-Bains", "Soisy-sous-Montmorency", "Deuil-la-Barre", "Groslay", "Andilly", "Eaubonne"]),
    _v("Franconville", "Val-d'Oise", "95", "95130",
       "Pavillons et maisons individuelles : votre couvreur à Franconville, dans la vallée de Montmorency.",
       "Commune résidentielle de la vallée de Montmorency, Franconville est composée en grande partie de pavillons et de maisons individuelles, dont de nombreuses toitures en tuiles mécaniques à rénover ou à isoler.",
       "Réfection de toiture, isolation des combles et des rampants, VELUX, zinguerie et entretien : nous intervenons à Franconville avec un suivi de chantier complet.",
       ["Ermont", "Sannois", "Cormeilles-en-Parisis", "Montigny-lès-Cormeilles", "Le Plessis-Bouchard"]),
    _v("L'Isle-Adam", "Val-d'Oise", "95", "95290",
       "Villas des bords de l'Oise et maisons de caractère : votre couvreur à L'Isle-Adam.",
       "Réputée pour sa plage fluviale, ses bords de l'Oise et sa forêt, L'Isle-Adam est une commune résidentielle prisée, riche en villas, maisons bourgeoises et propriétés aux toitures d'ardoise, de tuiles plates et de zinc.",
       ABF, ["Parmain", "Mériel", "Villiers-Adam", "Presles", "Champagne-sur-Oise"]),
    _v("Osny", "Val-d'Oise", "95", "95520",
       "Maisons individuelles et quartiers résidentiels : votre couvreur à Osny, aux portes de Pontoise.",
       "Commune résidentielle de l'agglomération de Cergy-Pontoise, Osny associe un bourg ancien et des quartiers de maisons individuelles plus récents, entourés de verdure.",
       "Rénovation et isolation des toitures, remplacement de tuiles et de VELUX, nettoyage et entretien : nous intervenons à Osny pour tous vos travaux de couverture.",
       ["Pontoise", "Cergy", "Boissy-l'Aillerie", "Puiseux-Pontoise", "Ennery"]),
    _v("Taverny", "Val-d'Oise", "95", "95150",
       "Pavillons et maisons au pied de la forêt : votre couvreur à Taverny.",
       "Au pied de la forêt de Montmorency, Taverny est une commune résidentielle composée de pavillons et de maisons individuelles, autour de son église Notre-Dame. L'environnement boisé rend l'entretien des toitures et des gouttières particulièrement important.",
       "Nous y réalisons la rénovation des toitures en tuiles, l'isolation, la zinguerie, le nettoyage et l'entretien régulier.",
       ["Saint-Leu-la-Forêt", "Bessancourt", "Beauchamp", "Frépillon", "Le Plessis-Bouchard"]),
    _v("Sannois", "Val-d'Oise", "95", "95110",
       "Pavillons et maisons de la butte : votre couvreur à Sannois.",
       "Dominée par sa butte et son célèbre moulin, Sannois est une commune résidentielle où les pavillons et les maisons individuelles côtoient des résidences en copropriété.",
       "Rénovation de toiture, isolation, fenêtres de toit, zinguerie et entretien : nous intervenons à Sannois pour les particuliers comme pour les syndics.",
       ["Argenteuil", "Ermont", "Franconville", "Saint-Gratien", "Cormeilles-en-Parisis"]),
    _v("Deuil-la-Barre", "Val-d'Oise", "95", "95170",
       "Maisons de coteau, villas et pavillons : votre couvreur à Deuil-la-Barre.",
       "Sur les coteaux de la vallée de Montmorency, Deuil-la-Barre associe maisons anciennes, villas et quartiers pavillonnaires. Toitures en tuiles plates et mécaniques, lucarnes et zinguerie y sont fréquentes.",
       "Nous y intervenons pour la rénovation et l'isolation des toitures, la restauration de lucarnes, le remplacement de VELUX et l'entretien.",
       ["Montmorency", "Enghien-les-Bains", "Montmagny", "Groslay", "Épinay-sur-Seine"]),
    _v("Cormeilles-en-Parisis", "Val-d'Oise", "95", "95240",
       "Pavillons, maisons de la butte et constructions récentes : votre couvreur à Cormeilles-en-Parisis.",
       "Ville natale de Louis Daguerre, Cormeilles-en-Parisis s'étend au pied de sa butte, avec un centre ancien, des quartiers pavillonnaires et de nombreux programmes de logements récents.",
       "Notre expérience de la promotion immobilière nous rend aussi à l'aise sur les maisons neuves que sur la rénovation : réfection, isolation, couverture zinc, fenêtres de toit et entretien.",
       ["Argenteuil", "Montigny-lès-Cormeilles", "La Frette-sur-Seine", "Sannois", "Franconville", "Herblay-sur-Seine"]),
]

VOL = {"Argenteuil": 720, "Saint-Maur-des-Fossés": 590, "Fontainebleau": 590, "Meaux": 480, "Melun": 480,
       "Chelles": 390, "Le Perreux-sur-Marne": 320, "Pontault-Combault": 260, "Brie-Comte-Robert": 210,
       "Pontoise": 210, "Ermont": 210, "Nogent-sur-Marne": 170, "Neuilly-sur-Seine": 170, "Montévrain": 170,
       "Eaubonne": 170, "Herblay-sur-Seine": 170, "Lagny-sur-Marne": 140, "Claye-Souilly": 140,
       "Dammarie-les-Lys": 140, "Coulommiers": 140, "Cergy": 140, "Montmorency": 140, "Champs-sur-Marne": 110,
       "Franconville": 110, "L'Isle-Adam": 110, "Osny": 110, "Villeparisis": 90, "Esbly": 90, "Taverny": 90,
       "Sannois": 90, "Deuil-la-Barre": 90, "Cormeilles-en-Parisis": 90, "Mitry-Mory": 70,
       "Montfermeil": 390, "Livry-Gargan": 210, "Noisy-le-Grand": 210, "Torcy": 70, "Coubron": 50, "Vaires-sur-Marne": 40}


DEPTS_PAGES.append(
    {"num": "95", "name": "Val-d'Oise", "slug": "couvreur-val-d-oise-95", "art": "dans le",
     "lead": "Pavillons de la vallée de Montmorency, maisons en meulière d'Argenteuil, centre historique de Pontoise : votre couvreur dans le Val-d'Oise.",
     "texte": ["Le Val-d'Oise offre une grande diversité de toitures : maisons en meulière et pavillons d'Argenteuil et de la vallée de Montmorency (Ermont, Eaubonne, Franconville, Sannois), centres anciens de Pontoise et de Montmorency, villas des bords de l'Oise à L'Isle-Adam, quartiers plus récents de Cergy et d'Osny.",
               "Nos équipes y interviennent pour les particuliers, les copropriétés et les professionnels : couverture zinc et tuiles, rénovation et isolation, fenêtres de toit VELUX, zinguerie, nettoyage et entretien, avec suivi d'exécution et SAV dédié."],
     "autres": ["Sarcelles", "Gonesse", "Goussainville", "Garges-lès-Gonesse", "Saint-Gratien", "Enghien-les-Bains", "Soisy-sous-Montmorency", "Saint-Leu-la-Forêt", "Domont", "Saint-Ouen-l'Aumône", "Beaumont-sur-Oise", "Luzarches"]})

# ---------- Essonne (91) : Val d'Yerres, forêt de Sénart et bords de Seine ----------
VILLES += [
    _v("Yerres", "Essonne", "91", "91330",
       "Maisons bourgeoises, villas en meulière et pavillons des bords de l'Yerres : votre couvreur à Yerres.",
       "Connue pour la propriété Caillebotte et ses berges, Yerres est une commune résidentielle où se côtoient maisons bourgeoises du XIXe siècle, villas en meulière et quartiers pavillonnaires. Tuiles plates, tuiles mécaniques, ardoise et zinc : les toitures y sont variées et souvent anciennes.",
       "Nous y réalisons la rénovation complète de toitures, l'isolation des combles et des rampants, la restauration de lucarnes et de zinguerie, ainsi que le nettoyage et l'entretien. Visite et devis gratuits.",
       ["Brunoy", "Montgeron", "Crosne", "Villeneuve-Saint-Georges", "Épinay-sous-Sénart", "Boussy-Saint-Antoine"]),
    _v("Brunoy", "Essonne", "91", "91800",
       "Maisons de maître, villas et pavillons en lisière de la forêt de Sénart : votre couvreur à Brunoy.",
       "Entre la vallée de l'Yerres et la forêt de Sénart, Brunoy a conservé un patrimoine résidentiel remarquable : maisons de maître, villas de villégiature du XIXe siècle et pavillons des années 1930. Leurs toitures en tuiles plates, en ardoise ou en zinc demandent un savoir-faire traditionnel.",
       "Rénovation et remplacement de toiture, isolation RGE, fenêtres de toit VELUX, lucarnes, zinguerie et nettoyage : nos équipes interviennent à Brunoy avec un suivi d'exécution et un SAV dédié.",
       ["Yerres", "Épinay-sous-Sénart", "Boussy-Saint-Antoine", "Mandres-les-Roses", "Montgeron", "Quincy-sous-Sénart"]),
    _v("Montgeron", "Essonne", "91", "91230",
       "Pavillons en meulière, maisons bourgeoises et copropriétés : votre couvreur à Montgeron.",
       "Ancienne étape de la route de Paris à Lyon, célèbre pour sa pelouse et pour le départ du premier Tour de France en 1903, Montgeron mêle maisons bourgeoises, pavillons en meulière et résidences en copropriété. La diversité des toitures y est grande.",
       "Nous intervenons à Montgeron pour la rénovation et l'isolation des toitures, la couverture zinc et tuiles, la pose de fenêtres de toit et les travaux de copropriété présentés en assemblée générale.",
       ["Yerres", "Crosne", "Vigneux-sur-Seine", "Draveil", "Brunoy", "Villeneuve-Saint-Georges"]),
    _v("Draveil", "Essonne", "91", "91210",
       "Pavillons, maisons des bords de Seine et propriétés de Champrosay : votre couvreur à Draveil.",
       "Entre la Seine et la forêt de Sénart, Draveil réunit des quartiers pavillonnaires, des maisons des bords de Seine et les belles propriétés du hameau de Champrosay. Tuiles mécaniques, tuiles plates et zinc composent l'essentiel de ses toitures.",
       "Rénovation de toiture, isolation des combles perdus et des rampants, zinguerie, nettoyage et démoussage : nous accompagnons les propriétaires de Draveil de la visite gratuite jusqu'au PV de réception.",
       ["Vigneux-sur-Seine", "Montgeron", "Soisy-sur-Seine", "Juvisy-sur-Orge", "Ris-Orangis", "Athis-Mons"]),
    _v("Soisy-sur-Seine", "Essonne", "91", "91450",
       "Belles propriétés et maisons de caractère en lisière de la forêt de Sénart : votre couvreur à Soisy-sur-Seine.",
       "Commune résidentielle et boisée, Soisy-sur-Seine est réputée pour ses grandes propriétés, ses maisons de caractère et son cadre préservé entre Seine et forêt. Les toitures y sont souvent complexes : grandes surfaces de tuiles plates, ardoise, lucarnes et zinguerie travaillée.",
       "Nous y réalisons des réfections complètes de couverture, l'isolation de toiture, la restauration de lucarnes et de chiens-assis ainsi que l'entretien régulier des toitures.",
       ["Étiolles", "Draveil", "Évry-Courcouronnes", "Tigery", "Saint-Germain-lès-Corbeil", "Ris-Orangis"]),
    _v("Étiolles", "Essonne", "91", "91450",
       "Propriétés de caractère, maisons d'architecte et village ancien : votre couvreur à Étiolles.",
       "Village résidentiel en bord de forêt de Sénart, Étiolles est lié au souvenir de Madame de Pompadour, qui en porta le nom. Propriétés anciennes, maisons d'architecte et constructions récentes y portent des toitures en tuiles, en ardoise et en zinc.",
       "Couverture zinc et bardage pour les maisons contemporaines, rénovation de toitures anciennes, isolation RGE et zinguerie : nous intervenons à Étiolles avec le soin qu'exigent ces maisons.",
       ["Soisy-sur-Seine", "Saint-Germain-lès-Corbeil", "Tigery", "Évry-Courcouronnes", "Corbeil-Essonnes", "Draveil"]),
    _v("Évry-Courcouronnes", "Essonne", "91", "91000",
       "Maisons individuelles, quartiers pavillonnaires et copropriétés : votre couvreur à Évry-Courcouronnes.",
       "Préfecture de l'Essonne, Évry-Courcouronnes s'est développée autour de la ville nouvelle et de la cathédrale de la Résurrection. Elle compte de nombreux quartiers de maisons individuelles et de copropriétés construits depuis les années 1970.",
       "Ces toitures arrivent à l'âge de la rénovation : remplacement de couverture, isolation, fenêtres de toit et nettoyage. Nous intervenons aussi pour les syndics de copropriété de la ville.",
       ["Corbeil-Essonnes", "Ris-Orangis", "Lisses", "Bondoufle", "Soisy-sur-Seine", "Villabé"]),
    _v("Corbeil-Essonnes", "Essonne", "91", "91100",
       "Centre ancien, maisons de ville et pavillons au confluent de la Seine et de l'Essonne : votre couvreur à Corbeil-Essonnes.",
       "Au confluent de la Seine et de l'Essonne, Corbeil-Essonnes associe un centre historique aux toitures anciennes, des maisons de ville, des pavillons et des copropriétés. Une partie du centre est soumise à l'avis de l'Architecte des Bâtiments de France.",
       "Nous gérons les démarches en mairie et réalisons la rénovation de couverture, l'isolation, la zinguerie et les travaux de copropriété à Corbeil-Essonnes.",
       ["Évry-Courcouronnes", "Saint-Germain-lès-Corbeil", "Étiolles", "Villabé", "Saint-Pierre-du-Perray", "Le Coudray-Montceaux"]),
    _v("Savigny-sur-Orge", "Essonne", "91", "91600",
       "Pavillons, maisons en meulière et résidences : votre couvreur à Savigny-sur-Orge.",
       "Grande ville pavillonnaire de la vallée de l'Orge, Savigny-sur-Orge compte de très nombreuses maisons individuelles, des pavillons en meulière de l'entre-deux-guerres et des résidences en copropriété.",
       "Rénovation et remplacement de toiture, isolation des combles, fenêtres de toit VELUX, nettoyage et démoussage : nous intervenons à Savigny-sur-Orge avec des équipes formées à la sécurité et à la propreté du chantier.",
       ["Juvisy-sur-Orge", "Viry-Châtillon", "Morangis", "Épinay-sur-Orge", "Athis-Mons", "Grigny"]),
]

DEPTS_PAGES.append(
    {"num": "91", "name": "Essonne", "slug": "couvreur-essonne-91", "art": "en",
     "lead": "Maisons bourgeoises du Val d'Yerres, propriétés en lisière de la forêt de Sénart, pavillons des bords de Seine : votre couvreur en Essonne.",
     "texte": ["Le nord-est de l'Essonne, voisin de la Seine-et-Marne et du Val-de-Marne, concentre de belles communes résidentielles : Yerres et Brunoy dans la vallée de l'Yerres, Montgeron, Draveil, Soisy-sur-Seine et Étiolles autour de la forêt de Sénart, Évry-Courcouronnes et Corbeil-Essonnes en bord de Seine.",
               "Nos équipes y interviennent pour les particuliers, les copropriétés et les professionnels : couverture zinc et tuiles, rénovation et isolation, fenêtres de toit VELUX, zinguerie, nettoyage et entretien, avec suivi d'exécution, PV de réception et SAV dédié."],
     "autres": ["Crosne", "Vigneux-sur-Seine", "Épinay-sous-Sénart", "Boussy-Saint-Antoine", "Quincy-sous-Sénart", "Tigery", "Saint-Germain-lès-Corbeil", "Ris-Orangis", "Juvisy-sur-Orge", "Viry-Châtillon", "Lisses", "Saint-Pierre-du-Perray"]})

# ---------------------------------------------------------------- maillage interne
import math
GEO = json.loads((ROOT / "_build" / "geo.json").read_text(encoding="utf-8")) if (ROOT / "_build" / "geo.json").exists() else {}
_CURRENT = [""]


def _dist(a, b):
    ga, gb = GEO.get(a), GEO.get(b)
    if not ga or not gb:
        return 9999
    la1, lo1, la2, lo2 = map(math.radians, (ga["lat"], ga["lon"], gb["lat"], gb["lon"]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def nearest_villes(v, k=5):
    others = [o for o in VILLES if o["slug"] != v["slug"] and _dist(v["name"], o["name"]) < 9999]
    return sorted(others, key=lambda o: _dist(v["name"], o["name"]))[:k]


def dept_of(num):
    return next((d for d in DEPTS_PAGES if d["num"] == num), None)


def top_villes(num=None, n=8):
    vs = [v for v in VILLES if num is None or v["num"] == num]
    return sorted(vs, key=lambda v: -VOL.get(v["name"], 50))[:n]


def spotlight():
    """Sur les pages services : 6 villes à fort potentiel, différentes selon la page (répartit les liens)."""
    cur = _CURRENT[0]
    if not cur or cur.startswith("/couvreur-") and any(cur == f"/{v['slug']}/" for v in VILLES):
        return ""
    pool = top_villes(n=24)
    start = int(hashlib.md5(cur.encode()).hexdigest(), 16) % len(pool)
    pick = (pool[start:] + pool[:start])[:6]
    links = "".join(f'<li><a href="/{v["slug"]}/">Couvreur {v["name"]}</a></li>' for v in pick)
    return f'<div class="spot"><p class="spot-title">Nous intervenons notamment à</p><ul>{links}</ul><p><a href="/zones-intervention/">Toutes nos zones →</a></p></div>'


def city_groups(full=False):
    order = [("77", "Seine-et-Marne"), ("95", "Val-d'Oise"), ("94", "Val-de-Marne"), ("91", "Essonne"), ("93", "Seine-Saint-Denis"), ("92", "Hauts-de-Seine")]
    out = ""
    for num, dept in order:
        vs = sorted([v for v in VILLES if v["num"] == num], key=lambda v: -VOL.get(v["name"], 50))
        shown = vs if full else vs[:8]
        dslug = dept_of(num)["slug"]
        links = "".join(f'<a href="/{v["slug"]}/">Couvreur {v["name"]}</a>' for v in shown)
        more = f'<a class="more-link" href="/{dslug}/">Toutes les villes ({len(vs)}) →</a>' if len(vs) > len(shown) else ""
        if links:
            out += (f'<h3 class="city-dept"><a href="/{dslug}/">Couvreur {dept} ({num})</a></h3>'
                    f'<div class="city-links">{links}{more}</div>')
    out += ('<h3 class="city-dept"><a href="/couvreur-paris/">Couvreur zingueur à Paris (75)</a></h3>'
            '<div class="city-links"><a href="/couvreur-paris/">Toitures zinc et ardoise à Paris</a></div>')
    return out


# ---------- Courtry (77181) : page du siège, plus complète que les pages de villes ----------
VILLES += [
    _v("Courtry", "Seine-et-Marne", "77", "77181",
       "Notre siège, notre atelier et nos équipes sont à Courtry depuis 1985 : votre entreprise de couverture, charpente et zinguerie au cœur de la commune.",
       "", "",
       ["Le Pin", "Villeparisis", "Chelles", "Coubron", "Vaujours", "Claye-Souilly"]),
]

# ---------- Communes voisines de Courtry (audit mots-clés, octobre 2026) ----------
VILLES += [
    _v("Montfermeil", "Seine-Saint-Denis", "93", "93370",
       "Pavillons, maisons de ville et bâtiments publics : votre couvreur à Montfermeil, à quelques minutes de notre siège de Courtry.",
       "Perchée sur son plateau en lisière des bois, Montfermeil est voisine directe de Courtry. Ses quartiers pavillonnaires, ses maisons anciennes du centre et ses copropriétés offrent des toitures très variées : tuiles mécaniques, tuiles plates, ardoise et zinc.",
       "La ville de Montfermeil nous confie elle-même des travaux de couverture, notamment sur ses groupes scolaires. Particuliers et copropriétés y bénéficient de la même exigence : rénovation complète, isolation RGE, fenêtres de toit, zinguerie et entretien, avec visite et devis gratuits.",
       ["Courtry", "Coubron", "Clichy-sous-Bois", "Chelles", "Gagny", "Le Raincy"]),
    _v("Coubron", "Seine-Saint-Denis", "93", "93470",
       "Maisons individuelles et pavillons en lisière de la forêt de Bondy : votre couvreur à Coubron, juste à côté de Courtry.",
       "Petite commune résidentielle entre la forêt régionale de Bondy et les coteaux de l'Aulnoye, Coubron touche Courtry. Ses rues sont surtout bordées de maisons individuelles et de pavillons, dont les toitures en tuiles ont souvent plusieurs décennies.",
       "Nos équipes partent chaque jour de Courtry : à Coubron, la visite de diagnostic s'organise très vite et notre SAV reste tout proche après les travaux. Rénovation, isolation des combles, VELUX, gouttières, nettoyage et démoussage : nous prenons en charge toute votre toiture.",
       ["Courtry", "Vaujours", "Montfermeil", "Clichy-sous-Bois", "Livry-Gargan", "Le Pin"]),
    _v("Livry-Gargan", "Seine-Saint-Denis", "93", "93190",
       "Pavillons, maisons en meulière et résidences : votre couvreur à Livry-Gargan, de Gargan au parc de la Poudrerie.",
       "Grande commune pavillonnaire de l'est de la Seine-Saint-Denis, Livry-Gargan mêle maisons en meulière du début du XXe siècle, pavillons des années 1950 à 1980 et petites copropriétés. Beaucoup de ces toitures arrivent en fin de vie et méritent une rénovation accompagnée d'une meilleure isolation.",
       "Depuis Courtry, nous intervenons à Livry-Gargan pour la réfection complète de toitures en tuiles, l'isolation des combles et des rampants, la pose de fenêtres de toit VELUX, la zinguerie et l'entretien, avec un interlocuteur unique du devis au SAV.",
       ["Vaujours", "Coubron", "Clichy-sous-Bois", "Le Raincy", "Sevran", "Les Pavillons-sous-Bois"]),
    _v("Noisy-le-Grand", "Seine-Saint-Denis", "93", "93160",
       "Pavillons, maisons des bords de Marne et copropriétés : votre couvreur à Noisy-le-Grand.",
       "Entre les bords de Marne et le quartier du Mont d'Est, Noisy-le-Grand associe des quartiers pavillonnaires anciens, des maisons de ville et de nombreuses copropriétés plus récentes. Tuiles, ardoise, zinc et toitures terrasses : nous y rencontrons tous les types de couverture.",
       "Nous intervenons à Noisy-le-Grand auprès des particuliers, des syndics et des copropriétés : rénovation et remplacement de toiture, étanchéité de toiture terrasse, isolation RGE, fenêtres de toit et zinguerie, avec suivi d'exécution et SAV interne.",
       ["Gournay-sur-Marne", "Champs-sur-Marne", "Bry-sur-Marne", "Villiers-sur-Marne", "Neuilly-sur-Marne", "Chelles"]),
    _v("Torcy", "Seine-et-Marne", "77", "77200",
       "Maisons individuelles et résidences de Marne-la-Vallée : votre couvreur à Torcy.",
       "Ville du Val Maubuée, entre la Marne et la base de loisirs de Vaires-Torcy, Torcy compte de nombreux lotissements et résidences construits à partir des années 1970 et 1980, à côté d'un centre ancien plus traditionnel. Ces toitures atteignent l'âge où l'on refait la couverture et l'isolation.",
       "Nous accompagnons les propriétaires et les copropriétés de Torcy : rénovation de toiture, isolation des combles par soufflage ou sous rampants, remplacement de VELUX, gouttières et descentes en zinc, nettoyage et démoussage. Visite et devis gratuits.",
       ["Vaires-sur-Marne", "Noisiel", "Champs-sur-Marne", "Lognes", "Collégien", "Chelles"]),
    _v("Vaires-sur-Marne", "Seine-et-Marne", "77", "77360",
       "Pavillons et maisons des bords de Marne : votre couvreur à Vaires-sur-Marne, à deux pas de Courtry.",
       "Entre Chelles et Torcy, Vaires-sur-Marne est une commune résidentielle des bords de Marne, connue pour son stade nautique. Ses quartiers de pavillons et de maisons anciennes présentent surtout des toitures en tuiles mécaniques et en tuiles plates.",
       "Toute proche de notre siège de Courtry, Vaires-sur-Marne fait partie de notre secteur de tous les jours : rénovation et remplacement de toiture, isolation RGE, fenêtres de toit, zinguerie, nettoyage et entretien, avec une équipe SAV à proximité.",
       ["Chelles", "Torcy", "Brou-sur-Chantereine", "Pomponne", "Courtry", "Noisiel"]),
]


def courtry(v):
    url = f"/{v['slug']}/"
    name = v["name"]
    dd = dept_of(v["num"])
    trail = [("/", "Accueil"), (f"/{dd['slug']}/", f"Couvreur {dd['name']} ({v['num']})"), (url, "Couvreur Courtry")]
    near = nearest_villes(v, k=8)
    near_html = "".join(f'<a href="/{o["slug"]}/">Couvreur {o["name"]} <small>({round(_dist(name, o["name"]))} km)</small></a>' for o in near)
    page_of = {o["name"]: o["slug"] for o in VILLES}
    vois = ", ".join(f'<a href="/{page_of[c]}/">{c}</a>' if c in page_of else c for c in v["voisines"])
    faq = [
        ("Où se trouve JMC Couverture à Courtry ?",
         f"Notre siège, notre atelier et notre flotte de véhicules sont installés au {BIZ['street']}, {BIZ['zip']} Courtry. Nous nous déplaçons chez vous pour la visite et le devis, gratuitement et sans engagement."),
        ("Pouvez-vous intervenir rapidement à Courtry ?",
         "Nos équipes partent chaque jour de Courtry. Pour un chantier sur la commune ou dans les communes voisines, la visite de diagnostic s'organise facilement, et notre équipe SAV reste à proximité après les travaux."),
        ("Faut-il une autorisation de la mairie de Courtry pour refaire sa toiture ?",
         "Si les travaux modifient l'aspect extérieur (matériau, couleur, fenêtres de toit), une déclaration préalable doit généralement être déposée en mairie. Nous pouvons gérer ces démarches pour vous, du dossier au dépôt en mairie."),
        ("Quels travaux de toiture réalisez-vous à Courtry ?",
         "Rénovation et remplacement de toiture, couverture zinc et tuiles, isolation des combles et des rampants (entreprise RGE), fenêtres de toit VELUX et lucarnes, toiture de maison neuve, étanchéité de toiture terrasse, zinguerie, nettoyage et entretien, travaux pour copropriétés."),
    ]
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Couvreur à Courtry",
           "serviceType": "Couverture, charpente et zinguerie", "url": SITE + url,
           "provider": {"@id": SITE + "/#entreprise"},
           "areaServed": {"@type": "City", "name": "Courtry",
                          "containedInPlace": {"@type": "AdministrativeArea", "name": "Seine-et-Marne"}}}
    lds = [org_ld(), crumbs_ld(trail), svc, faq_ld(faq)]
    html = head("Couvreur à Courtry (77181) : JMC Couverture depuis 1985",
                f"Couvreur à Courtry depuis 1985 : siège, atelier et équipes sur place. Couverture zinc et tuiles, rénovation, isolation RGE. Devis gratuit ☎ {BIZ['phone']}.",
                url, lds)
    html += header(url)
    _PAGE["bref"] = (f"JMC Couverture (Société JMC) est une entreprise de couverture, charpente et zinguerie installée à Courtry (77181) "
                     f"depuis 1985, au {BIZ['street']}. Son siège, son atelier et sa flotte de véhicules sont sur la commune. "
                     f"Spécialités : couverture zinc et tuiles, rénovation et isolation de toiture (RGE), fenêtres de toit, maisons neuves "
                     f"et copropriétés. Devis gratuit au {BIZ['phone']}.")
    html += page_hero(trail, "Seine-et-Marne (77) · 77181", "Couvreur à Courtry : votre entreprise de couverture locale", v["lead"])
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    <h2>JMC Couverture, installée à Courtry depuis 1985</h2>
    <p>Courtry n'est pas pour nous une zone d'intervention parmi d'autres : c'est là que se trouvent notre siège, notre atelier et notre flotte de véhicules. Chaque matin, nos équipes de couvreurs, charpentiers et zingueurs partent de la rue Charles Van Wyngene vers les chantiers de la commune et de toute l'Île-de-France.</p>
    <p>Pour les habitants de Courtry, cette proximité change beaucoup de choses : une visite de diagnostic facile à organiser, un chef de chantier qui suit les travaux de près, et une équipe SAV et qualité interne qui reste joignable et disponible après le chantier.</p>
    {photo("depot")}
    <h2>Les toitures de Courtry</h2>
    <p>Commune résidentielle de Seine-et-Marne, à la limite de la Seine-Saint-Denis, Courtry compte surtout des maisons individuelles : pavillons en tuiles mécaniques ou plates, maisons plus anciennes du centre et constructions récentes. Nous connaissons ces toitures pour y intervenir depuis 1985, et nous savons à quel moment un nettoyage suffit et quand une rénovation devient nécessaire.</p>
    <h2>Nos services de couverture à Courtry</h2>
    <ul class="checks">
      <li><a href="/renovation-toiture/"><strong>Rénovation et remplacement de toiture</strong></a> : réfection complète en <a href="/toiture-tuile/">tuiles</a>, ardoise ou zinc, de la charpente aux gouttières.</li>
      <li><a href="/couverture-zinc-bardage/"><strong>Couverture zinc et bardage</strong></a> pour maisons d'architecte, extensions et surélévations.</li>
      <li><a href="/isolation-toiture/"><strong>Isolation de toiture</strong></a>, <a href="/isolation-rampants/">sous rampants</a> ou <a href="/isolation-combles-perdus/">combles perdus</a>, par une entreprise RGE.</li>
      <li><a href="/fenetre-de-toit-velux-lucarnes/"><strong>Fenêtres de toit VELUX et lucarnes</strong></a> : remplacement, création et restauration.</li>
      <li><a href="/toiture-maison-neuve/"><strong>Toiture de maison neuve</strong></a> : charpente, couverture et zinguerie de votre construction.</li>
      <li><a href="/etancheite-toiture-terrasse/"><strong>Étanchéité de toiture terrasse</strong></a> et reprise des descentes d'eaux pluviales.</li>
      <li><a href="/nettoyage-toiture/"><strong>Nettoyage, démoussage et entretien</strong></a> avec traitement hydrofuge.</li>
      <li><a href="/couvreur-copropriete-syndic/"><strong>Copropriétés et syndics</strong></a> : devis détaillé pour l'assemblée générale et suivi des travaux.</li>
    </ul>
    {cta_inline("Un projet de toiture à Courtry ?", "Nos équipes partent chaque jour de Courtry : visite et devis gratuits.")}
    <h2>Une méthode de chantier claire</h2>
    <p>Visite et diagnostic gratuits, devis détaillé poste par poste, démarches en mairie gérées si besoin, chantier sûr et propre, accès au toit pendant les travaux pour constater l'avancement, contrôle qualité et procès-verbal de réception : découvrez <a href="/notre-methode-sav-qualite/">notre méthode, notre SAV et notre suivi qualité</a>.</p>
    {reviews_block(["lily", "richard"], "Ce que nos clients en disent")}
    {commune_block("Courtry")}
    <h2>Engagés dans la vie de Courtry</h2>
    <p>Implantée à Courtry depuis 1985, JMC soutient la vie locale, notamment le club de football <a href="{BIZ['partenaires'][0][2]}" target="_blank" rel="noopener">CS Courtry Académie</a>. Une grande partie de nos clients nous vient du bouche-à-oreille.</p>
    {photo("equipe")}
    <h3>Communes proches de Courtry</h3>
    <p>Nous intervenons aussi à {vois}, et dans toute la Seine-et-Marne : voir notre page <a href="/{dd['slug']}/">couvreur {dd['art']} {dd['name']}</a>.</p>
    <h2>Votre couvreur dans les villes autour de Courtry</h2>
    <div class="city-links">{near_html}</div>
  </article>
  {aside("Votre couvreur à Courtry")}
</div></section>
"""
    html += faq_html(faq, "Questions fréquentes – couvreur à Courtry")
    html += cta_band("Un projet de toiture à Courtry ?", "Visite sur place et devis détaillé gratuits, sans engagement.")
    html += footer()
    write(url, html)


def villes():
    for v in VILLES:
        courtry(v) if v["name"] == "Courtry" else ville(v)


def copropriete():
    trail = [("/", "Accueil"), ("/couvreur-copropriete-syndic/", "Copropriétés et syndics")]
    faq = [
        ("Travaillez-vous avec les syndics professionnels et bénévoles ?",
         "Oui. Nous intervenons pour des syndics professionnels, des syndics bénévoles et des conseils syndicaux, sur des copropriétés de toutes tailles, du petit immeuble à la résidence de plusieurs bâtiments."),
        ("Fournissez-vous des devis pour l'assemblée générale ?",
         "Oui. Après visite et diagnostic, nous remettons un devis détaillé poste par poste, accompagné d'un descriptif des travaux et, si besoin, de plusieurs variantes, pour faciliter le vote en assemblée générale."),
        ("Quelles aides pour isoler les combles d'une copropriété ?",
         "Entreprise RGE, nous permettons à la copropriété de prétendre aux aides à la rénovation énergétique, comme les primes CEE ou MaPrimeRénov' Copropriété lorsque les travaux s'inscrivent dans un projet de rénovation globale. L'éligibilité dépend des conditions en vigueur et du projet."),
        ("Comment se passent les travaux dans un immeuble habité ?",
         "Nous organisons le chantier en site occupé : information des résidents, protection des parties communes, sécurisation des accès, gestion des déchets et respect des horaires. Un interlocuteur unique assure le suivi avec le syndic."),
        ("Pouvez-vous intervenir pour une réparation ponctuelle ?",
         "Oui : remplacement de tuiles ou d'ardoises, reprise de solins, chéneaux, descentes, fenêtres de toit ou lucarnes. Nous établissons un constat et un devis rapidement pour le syndic."),
        ("Pouvez-vous aider à préparer le plan pluriannuel de travaux ?",
         "Nous réalisons un état des lieux complet de la toiture (couverture, charpente, zinguerie, isolation) et chiffrons les travaux à prévoir, des éléments utiles au diagnostic et au plan pluriannuel de travaux (PPT) désormais obligatoires pour les copropriétés."),
    ]
    desc = "Travaux de toiture pour copropriétés et syndics : réfection, réparation, isolation des combles, fenêtres de toit VELUX, lucarnes et zinguerie."
    svc = service_ld("Couverture et isolation pour copropriétés", "/couvreur-copropriete-syndic/", desc)
    svc["audience"] = {"@type": "BusinessAudience", "audienceType": "Syndics de copropriété et conseils syndicaux"}
    lds = [org_ld(), crumbs_ld(trail), svc, faq_ld(faq)]
    html = head("Couvreur copropriété et syndic en Île-de-France | JMC",
                "Couvreur pour syndics et copropriétés : réfection et réparation de toiture, isolation des combles RGE, VELUX, lucarnes. Devis pour l'assemblée générale.",
                "/couvreur-copropriete-syndic/", lds)
    html += header("/couvreur-copropriete-syndic/")
    html += page_hero(trail, "Copropriétés · Syndics", "Couvreur pour copropriétés et syndics en Île-de-France",
                      "Réfection et réparation de toiture, isolation des combles, fenêtres de toit VELUX et lucarnes : une entreprise structurée, certifiée QUALIBAT et RGE, qui parle le langage des syndics et des conseils syndicaux.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("drone", eager=True)}
    <h2>Un partenaire fiable pour les syndics</h2>
    <p>Depuis 1985, JMC intervient sur des immeubles, des résidences et des bâtiments publics en Île-de-France : immeubles <a href="/couvreur-paris/">parisiens</a> rue de la Croix-Nivert ou boulevard de Sébastopol, programmes pour des promoteurs, écoles et équipements communaux. Nous savons ce qu'attend un gestionnaire de copropriété : des devis clairs, des délais tenus, un chantier propre et un interlocuteur joignable.</p>

    <h2>Travaux de toiture en copropriété</h2>
    <h3>Réfection et réparation de couverture</h3>
    <p>Réfection complète de toiture d'immeuble en tuiles, ardoise ou zinc, réparations ponctuelles, remplacement de tuiles et d'ardoises, reprise de faîtages, de <a href="/souche-cheminee-solin-abergement/">souches, solins et abergements de cheminées</a>.</p>
    <h3>Isolation des combles</h3>
    <p><a href="/isolation-combles-perdus/">Isolation des combles perdus</a> par soufflage ou déroulage, <a href="/isolation-rampants/">isolation sous rampants</a> des lots aménagés sous les toits, isolation par l'extérieur lors d'une réfection : des travaux RGE qui améliorent le DPE collectif et le confort des derniers étages. Voir aussi notre page <a href="/isolation-toiture/">isolation de toiture</a>.</p>
    <h3>Fenêtres de toit VELUX</h3>
    <p>Remplacement de fenêtres de toit VELUX et d'autres marques, souvent dans les dimensions existantes, création de fenêtres de toit pour les lots sous combles, raccords d'étanchéité, volets roulants et stores. Détails sur notre page <a href="/fenetre-de-toit-velux-lucarnes/">fenêtres de toit et lucarnes</a>.</p>
    <h3>Lucarnes</h3>
    <p>Restauration et habillage zinc des lucarnes existantes, réfection des jouées et des couvertures de lucarnes, création de lucarnes lorsque le règlement de copropriété et l'urbanisme le permettent.</p>
    <h3>Zinguerie et eaux pluviales</h3>
    <p>Chéneaux, gouttières, descentes, noues, terrassons et brisis en zinc : nous reprenons l'ensemble de la <a href="/zinguerie/">zinguerie</a> de l'immeuble.</p>

    <h2>Notre méthode avec le syndic</h2>
    <ol class="steps">
      <li><strong>Visite et état des lieux</strong><br>Inspection de la toiture, des combles et de la zinguerie, photos et constat.</li>
      <li><strong>Devis détaillé pour l'assemblée générale</strong><br>Descriptif, quantités, variantes éventuelles et planning prévisionnel.</li>
      <li><strong>Préparation du chantier</strong><br>Démarches de voirie et d'urbanisme, échafaudage, information des résidents.</li>
      <li><strong>Travaux et suivi</strong><br>Un interlocuteur unique, des points d'avancement réguliers avec le syndic.</li>
      <li><strong>Réception</strong><br>Réception des travaux, photos, attestations et garanties pour le dossier de la copropriété.</li>
      <li><strong>SAV et suivi</strong><br>Notre <a href="/notre-methode-sav-qualite/">équipe SAV et qualité interne</a> reste l'interlocutrice du syndic après le chantier.</li>
    </ol>

    <h2>Loi Climat : anticiper les travaux</h2>
    <p>Diagnostic de performance énergétique collectif et plan pluriannuel de travaux (PPT) s'imposent désormais aux copropriétés. La toiture et l'isolation des combles y figurent presque toujours parmi les postes prioritaires : nous vous aidons à les chiffrer et à les planifier.</p>
  </article>
  {aside("Syndics : pourquoi JMC ?")}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes des syndics et conseils syndicaux")
    html += cta_band("Un immeuble à faire diagnostiquer ?", "Visite, état des lieux et devis pour votre assemblée générale, gratuits.")
    html += footer()
    write("/couvreur-copropriete-syndic/", html)


def fenetres():
    trail = [("/", "Accueil"), ("/fenetre-de-toit-velux-lucarnes/", "Fenêtres de toit et lucarnes")]
    faq = [
        ("Combien de temps pour remplacer une fenêtre de toit VELUX ?",
         "Un remplacement dans les mêmes dimensions se fait généralement en une journée, sans reprendre la couverture autour. Un changement de taille ou une création demande davantage de travail sur la charpente et la couverture."),
        ("Faut-il une autorisation pour créer une fenêtre de toit ou une lucarne ?",
         "Oui en général : la création d'une fenêtre de toit ou d'une lucarne modifie l'aspect extérieur et nécessite une déclaration préalable en mairie, voire l'accord de l'Architecte des Bâtiments de France en secteur protégé. En copropriété, l'accord de l'assemblée générale est aussi nécessaire."),
        ("Peut-on motoriser une fenêtre de toit existante ?",
         "Selon le modèle, il est possible d'ajouter une motorisation, un volet roulant solaire ou un store. Souvent, le remplacement par une fenêtre neuve plus performante et motorisée est la meilleure option."),
        ("Quelle différence entre lucarne et fenêtre de toit ?",
         "La fenêtre de toit s'intègre dans le plan de la toiture. La lucarne est un petit ouvrage maçonné ou en charpente qui dépasse du toit, avec sa propre couverture : elle apporte de la hauteur sous plafond et du caractère, mais demande plus de travaux."),
    ]
    desc = "Pose, remplacement et création de fenêtres de toit VELUX, restauration et création de lucarnes, habillage zinc, pour particuliers et copropriétés."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Fenêtres de toit et lucarnes", "/fenetre-de-toit-velux-lucarnes/", desc), faq_ld(faq)]
    html = head("Pose et remplacement de VELUX, fenêtre de toit et lucarne | JMC",
                "Remplacement et pose de fenêtres de toit VELUX, création et rénovation de lucarnes en zinc ou ardoise en Île-de-France. Devis gratuit.",
                "/fenetre-de-toit-velux-lucarnes/", lds)
    html += header("/fenetre-de-toit-velux-lucarnes/")
    html += page_hero(trail, "Fenêtres de toit · Lucarnes", "Pose et remplacement de VELUX, fenêtres de toit et lucarnes",
                      "Plus de lumière sous les toits, une isolation renforcée, des combles enfin habitables : nos couvreurs posent et remplacent vos fenêtres de toit et créent ou restaurent vos lucarnes.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("mansarde", eager=True)}
    <h2>Pose et remplacement de VELUX</h2>
    <h3>Remplacement de VELUX et de fenêtres de toit</h3>
    <p>Une fenêtre de toit de plus de 20 ans laisse passer l'air, la chaleur et parfois l'eau. Nous remplaçons vos fenêtres VELUX ou d'autres marques, le plus souvent dans les dimensions existantes, avec un raccord d'étanchéité neuf et un isolant périphérique : un gain immédiat de confort.</p>
    <h3>Pose de VELUX et création de fenêtre de toit</h3>
    <p>Pour éclairer des combles aménagés, nous ouvrons la toiture, réalisons le chevêtre dans la charpente, posons la fenêtre et refaisons la couverture autour dans les règles de l'art.</p>
    <h3>Options de confort</h3>
    <ul class="checks">
      <li>Fenêtres à rotation ou à projection, verrières d'angle</li>
      <li>Motorisation et capteur de pluie</li>
      <li>Volets roulants solaires et stores occultants</li>
      <li>Vitrages isolants et phoniques</li>
    </ul>

    <h2>Lucarnes</h2>
    <h3>Restauration de lucarnes anciennes</h3>
    <p>Lucarnes en ardoise, en zinc ou en bois : nous reprenons leur couverture, leurs jouées, leurs habillages et leur zinguerie, en respectant le style de la maison ou de l'immeuble, comme sur cette maison bourgeoise aux trois lucarnes habillées de zinc.</p>
    <h3>Création de lucarnes</h3>
    <p>Lucarne jacobine, capucine, rampante ou <a href="/chien-assis-lucarne/">chien-assis</a> : nous créons la lucarne adaptée à votre toiture et à votre projet d'aménagement, de la charpente à la couverture et à la <a href="/couverture-zinc-bardage/">finition zinc</a>.</p>
    {photo("drone")}

    <h2>Pour les particuliers comme pour les copropriétés</h2>
    <p>Nous intervenons dans les maisons individuelles comme dans les immeubles, en lien avec le <a href="/couvreur-copropriete-syndic/">syndic de copropriété</a> pour les fenêtres de toit et les lucarnes des lots sous combles. Ces travaux se combinent idéalement avec une <a href="/isolation-toiture/">isolation de toiture</a> ou une <a href="/renovation-toiture/">rénovation complète</a>.</p>
    {reviews_block(['richard', 'marcelino'], "Ils nous ont confié leurs VELUX")}
    <p class="small">VELUX est une marque déposée de son propriétaire. JMC pose et remplace les fenêtres de toit de cette marque et d'autres fabricants.</p>
  {materiaux_block(["VELUX"], "Les fenêtres de toit que nous posons")}
  </article>
  {aside("Fenêtres de toit et lucarnes")}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, "Questions fréquentes sur les fenêtres de toit et les lucarnes")
    html += cta_band("Plus de lumière sous vos toits ?", "Devis gratuit pour vos fenêtres de toit et lucarnes.")
    html += footer()
    write("/fenetre-de-toit-velux-lucarnes/", html)


def promotion():
    trail = [("/", "Accueil"), ("/couvreur-promotion-immobiliere/", "Promotion immobilière")]
    faq = [
        ("Quels types de programmes réalisez-vous ?",
         "Logements collectifs, maisons individuelles groupées, résidences, équipements publics et scolaires : nous réalisons les lots charpente, couverture et zinguerie de programmes neufs et de réhabilitations en Île-de-France."),
        ("Quels documents fournissez-vous ?",
         "Attestations d'assurance décennale et de responsabilité civile, qualifications QUALIBAT et RGE, documents de sécurité et de chantier, puis dossier des ouvrages exécutés à la réception, selon les exigences du maître d'ouvrage."),
        ("Pouvez-vous tenir des plannings serrés ?",
         "Oui. Nos équipes, notre atelier et notre flotte de véhicules sont dimensionnés pour la promotion immobilière : nous mobilisons les compagnons nécessaires pour tenir les jalons de mise hors d'eau et de livraison."),
        ("Un particulier peut-il bénéficier de cette organisation ?",
         "Oui, c'est tout l'intérêt : les particuliers profitent de la même structure, des mêmes équipes et des mêmes méthodes que nos clients promoteurs, avec un interlocuteur dédié du devis à la réception."),
    ]
    desc = "Lots charpente, couverture et zinguerie pour promoteurs immobiliers, constructeurs et maîtres d'œuvre en Île-de-France."
    lds = [org_ld(), crumbs_ld(trail), service_ld("Couverture pour la promotion immobilière", "/couvreur-promotion-immobiliere/", desc), faq_ld(faq)]
    html = head("Couvreur pour la promotion immobilière en Île-de-France | JMC",
                "Charpente, couverture et zinguerie pour promoteurs, constructeurs et maîtres d'œuvre en Île-de-France. Équipes dédiées, plannings tenus, QUALIBAT & RGE.",
                "/couvreur-promotion-immobiliere/", lds)
    html += header("/couvreur-promotion-immobiliere/")
    html += page_hero(trail, "Promotion immobilière", "Couvreur de la promotion immobilière, au service des promoteurs et des particuliers",
                      "Depuis 1985, promoteurs, architectes et collectivités nous confient la charpente, la couverture et la zinguerie de leurs programmes. Cette structure et ces équipes sont aussi à la disposition des particuliers.")
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("depot", eager=True)}
    <h2>Une structure taillée pour la promotion immobilière</h2>
    <p>Travailler pour la promotion immobilière impose une organisation que peu d'entreprises de couverture possèdent : des équipes nombreuses et qualifiées, un atelier de façonnage, une flotte de véhicules, un encadrement de chantier et une capacité à mener plusieurs opérations en parallèle. C'est la structure que JMC a construite depuis 1985 à Courtry.</p>
    <ul class="checks">
      <li><strong>Des équipes dédiées</strong> : couvreurs, charpentiers et zingueurs salariés de l'entreprise</li>
      <li><strong>Un atelier</strong> pour façonner la zinguerie et préparer les chantiers</li>
      <li><strong>Une flotte de véhicules</strong> pour intervenir en Île-de-France</li>
      <li><strong>Un encadrement de chantier</strong> et un interlocuteur unique pour le maître d'ouvrage</li>
      <li><strong>Des garanties solides</strong> : décennale, responsabilité civile, QUALIBAT, RGE</li>
      <li><strong>Une <a href="/notre-methode-sav-qualite/">équipe SAV et qualité interne</a></strong> pour le contrôle avant réception et la levée des réserves</li>
    </ul>

    <h2>Nos prestations pour les promoteurs</h2>
    <ul class="checks">
      <li>Lots charpente, couverture et zinguerie de logements collectifs et de maisons individuelles groupées</li>
      <li>Couvertures tuiles, ardoise, zinc et bac acier, toitures-terrasses</li>
      <li>Bardages zinc, habillages, lucarnes et fenêtres de toit</li>
      <li>Réhabilitation d'immeubles anciens : charpente, couverture, balcons et ouvrages en plomb ou en zinc</li>
      <li>Respect des plannings de mise hors d'eau, des exigences des bureaux de contrôle et des levées de réserves</li>
    </ul>

    <h2>Ils nous font confiance</h2>
    <p>Bouygues Immobilier, Kaufman &amp; Broad, Nexity, Archicrea, des architectes et des collectivités d'Île-de-France : rue de la Croix-Nivert et rue Raffet à <a href="/couvreur-paris/">Paris</a>, boulevard de Sébastopol, groupes scolaires de Montfermeil… Voir <a href="/nos-references/">nos références</a>.</p>

    <h2>Et pour les particuliers : la même structure</h2>
    <p>Les particuliers bénéficient exactement des mêmes équipes et des mêmes méthodes : diagnostic précis, devis détaillé, planning tenu, chantier encadré et propre. Que vous fassiez <a href="/toiture-maison-neuve/">construire votre maison</a>, <a href="/renovation-toiture/">rénover votre toiture</a>, <a href="/isolation-toiture/">l'isoler</a> ou réaliser une <a href="/couverture-zinc-bardage/">maison d'architecte en zinc</a>, vous êtes accompagné par une entreprise capable de mener des chantiers d'envergure.</p>
  </article>
  {aside("Promoteurs, constructeurs, maîtres d'œuvre")}
</div></section>
"""
    html += faq_html(faq, "Questions fréquentes – promotion immobilière")
    html += cta_band("Un programme à consulter ?", "Envoyez-nous votre dossier de consultation : réponse et chiffrage rapides.")
    html += footer()
    write("/couvreur-promotion-immobiliere/", html)


PROCESS = [
    ("Écoute et premier contact", "Par téléphone ou via le formulaire, vous nous décrivez votre projet. Un interlocuteur dédié vous est attribué dès le départ."),
    ("Visite technique et diagnostic", "Un professionnel inspecte la couverture, la charpente, la zinguerie et l'isolation, photos à l'appui."),
    ("Devis détaillé et conseil", "Un devis clair, poste par poste, avec nos recommandations, les variantes possibles et les aides mobilisables."),
    ("Démarches et préparation", "Nous pouvons gérer les démarches en mairie, travailler avec votre maître d'œuvre et vous recommander des prestataires compétents pour préparer au mieux les travaux, puis planifier et préparer le chantier en atelier."),
    ("Chantier sûr, propre et suivi", "Des équipes formées à la sécurité et à la propreté, un chef de chantier, un suivi d'exécution tout au long des travaux, et la possibilité d'accéder au toit, accompagné et en sécurité, pour constater le savoir-faire et l'avancement des travaux."),
    ("Contrôle qualité et PV de réception", "Les travaux sont vérifiés par notre équipe qualité, puis réceptionnés avec vous : un procès-verbal de réception est signé, photos et attestations vous sont remises."),
    ("SAV et suivi dans la durée", "Après le chantier, notre équipe SAV interne reste votre interlocutrice pour toute question ou intervention liée à nos travaux."),
]


def process_html(n=None):
    items = "".join(f"<li><strong>{t}</strong><br>{d}</li>" for t, d in PROCESS[:n])
    return f'<ol class="steps grid g2">{items}</ol>'


def methode():
    trail = [("/", "Accueil"), ("/notre-methode-sav-qualite/", "Notre méthode, SAV et qualité")]
    faq = [
        ("Qui contacter après la fin de mon chantier ?",
         "Notre équipe SAV et qualité, interne à l'entreprise. Elle connaît votre chantier et organise le suivi avec nos équipes."),
        ("Quelles garanties couvrent mes travaux ?",
         "Après la réception, vos travaux bénéficient des garanties légales : garantie de parfait achèvement (1 an), garantie biennale de bon fonctionnement des équipements (2 ans) et garantie décennale (10 ans), couverte par notre assurance."),
        ("Comment est contrôlée la qualité des travaux ?",
         "Chaque chantier est encadré par un chef de chantier et vérifié par notre équipe qualité avant la réception : étanchéité, finitions, zinguerie, propreté. La réception se fait ensuite avec vous."),
    ]
    page = {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/notre-methode-sav-qualite/",
            "name": "Notre méthode, SAV et qualité", "about": {"@id": SITE + "/#entreprise"}}
    lds = [org_ld(), crumbs_ld(trail), page, faq_ld(faq)]
    html = head("Notre méthode : sécurité, propreté, SAV et qualité | JMC",
                "La méthode JMC en 7 étapes : équipes formées à la sécurité et à la propreté, contrôle qualité avant réception et équipe SAV interne dédiée.",
                "/notre-methode-sav-qualite/", lds)
    html += header("/notre-methode-sav-qualite/")
    html += page_hero(trail, "Méthode · SAV · Qualité", "Notre méthode : du premier contact au SAV, une équipe dédiée",
                      "Une toiture réussie ne s'arrête pas à la fin du chantier. Méthode éprouvée sur les chantiers de promotion immobilière, contrôle qualité avant réception et équipe SAV interne : vous êtes suivi avant, pendant et après les travaux.")
    html += f"""
<section><div class="wrap">
  <div class="section-head"><span class="eyebrow">Notre process</span><h2>7 étapes pour un chantier maîtrisé</h2>
  <p>La même méthode pour un particulier, un syndic ou un promoteur : c'est ce qui garantit des délais tenus et un résultat durable.</p></div>
  {process_html()}
</div></section>
{secu_proprete()}

<section class="section-alt"><div class="wrap split">
  <article class="prose">
    <h2>Une équipe SAV et qualité dédiée, en interne</h2>
    <p>Chez JMC, le service après-vente n'est pas une formalité. Une <strong>équipe interne est dédiée au SAV et à la qualité</strong> : elle contrôle les chantiers avant leur réception, puis reste votre interlocutrice une fois les travaux terminés.</p>
    <ul class="checks">
      <li><strong>Contrôle avant réception</strong> : étanchéité, finitions, zinguerie, nettoyage du chantier</li>
      <li><strong>Réception avec vous</strong>, photos et attestations remises</li>
      <li><strong>Un interlocuteur SAV identifié</strong> après le chantier, au sein de l'entreprise</li>
      <li><strong>Intervention de nos propres équipes</strong> pour toute demande liée à nos travaux</li>
      <li><strong>Garanties légales</strong> : parfait achèvement, biennale et décennale</li>
    </ul>
    <h2>Transparence pendant les travaux</h2>
    <ul class="checks">
      <li><strong>Accès au toit pendant les travaux</strong> : accompagné par notre chef de chantier et en toute sécurité, vous pouvez monter constater le savoir-faire de nos équipes et voir où va votre argent</li>
      <li><strong>Suivi d'exécution</strong> : points d'avancement réguliers et photos à chaque étape clé</li>
      <li><strong>PV de réception</strong> : un procès-verbal de réception signé ensemble à la fin du chantier, point de départ de vos garanties</li>
    </ul>
    <h2>Démarches, maîtres d'œuvre et prestataires</h2>
    <ul class="checks">
      <li><strong>Démarches en mairie</strong> : nous pouvons préparer et déposer pour vous la déclaration préalable de travaux</li>
      <li><strong>Maîtres d'œuvre et architectes</strong> : nous travaillons régulièrement à leurs côtés et suivons leurs prescriptions</li>
      <li><strong>Prestataires compétents</strong> : nous pouvons vous recommander des professionnels de confiance pour préparer au mieux vos travaux</li>
    </ul>
    <h2>Pourquoi c'est important</h2>
    <p>Beaucoup d'entreprises disparaissent une fois le chantier payé. Notre structure, construite pour répondre aux exigences de la <a href="/couvreur-promotion-immobiliere/">promotion immobilière</a>, où chaque réserve doit être levée, nous permet d'assurer un vrai suivi dans la durée, pour les promoteurs comme pour les <a href="/toiture-maison-neuve/">particuliers</a> et les <a href="/couvreur-copropriete-syndic/">copropriétés</a>.</p>
    <p>Vous êtes déjà client et avez une demande de SAV ? <a href="/contact/">Contactez-nous</a> en choisissant « SAV – client JMC » dans le formulaire, ou appelez le <a href="tel:{BIZ['phone_intl']}">{BIZ['phone']}</a>.</p>
  </article>
  {aside("Suivi et qualité JMC")}
</div></section>
"""
    html += faq_html(faq, "Questions fréquentes sur le suivi et le SAV")
    html += cta_band()
    html += footer()
    write("/notre-methode-sav-qualite/", html)


def _guide(url, crumb, title, desc, eyebrow, h1, lead, body, faq, svc_name, cta=("Un projet ?", "Visite et devis gratuits par un couvreur-zingueur certifié QUALIBAT.")):
    trail = [("/", "Accueil"), (url, crumb)]
    lds = [org_ld(), crumbs_ld(trail), service_ld(svc_name, url, desc), faq_ld(faq)]
    html = head(title, desc, url, lds)
    html += header(url)
    html += page_hero(trail, eyebrow, h1, lead)
    html += f"""
<section><div class="wrap split">
  <article class="prose">
{body}
  </article>
  {aside()}
</div></section>
"""
    html += reviews_band()
    html += faq_html(faq, f"Questions fréquentes – {crumb.lower()}")
    html += cta_band(*cta)
    html += footer()
    write(url, html)


def chien_assis():
    faq = [
        ("Quelle est la différence entre un chien-assis et une lucarne ?",
         "Le chien-assis est un type de lucarne : son toit est incliné dans le sens inverse de la pente de la toiture, ce qui lui donne sa silhouette caractéristique. Dans le langage courant, on appelle souvent « chien-assis » toute lucarne qui dépasse du toit."),
        ("Faut-il une autorisation pour créer un chien-assis ?",
         "Oui. La création d'un chien-assis ou d'une lucarne modifie l'aspect extérieur : une déclaration préalable est en général nécessaire, et un permis de construire si la surface de plancher créée dépasse les seuils prévus par le code de l'urbanisme. En secteur protégé, l'avis de l'Architecte des Bâtiments de France est requis."),
        ("Quel est le prix d'un chien-assis ?",
         "Le prix d'un chien-assis dépend de sa taille, du type de lucarne, des modifications de charpente, de l'habillage (zinc, ardoise, tuile), de la menuiserie, de l'isolation et de l'accès au chantier. Chaque projet est chiffré sur mesure : après visite, nous vous remettons un devis détaillé, gratuit et sans engagement."),
        ("Comment obtenir un devis pour un chien-assis ?",
         "Décrivez votre projet en 2 minutes via notre formulaire de demande de devis ou appelez-nous au 01 64 21 38 37. Nous venons voir votre toiture et vos combles, vérifions la charpente et les règles d'urbanisme, puis nous vous remettons un devis détaillé gratuit."),
        ("Peut-on faire un chien-assis sur toute la longueur du toit ?",
         "Oui, c'est possible si la charpente et le PLU le permettent : c'est souvent une lucarne rampante ou un grand chien-assis qui crée une vraie hauteur sous plafond sur tout un versant. Les travaux de charpente sont alors plus importants et une autorisation d'urbanisme est nécessaire."),
        ("Lucarne ou fenêtre de toit VELUX : que choisir ?",
         "La fenêtre de toit est plus simple et plus économique. Le chien-assis ou la lucarne crée de la hauteur sous plafond, une vraie fenêtre verticale et du cachet, mais demande davantage de travaux. Nous vous conseillons selon votre projet."),
        ("Combien de temps durent les travaux ?",
         "Selon la taille et la complexité, la création d'une lucarne prend en général de quelques jours à deux semaines, la toiture étant protégée pendant toute la durée du chantier."),
    ]
    body = f"""    {photo("drone", eager=True)}
    <h2>Chien-assis et lucarnes : de la lumière et de l'espace sous les toits</h2>
    <p>Créer un chien-assis ou une lucarne, c'est transformer des combles sombres et bas de plafond en vraies pièces à vivre : une fenêtre verticale, de la hauteur sous plafond, une vue dégagée et un cachet incomparable. Couvreurs, charpentiers et zingueurs, nos équipes réalisent l'ensemble de l'ouvrage, de l'ouverture de la toiture à l'habillage final.</p>

    <h2>Chien-assis ou lucarne : quelle différence ?</h2>
    <p>On confond souvent les deux. En réalité, <strong>le chien-assis est un type de lucarne</strong>. « Lucarne » désigne toute ouverture verticale qui sort de la pente du toit ; « chien-assis » désigne précisément la lucarne dont le toit à un seul pan est incliné <strong>en sens inverse</strong> de la toiture, comme un chien assis sur son arrière-train.</p>
    <table class="facts">
      <tr><th>Chien-assis</th><td>Toit à un pan, pente inversée. Beaucoup de hauteur et de vitrage, silhouette typique des pavillons d'Île-de-France.</td></tr>
      <tr><th>Lucarne jacobine</th><td>Toit à deux pans et fronton triangulaire. Classique des maisons bourgeoises, en ardoise ou en tuile plate.</td></tr>
      <tr><th>Lucarne capucine</th><td>Toit à trois pans avec une croupe à l'avant. Discrète et élégante.</td></tr>
      <tr><th>Lucarne rampante</th><td>Un pan dans le même sens que la toiture, moins pentu. Gain de surface sur toute la longueur d'un versant.</td></tr>
    </table>
    <p>Jacobine ou chien-assis ? Le choix dépend du style de la maison, de la pente du toit, de la surface à gagner et des règles du PLU de votre commune. Nous vous conseillons lors de la visite.</p>

    <h2>Prix d'un chien-assis : ce qui fait varier le devis</h2>
    <p>Chaque chien-assis est unique : son coût se calcule sur mesure, après visite. Les éléments qui font varier le prix :</p>
    <ul class="checks">
      <li><strong>La taille</strong> : largeur de la lucarne et hauteur sous plafond recherchée ; un chien-assis « sur toute la longueur » du toit n'a pas le même coût qu'une lucarne simple.</li>
      <li><strong>La charpente</strong> : création du chevêtre, renfort ou modification des chevrons selon l'état de l'existant.</li>
      <li><strong>Le type de lucarne</strong> : chien-assis, jacobine, capucine ou rampante.</li>
      <li><strong>L'habillage</strong> : joues et toit en zinc, en ardoise ou en tuile, raccords en zinc ou en plomb.</li>
      <li><strong>La menuiserie et l'isolation</strong> de la lucarne.</li>
      <li><strong>L'accès et la sécurité</strong> : échafaudage, protections, évacuation des gravats.</li>
      <li><strong>Les démarches</strong> : déclaration préalable ou permis de construire, avis de l'Architecte des Bâtiments de France en secteur protégé.</li>
    </ul>
    {cta_inline("Obtenez le prix de votre chien-assis", "Visite, étude de faisabilité et devis détaillé gratuits, sans engagement.")}

    <h2>Les différents types de lucarnes</h2>
    <h3>Le chien-assis</h3>
    <p>Son toit à un seul pan est incliné dans le sens inverse de la toiture. Très répandu sur les maisons de la région parisienne, il offre un maximum de hauteur et de surface vitrée.</p>
    <h3>La lucarne jacobine</h3>
    <p>Lucarne à deux pans formant un fronton triangulaire en façade. C'est la lucarne classique des maisons bourgeoises et des toitures en ardoise ou en tuile plate.</p>
    <h3>La lucarne capucine</h3>
    <p>Lucarne à trois pans, dont un pan en croupe à l'avant. Élégante et discrète, elle se fond dans les toitures traditionnelles.</p>
    <h3>La lucarne rampante</h3>
    <p>Lucarne à un seul pan, incliné dans le même sens que la toiture mais avec une pente plus faible. Idéale pour gagner de la surface habitable sur toute la longueur d'un versant.</p>
    <h3>Les lucarnes en zinc et en ardoise</h3>
    <p>Joues, toit et fronton peuvent être habillés de <a href="/couverture-zinc-bardage/">zinc</a>, d'ardoise ou de tuile. Le zinc permet des lignes nettes et contemporaines ; l'ardoise s'impose sur les toitures <a href="/toiture-mansardee-brisis-terrasson/">mansardées</a> et les maisons de caractère.</p>
    {photo("mansarde")}

    <h2>Les étapes de la création d'un chien-assis</h2>
    <ol class="steps">
      <li><strong>Visite et étude</strong><br>Choix du type de lucarne, dimensions, vérification de la charpente et des règles d'urbanisme.</li>
      <li><strong>Démarches</strong><br>Nous pouvons gérer pour vous la déclaration préalable auprès de la mairie (plans, insertion, descriptif).</li>
      <li><strong>Ouverture et charpente</strong><br>Dépose de la couverture, création du chevêtre et de l'ossature de la lucarne.</li>
      <li><strong>Couverture et habillage</strong><br>Toit de la lucarne, joues, fronton, raccords d'étanchéité en zinc ou en plomb.</li>
      <li><strong>Menuiserie et isolation</strong><br>Pose de la fenêtre et isolation de la lucarne, pour un résultat étanche et performant.</li>
    </ol>

    <h2>Restaurer une lucarne ancienne</h2>
    <p>Joues fissurées, habillage zinc percé, fronton abîmé : nous restaurons aussi les lucarnes existantes, à l'identique, notamment sur les maisons bourgeoises, en meulière et les immeubles parisiens. Découvrez aussi nos <a href="/fenetre-de-toit-velux-lucarnes/">fenêtres de toit VELUX</a>.</p>"""
    _guide("/chien-assis-lucarne/", "Chien-assis et lucarnes",
           "Chien-assis toiture ou lucarne : types, prix et devis | JMC",
           "Créer un chien-assis sur votre toiture : types (jacobine, capucine, rampante), différence avec une lucarne, ce qui fait le prix. Devis gratuit en Île-de-France.",
           "Chien-assis · Lucarnes", "Chien-assis de toiture et lucarnes : création, devis et rénovation",
           "Jacobine, capucine, rampante ou chien-assis : nous créons et restaurons vos lucarnes, de la charpente à l'habillage en zinc ou en ardoise, en Île-de-France.",
           body, faq, "Création de chien-assis et de lucarnes",
           ("Un projet de chien-assis ?", "Étude, aide aux démarches et devis gratuits."))


def mansarde():
    faq = [
        ("Qu'est-ce qu'un brisis et un terrasson ?",
         "Une toiture mansardée comporte deux pentes par versant : le brisis, partie basse presque verticale qui abrite les fenêtres et les lucarnes, et le terrasson, partie haute à faible pente. Le brisis est souvent couvert d'ardoise ou de zinc, le terrasson le plus souvent de zinc."),
        ("Pourquoi le terrasson est-il souvent en zinc ?",
         "Sa pente est trop faible pour des ardoises ou des tuiles classiques. Le zinc, posé à joint debout ou à tasseaux, assure une parfaite étanchéité sur ces faibles pentes."),
        ("Peut-on isoler une toiture mansardée ?",
         "Oui. Lors de la réfection, l'isolation peut être placée par l'extérieur ou sous rampants, en traitant soigneusement la jonction entre brisis et terrasson, point faible fréquent des combles mansardés."),
        ("Une rénovation de mansarde nécessite-t-elle une autorisation ?",
         "Une réfection à l'identique est souvent dispensée, mais tout changement de matériau, de teinte ou de lucarnes demande en général une déclaration préalable, et l'avis de l'Architecte des Bâtiments de France en secteur protégé."),
    ]
    body = f"""    {photo("mansarde", eager=True)}
    <h2>La toiture mansardée, signature des maisons bourgeoises</h2>
    <p>Popularisée par l'architecte François Mansart au XVIIe siècle puis généralisée par l'architecture haussmannienne, la toiture à la Mansart permet de créer un étage habitable sous les combles. On la retrouve sur les immeubles parisiens comme sur les maisons bourgeoises de Saint-Maur-des-Fossés, de Nogent-sur-Marne ou de Neuilly-sur-Seine.</p>

    <h2>Le brisis : ardoise ou zinc</h2>
    <p>Partie basse et très pentue de la mansarde, le brisis porte les fenêtres et les <a href="/chien-assis-lucarne/">lucarnes</a>. Il est traditionnellement couvert d'ardoise naturelle posée au crochet ou au clou, ou habillé de zinc. Nous refaisons les brisis à l'identique ou dans le matériau autorisé par votre commune.</p>
    <h2>Le terrasson : le domaine du zinc</h2>
    <p>Partie haute à faible pente, le terrasson est le plus souvent couvert de zinc à joint debout ou à tasseaux. Mal entretenu, c'est une source fréquente d'infiltrations : nous le remplaçons avec ses accessoires (faîtage, ourlets, raccord avec le brisis).</p>
    {photo("drone")}

    <h2>Nos travaux sur les toitures mansardées</h2>
    <ul class="checks">
      <li>Réfection complète des brisis en ardoise ou en zinc</li>
      <li>Remplacement des terrassons en zinc</li>
      <li>Restauration et création de lucarnes, habillages zinc</li>
      <li>Chéneaux, gouttières et <a href="/cheneau-noue-zinc/">noues</a> en zinc</li>
      <li>Isolation des combles mansardés (entreprise RGE)</li>
      <li>Épis de faîtage, ornements et zinguerie décorative</li>
    </ul>
    <p>Pour les immeubles, nous intervenons en lien avec le <a href="/couvreur-copropriete-syndic/">syndic de copropriété</a>.</p>"""
    _guide("/toiture-mansardee-brisis-terrasson/", "Toiture mansardée",
           "Toiture mansardée : brisis ardoise, terrasson zinc | Couvreur JMC",
           "Rénovation de toiture mansardée en Île-de-France : brisis en ardoise ou zinc, terrasson zinc, lucarnes et isolation des combles, par des couvreurs-zingueurs.",
           "Toiture mansardée", "Toiture mansardée : brisis en ardoise et terrasson en zinc",
           "Réfection des brisis et des terrassons, lucarnes, zinguerie et isolation : nous rénovons les toitures à la Mansart des maisons bourgeoises et des immeubles d'Île-de-France.",
           body, faq, "Rénovation de toiture mansardée")


def cheneau():
    faq = [
        ("Qu'est-ce qu'une noue de toiture ?",
         "La noue est l'angle rentrant formé par la rencontre de deux versants de toit. L'eau de pluie s'y concentre : c'est l'un des points les plus sollicités de la couverture, généralement réalisé en zinc ou en plomb."),
        ("Quelle différence entre chéneau et gouttière ?",
         "La gouttière est suspendue en bas du toit. Le chéneau est un canal plus large, souvent encaissé dans la maçonnerie ou posé sur la corniche, typique des immeubles et des maisons anciennes."),
        ("Pourquoi mon chéneau fuit-il ?",
         "Soudures fatiguées, zinc percé par la corrosion, pente insuffisante, dilatation mal gérée ou débris qui bloquent l'écoulement. Un chéneau qui fuit endommage rapidement les murs et la charpente : il vaut mieux le refaire avant les dégâts."),
        ("Combien de temps dure un chéneau en zinc ?",
         "Bien posé et entretenu, un chéneau en zinc dure plusieurs décennies. Un nettoyage régulier des feuilles et débris prolonge nettement sa durée de vie."),
    ]
    body = f"""    {photo("meuliere", eager=True)}
    <h2>Chéneaux et noues : là où l'eau se concentre</h2>
    <p>Sur une toiture, toute l'eau de pluie converge vers quelques points clés : les noues, entre deux versants, et les chéneaux, qui la recueillent en bas du toit avant les descentes. Ces ouvrages en zinc travaillent en permanence ; lorsqu'ils vieillissent, ce sont eux qui provoquent les dégâts les plus coûteux.</p>

    <h2>La noue en zinc</h2>
    <p>Nous réalisons des noues en zinc façonnées sur mesure dans notre atelier, avec recouvrement correct des tuiles ou des ardoises, pour une évacuation rapide et durable de l'eau.</p>
    <h2>Le chéneau en zinc</h2>
    <h3>Chéneau encaissé</h3>
    <p>Intégré dans l'épaisseur de la maçonnerie ou derrière un acrotère, il est fréquent sur les immeubles et les maisons anciennes. Nous refaisons son fond (voligeage) et son habillage zinc, avec les joints de dilatation nécessaires.</p>
    <h3>Chéneau à l'égout et sur corniche</h3>
    <p>Posé en bas du versant, il protège la corniche et la façade. Nous le remplaçons avec ses talons, naissances et raccords aux descentes.</p>

    <h2>Nos travaux de zinguerie d'eaux pluviales</h2>
    <ul class="checks">
      <li>Création et réfection de noues en zinc</li>
      <li>Chéneaux encaissés et chéneaux sur corniche</li>
      <li>Gouttières pendantes, havraises et nantaises</li>
      <li>Descentes d'eaux pluviales en zinc et dauphins</li>
      <li>Couvertines et bandeaux en zinc</li>
      <li>Nettoyage et entretien des chéneaux et gouttières</li>
    </ul>
    <p>Voir aussi notre page <a href="/zinguerie/">zinguerie</a> et nos travaux pour <a href="/couvreur-copropriete-syndic/">copropriétés</a>.</p>"""
    _guide("/cheneau-noue-zinc/", "Chéneaux et noues en zinc",
           "Chéneau et noue en zinc : réfection et création | Couvreur JMC",
           "Réfection de chéneaux encaissés, noues en zinc, gouttières et descentes en Île-de-France, façonnés sur mesure par nos zingueurs. Devis gratuit.",
           "Zinguerie · Chéneaux · Noues", "Chéneaux et noues en zinc : réfection et création",
           "Noues, chéneaux encaissés, gouttières et descentes : nos zingueurs façonnent sur mesure les ouvrages qui protègent votre maison des eaux de pluie.",
           body, faq, "Chéneaux et noues en zinc")


def cheminee():
    faq = [
        ("Qu'est-ce qu'un solin de cheminée ?",
         "Le solin assure l'étanchéité entre la souche de cheminée et la couverture. Il peut être réalisé en mortier ou, plus durablement, avec une bande métallique en zinc ou en plomb engravée dans la maçonnerie."),
        ("Qu'est-ce que l'abergement d'une cheminée ?",
         "C'est l'ensemble des pièces en zinc ou en plomb posées autour de la souche, en amont, sur les côtés et en aval, pour rendre la jonction avec la toiture parfaitement étanche."),
        ("Quand faut-il refaire une souche de cheminée ?",
         "Joints qui se creusent, briques ou enduit qui s'effritent, couronnement fissuré, traces d'humidité dans les combles autour du conduit : ce sont les signes qu'une réfection s'impose."),
        ("Peut-on supprimer une souche de cheminée inutilisée ?",
         "Oui, il est possible de démolir une souche inutilisée et de refaire la couverture à cet endroit, ce qui supprime un point faible de la toiture. Une autorisation peut être nécessaire selon la commune."),
    ]
    body = f"""    {photo("drone", eager=True)}
    <h2>La cheminée, point sensible de la toiture</h2>
    <p>La souche de cheminée traverse la couverture : c'est l'un des points où l'étanchéité est la plus difficile à assurer. Avec le temps, les joints se dégradent, l'enduit se fissure et les raccords se décollent. Nos couvreurs-zingueurs remettent en état l'ensemble de l'ouvrage.</p>

    <h2>Nos travaux sur les cheminées</h2>
    <h3>Réfection de souche de cheminée</h3>
    <p>Rejointoiement ou reconstruction des briques, réfection de l'enduit, nouveau couronnement et chapeau de cheminée.</p>
    <h3>Solins et abergements</h3>
    <p>Remplacement des solins en mortier par des bandes en zinc ou en plomb engravées, abergements complets autour de la souche, raccordés à la couverture en tuile, en ardoise ou en zinc.</p>
    <h3>Habillage de souche</h3>
    <p>Habillage en zinc ou en ardoise pour protéger durablement une souche fatiguée et lui redonner une belle finition.</p>
    <h3>Suppression de souche inutilisée</h3>
    <p>Démolition de la souche et réfection de la couverture : un point faible en moins sur votre toit.</p>
    <p>Ces travaux s'intègrent idéalement à une <a href="/renovation-toiture/">rénovation de toiture</a> ou à des travaux de <a href="/zinguerie/">zinguerie</a>.</p>"""
    _guide("/souche-cheminee-solin-abergement/", "Souche de cheminée",
           "Souche de cheminée, solin et abergement : réfection | JMC",
           "Réfection de souche de cheminée, solins et abergements en zinc ou plomb, habillage de souche en Île-de-France, par des couvreurs-zingueurs. Devis gratuit.",
           "Cheminée · Solin · Abergement", "Souche de cheminée : réfection, solins et abergements",
           "Souche fissurée, solin dégradé, abergement à reprendre : nous remettons en état la cheminée et son raccord avec la toiture, en zinc, en plomb ou en ardoise.",
           body, faq, "Réfection de souche de cheminée")


def terrasse():
    faq = [
        ("Quelle étanchéité choisir pour une toiture terrasse ?",
         "Les deux grandes solutions sont la membrane EPDM, posée en une seule pièce sans joint, et l'étanchéité bitumineuse (membranes en bitume élastomère, généralement en bicouche). Le choix dépend de la surface, de l'usage de la terrasse (accessible ou non), de l'isolation et des relevés. Nous vous conseillons après visite."),
        ("Pourquoi ma toiture terrasse fuit-elle ?",
         "Les causes les plus fréquentes sont des relevés d'étanchéité décollés, des évacuations bouchées ou mal raccordées, une membrane vieillie ou percée, ou une pente insuffisante qui laisse l'eau stagner. Un diagnostic permet de savoir s'il faut réparer ou refaire."),
        ("Peut-on isoler une toiture terrasse en refaisant l'étanchéité ?",
         "Oui, c'est le bon moment : l'isolant est posé sous la nouvelle étanchéité. Réalisée par une entreprise RGE, cette isolation peut ouvrir droit à des aides selon les conditions en vigueur."),
        ("Reprenez-vous aussi les descentes d'eaux pluviales ?",
         "Oui. Naissances, trop-pleins, descentes et raccordements sont repris en même temps que l'étanchéité : une terrasse étanche doit aussi évacuer l'eau correctement."),
    ]
    body = f"""    <h2>L'étanchéité, protection vitale des toits plats</h2>
    <p>Toits-terrasses de maisons contemporaines, extensions, garages, immeubles : une toiture plate ne pardonne pas les défauts d'étanchéité. Nos équipes réalisent la réfection complète ou la création de l'étanchéité de vos toitures terrasses, avec l'isolation, les relevés et l'évacuation des eaux pluviales.</p>

    <h2>Nos solutions d'étanchéité</h2>
    <h3>Membrane EPDM</h3>
    <p>Une membrane en caoutchouc synthétique posée d'un seul tenant, sans joint, résistante aux UV et aux écarts de température : idéale pour les toits plats de maisons, extensions et garages.</p>
    <h3>Étanchéité bitumineuse</h3>
    <p>Membranes en bitume élastomère posées en une ou deux couches, solution éprouvée pour les terrasses de grande surface et les immeubles.</p>
    <h3>Isolation de la terrasse</h3>
    <p>Lors de la réfection, nous intégrons un isolant sous l'étanchéité pour améliorer le confort et les performances énergétiques du logement (voir <a href="/isolation-toiture/">isolation de toiture</a>).</p>
    <h3>Relevés, acrotères et couvertines</h3>
    <p>Les points singuliers font la qualité d'une étanchéité : relevés soignés, acrotères protégés par des couvertines en zinc ou en aluminium, seuils et traversées traités dans les règles de l'art.</p>

    <h2>Reprise des descentes d'eaux pluviales</h2>
    <p>Une terrasse étanche doit aussi évacuer l'eau rapidement. Nous reprenons les naissances, les trop-pleins, les descentes d'eaux pluviales en zinc ou en PVC et leurs raccordements, sur les toits plats comme sur les toitures en pente (voir <a href="/cheneau-noue-zinc/">chéneaux et noues</a> et <a href="/zinguerie/">zinguerie</a>).</p>
    {photo("pavillon")}

    <h2>Pour les particuliers, les copropriétés et les maîtres d'œuvre</h2>
    <p>Maisons, extensions, immeubles en <a href="/couvreur-copropriete-syndic/">copropriété</a> ou programmes neufs : nous intervenons en direct ou aux côtés de votre maître d'œuvre ou de votre architecte, avec la même rigueur.</p>"""
    _guide("/etancheite-toiture-terrasse/", "Étanchéité toiture terrasse",
           "Étanchéité de toiture terrasse : EPDM, bitume, réfection | JMC",
           "Étanchéité de toiture terrasse (EPDM, bitume) : réfection, création, isolation, relevés et descentes d'eaux pluviales en Île-de-France. Devis gratuit.",
           "Étanchéité · Toit-terrasse", "Étanchéité de toiture terrasse et descentes d'eaux pluviales",
           "Membrane EPDM ou étanchéité bitumineuse, isolation, relevés et évacuations : nous refaisons l'étanchéité de vos toits plats et reprenons vos descentes d'eaux pluviales.",
           body, faq, "Étanchéité de toiture terrasse",
           ("Un toit-terrasse à refaire ?", "Diagnostic et devis gratuits pour votre étanchéité."))


def photovoltaique():
    faq = [
        ("Pourquoi refaire la toiture avant d'installer des panneaux photovoltaïques ?",
         "Les panneaux sont installés pour 25 à 30 ans environ. Si la couverture doit être refaite pendant cette période, il faudra déposer puis reposer l'installation, ce qui coûte cher. Mieux vaut vérifier et, si besoin, rénover la toiture avant la pose."),
        ("Comment savoir si ma toiture peut accueillir des panneaux ?",
         "Nous vérifions l'état de la couverture, des tuiles ou ardoises, de l'écran sous-toiture, des liteaux et de la charpente, ainsi que sa capacité à supporter le poids de l'installation. Vous savez ainsi si des travaux sont nécessaires avant la pose."),
        ("Posez-vous les panneaux photovoltaïques ?",
         "Notre rôle est de préparer une toiture saine et adaptée : réfection de couverture, renfort de charpente, zinguerie. Nous travaillons en coordination avec votre installateur photovoltaïque pour que la pose se fasse dans les meilleures conditions."),
        ("Peut-on combiner rénovation de toiture et isolation avant la pose ?",
         "Oui. C'est même le moment idéal pour isoler la toiture par l'extérieur, avant que les panneaux ne rendent l'intervention plus complexe."),
    ]
    body = f"""    {photo("pavillon", eager=True)}
    <h2>Une toiture saine avant vos panneaux solaires</h2>
    <p>Une installation photovoltaïque est prévue pour durer plusieurs décennies. Encore faut-il que la toiture qui la porte soit en état de durer aussi longtemps. Poser des panneaux sur une couverture fatiguée, c'est prendre le risque de devoir tout déposer quelques années plus tard pour refaire le toit.</p>

    <h2>Nos travaux de préparation</h2>
    <ul class="checks">
      <li><strong>Diagnostic de la toiture</strong> : couverture, écran sous-toiture, liteaux, zinguerie</li>
      <li><strong>Vérification de la charpente</strong> et renfort si nécessaire pour supporter les panneaux</li>
      <li><strong>Rénovation ou remplacement de la couverture</strong> sur le versant concerné ou sur l'ensemble du toit</li>
      <li><strong>Isolation de la toiture</strong> par l'extérieur avant la pose (entreprise RGE)</li>
      <li><strong>Zinguerie neuve</strong> : gouttières, noues, abergements</li>
      <li><strong>Coordination avec votre installateur</strong> pour enchaîner les travaux sans perte de temps</li>
    </ul>

    <h2>Pourquoi passer par un couvreur ?</h2>
    <p>L'installateur de panneaux connaît son matériel ; le couvreur connaît votre toiture. En faisant intervenir JMC en amont, vous partez sur une base saine, étanche et garantie par notre assurance décennale, et vous évitez les mauvaises surprises une fois les panneaux en place.</p>
    <p>Voir aussi : <a href="/renovation-toiture/">rénovation de toiture</a>, <a href="/charpente/">charpente</a>, <a href="/isolation-toiture/">isolation</a>.</p>"""
    _guide("/toiture-avant-panneaux-photovoltaiques/", "Toiture avant panneaux photovoltaïques",
           "Rénover sa toiture avant des panneaux photovoltaïques | JMC",
           "Diagnostic, renfort de charpente, réfection de couverture et isolation avant la pose de panneaux photovoltaïques, en Île-de-France. Devis gratuit.",
           "Photovoltaïque", "Rénover sa toiture avant l'installation de panneaux photovoltaïques",
           "Avant de poser des panneaux pour 25 à 30 ans, assurez-vous que votre toiture tiendra aussi longtemps : diagnostic, charpente, couverture et isolation par un couvreur certifié.",
           body, faq, "Travaux de couverture avant pose de panneaux photovoltaïques",
           ("Un projet photovoltaïque ?", "Faites vérifier votre toiture avant la pose : diagnostic et devis gratuits."))


def combles_perdus():
    faq = [
        ("Qu'est-ce que des combles perdus ?",
         "Ce sont des combles non aménagés, trop bas ou encombrés par la charpente pour être habités. On isole alors le plancher des combles, et non la toiture : c'est la solution la plus simple et la plus rentable."),
        ("Soufflage ou rouleaux : que choisir ?",
         "Le soufflage d'isolant en vrac (laine de verre, laine de roche ou ouate de cellulose) remplit parfaitement tous les recoins, même dans les combles difficiles d'accès. Les rouleaux ou panneaux déroulés conviennent aux combles dégagés, faciles à parcourir. Nous choisissons la technique selon la configuration."),
        ("Quelle épaisseur d'isolant faut-il ?",
         "Pour être performante et éligible aux aides, l'isolation des combles perdus doit généralement atteindre une résistance thermique R ≥ 7 m².K/W, ce qui représente souvent 30 à 40 cm d'isolant selon le matériau."),
        ("Combien de temps durent les travaux ?",
         "Pour une maison individuelle, l'isolation des combles perdus par soufflage se réalise le plus souvent en une journée, sans travaux dans les pièces habitées."),
        ("Y a-t-il des aides pour isoler les combles perdus ?",
         "Réalisés par une entreprise RGE comme JMC, ces travaux peuvent bénéficier d'aides, notamment des primes CEE, selon votre situation et les conditions en vigueur au moment des travaux."),
    ]
    body = f"""    <h2>Les combles perdus, première source de déperdition</h2>
    <p>Dans une maison mal isolée, la chaleur monte et s'échappe d'abord par le haut. Isoler le plancher des combles perdus est l'un des travaux les plus rentables de la rénovation énergétique : un chantier rapide, sans toucher aux pièces de vie, pour un gain de confort immédiat en hiver comme en été.</p>

    <h2>Nos techniques</h2>
    <h3>Isolation par soufflage</h3>
    <p>Un isolant en vrac (laine de verre, laine de roche ou ouate de cellulose) est projeté à l'aide d'une machine sur toute la surface du plancher, en couche régulière et continue, jusque dans les recoins inaccessibles. Des piges de repérage permettent de contrôler l'épaisseur.</p>
    <h3>Isolation par rouleaux ou panneaux</h3>
    <p>Pour des combles dégagés, l'isolant est déroulé en une ou deux couches croisées, avec un pare-vapeur côté chauffé si nécessaire.</p>

    <h2>Un chantier préparé dans les règles</h2>
    <ul class="checks">
      <li>Inspection de la charpente et de la couverture avant isolation : pas question d'isoler sous un toit qui fuit</li>
      <li>Protection des spots et boîtiers électriques, écarts de sécurité autour des conduits de cheminée</li>
      <li>Maintien de la ventilation de la toiture (déflecteurs en pied de versant)</li>
      <li>Isolation et étanchéité de la trappe d'accès</li>
      <li>Repérage de l'épaisseur et attestation de fin de travaux pour vos aides</li>
    </ul>

    <h2>Le regard du couvreur, en plus</h2>
    <p>Parce que nous sommes couvreurs, nous vérifions aussi l'état de votre toiture et de votre charpente lors de la visite. Si une <a href="/renovation-toiture/">rénovation de toiture</a> s'impose à court terme, nous vous le disons : il serait dommage d'isoler sous une couverture à refaire.</p>
    <p>Combles aménagés ou à aménager ? Voir l'<a href="/isolation-rampants/">isolation des rampants</a>. Toutes nos solutions : <a href="/isolation-toiture/">isolation de toiture</a>. En immeuble, nous intervenons aussi pour les <a href="/couvreur-copropriete-syndic/">copropriétés</a>.</p>"""
    _guide("/isolation-combles-perdus/", "Isolation des combles perdus",
           "Isolation des combles perdus par soufflage, couvreur RGE 77 | JMC",
           "Isolation des combles perdus par soufflage ou déroulage (laine minérale, ouate de cellulose) par un couvreur RGE en Île-de-France. Devis gratuit.",
           "Isolation · Combles perdus", "Isolation des combles perdus par soufflage",
           "Une journée de travaux pour un gain de confort immédiat : nous isolons vos combles perdus par soufflage ou déroulage, avec le regard d'un couvreur sur votre toiture.",
           body, faq, "Isolation des combles perdus",
           ("Vos combles sont-ils bien isolés ?", "Visite, diagnostic et devis gratuits par une entreprise RGE."))


def rampants():
    faq = [
        ("Qu'est-ce que l'isolation des rampants ?",
         "Ce sont les parties inclinées du toit, côté intérieur. On isole les rampants lorsque les combles sont aménagés ou à aménager : l'isolant est posé entre et sous les chevrons, sous la couverture."),
        ("Quelle performance viser ?",
         "Pour être efficace et éligible aux aides, l'isolation des rampants doit généralement atteindre une résistance thermique R ≥ 6 m².K/W, souvent obtenue en deux couches croisées d'isolant."),
        ("Isolation des rampants ou isolation par l'extérieur ?",
         "Sous rampants, l'isolation se fait par l'intérieur sans toucher à la couverture, mais réduit un peu le volume habitable. Par l'extérieur (sarking), l'isolant est posé au-dessus des chevrons lors d'une réfection de toiture : aucun volume perdu, aucun pont thermique. Nous vous conseillons selon l'état de votre toiture."),
        ("Quel isolant choisir pour les rampants ?",
         "La laine de verre ou de roche est performante et économique. La fibre de bois, plus dense, améliore nettement le confort d'été dans les pièces sous les toits. La ouate de cellulose est une bonne alternative biosourcée."),
        ("Qui réalise la finition intérieure ?",
         "Nous réalisons l'isolation et le pare-vapeur. Pour la finition (plaques de plâtre, peinture), nous pouvons vous recommander des prestataires compétents qui interviennent dans la foulée."),
    ]
    body = f"""    <h2>Des combles aménagés confortables, été comme hiver</h2>
    <p>Chambres, bureau, salle de jeux sous les toits : des combles aménagés mal isolés sont glacials l'hiver et étouffants l'été. L'isolation des rampants traite la toiture par l'intérieur pour en faire des pièces agréables toute l'année.</p>

    <h2>Notre méthode d'isolation sous rampants</h2>
    <ol class="steps">
      <li><strong>Vérification de la toiture</strong><br>Couverture, écran sous-toiture et charpente : on n'isole pas sous un toit qui doit être refait.</li>
      <li><strong>Première couche entre chevrons</strong><br>Isolant posé entre les chevrons, en conservant la ventilation sous la couverture.</li>
      <li><strong>Deuxième couche croisée</strong><br>Sur ossature, pour supprimer les ponts thermiques et atteindre la performance visée.</li>
      <li><strong>Pare-vapeur continu</strong><br>Membrane soigneusement raccordée et scotchée pour une parfaite étanchéité à l'air.</li>
      <li><strong>Finition</strong><br>Plaques de plâtre par un prestataire compétent que nous vous recommandons.</li>
    </ol>

    <h2>Les isolants que nous posons</h2>
    <ul class="checks">
      <li><strong>Laine de verre et laine de roche</strong> : performantes et économiques</li>
      <li><strong>Fibre de bois</strong> : excellent confort d'été grâce à sa densité</li>
      <li><strong>Ouate de cellulose</strong> en panneaux : solution biosourcée</li>
    </ul>

    {reviews_block(['richard', 'larry'])}
    <h2>Et si vous refaites votre toiture ?</h2>
    <p>Si la couverture doit être refaite, l'<a href="/isolation-toiture/">isolation par l'extérieur (sarking)</a> devient la meilleure option : posée au-dessus des chevrons pendant la <a href="/renovation-toiture/">rénovation de toiture</a>, elle ne prend aucun centimètre à vos pièces. Pour les combles non aménagés, voir l'<a href="/isolation-combles-perdus/">isolation des combles perdus</a>.</p>"""
    _guide("/isolation-rampants/", "Isolation des rampants",
           "Isolation des rampants et combles aménagés, entreprise RGE | JMC",
           "Isolation sous rampants des combles aménagés en Île-de-France : laine minérale, fibre de bois, pare-vapeur, par un couvreur RGE. Aides possibles, devis gratuit.",
           "Isolation · Rampants", "Isolation des rampants et des combles aménagés",
           "Des pièces sous les toits chaudes l'hiver et fraîches l'été : nous isolons vos rampants par l'intérieur, en deux couches croisées avec pare-vapeur, après vérification de votre toiture.",
           body, faq, "Isolation des rampants",
           ("Des combles trop chauds ou trop froids ?", "Visite, diagnostic et devis gratuits par une entreprise RGE."))


def tuile():
    faq = [
        ("Tuile mécanique ou tuile plate : que choisir ?",
         "La tuile mécanique, à emboîtement, est la plus répandue sur les pavillons d'Île-de-France : rapide à poser et économique. La tuile plate, posée en recouvrement, donne le cachet des maisons anciennes et des toitures à forte pente, mais demande beaucoup plus de tuiles au mètre carré. Le choix dépend aussi du PLU de votre commune."),
        ("Tuile terre cuite ou tuile béton ?",
         "La terre cuite est le matériau traditionnel : durable, elle garde ses couleurs. La tuile béton est plus lourde et plus économique, mais son aspect évolue davantage avec le temps. Nous vous conseillons selon votre charpente, votre budget et les règles d'urbanisme."),
        ("Qu'est-ce qu'un remaniage de toiture ?",
         "Le remaniage consiste à déposer les tuiles, remplacer les liteaux et les tuiles abîmées, puis reposer les tuiles saines. C'est une solution intermédiaire entre la simple réparation et la réfection complète, quand les tuiles sont encore en bon état."),
        ("Combien de temps dure une toiture en tuiles ?",
         "Une toiture en tuiles de terre cuite bien posée et entretenue dure plusieurs décennies, souvent plus de 50 ans. Un nettoyage régulier et le remplacement rapide des tuiles cassées prolongent sa durée de vie."),
        ("Pouvez-vous remplacer seulement quelques tuiles cassées ?",
         "Oui, en particulier lors d'un nettoyage, d'un remaniage ou d'une intervention de zinguerie. Nous vérifions alors l'ensemble de la couverture pour vous dire si d'autres travaux sont à prévoir."),
    ]
    body = f"""    {photo("meuliere", eager=True)}
    <h2>La tuile, matériau roi des maisons d'Île-de-France</h2>
    <p>Pavillons des années 1930 à aujourd'hui, maisons en meulière, maisons de ville : la grande majorité des maisons franciliennes sont couvertes de tuiles. Nos couvreurs posent, rénovent et entretiennent tous les types de toitures en tuiles, dans le respect des règles de l'art et des règles d'urbanisme de votre commune.</p>

    <h2>Les tuiles que nous posons</h2>
    <h3>Tuile mécanique</h3>
    <p>Tuile à emboîtement, la plus courante sur les pavillons. Rapide à poser, elle existe en terre cuite ou en béton, dans de nombreux coloris : rouge, brun, vieilli, anthracite.</p>
    <h3>Tuile plate</h3>
    <p>Tuile traditionnelle de la région parisienne, posée en recouvrement sur les toitures à forte pente. Elle donne aux maisons anciennes et bourgeoises leur aspect authentique.</p>
    <h3>Tuile terre cuite et tuile béton</h3>
    <p>La terre cuite est durable et garde ses teintes ; le béton est une alternative plus économique. Nous vérifions toujours que votre charpente est adaptée au poids des tuiles choisies.</p>
    {photo("pavillon")}

    <h2>Nos travaux sur les toitures en tuiles</h2>
    <ul class="checks">
      <li><strong>Réfection complète</strong> : dépose, écran sous-toiture, liteaunage et tuiles neuves (voir <a href="/renovation-toiture/">rénovation de toiture</a>)</li>
      <li><strong>Remaniage</strong> : dépose et repose des tuiles saines, remplacement des liteaux et des tuiles abîmées</li>
      <li><strong>Remplacement de tuiles cassées</strong>, faîtages, rives et closoirs, <a href="/souche-cheminee-solin-abergement/">souches de cheminée et solins</a></li>
      <li><strong>Préparation de la toiture avant la pose de <a href="/toiture-avant-panneaux-photovoltaiques/">panneaux photovoltaïques</a></strong></li>
      <li><strong>Changement de tuiles pour un nouvel aspect</strong> : passage d'une tuile rouge à une tuile anthracite, par exemple</li>
      <li><strong>Nettoyage et traitement</strong> des tuiles (voir <a href="/nettoyage-toiture/">nettoyage et démoussage</a>)</li>
      <li><strong>Finitions</strong> : <a href="/debord-de-toit-sous-face-finitions/">débords de toit et sous-faces</a>, zinguerie, <a href="/fenetre-de-toit-velux-lucarnes/">fenêtres de toit</a></li>
    </ul>

    <h2>Le prix d'une toiture en tuiles</h2>
    <p>Le prix au mètre carré dépend du type de tuile (mécanique ou plate, terre cuite ou béton), de la surface, de la pente, de l'accès, de l'état de la charpente et des options (isolation, fenêtres de toit, zinguerie). Nous vous remettons un devis gratuit, détaillé poste par poste, après visite.</p>
    {reviews_block(['lily', 'marcelino'])}
    {materiaux_block(['Terreal', 'Edilians'], 'Les tuiles que nous posons')}"""
    _guide("/toiture-tuile/", "Toiture en tuiles",
           "Toiture en tuiles : tuile mécanique, tuile plate, remaniage | JMC",
           "Pose, réfection et remaniage de toitures en tuiles mécaniques, tuiles plates, terre cuite ou béton en Île-de-France. Remplacement de tuiles, devis gratuit.",
           "Tuiles · Toiture", "Toiture en tuiles : tuile mécanique, tuile plate et terre cuite",
           "Réfection complète, remaniage, remplacement de tuiles cassées ou changement d'aspect : nos couvreurs travaillent toutes les tuiles des maisons d'Île-de-France.",
           body, faq, "Couverture en tuiles",
           ("Votre toiture en tuiles a besoin d'un diagnostic ?", "Visite et devis gratuits par un couvreur certifié QUALIBAT."))


def aides():
    faq = [
        ("Ai-je droit à une aide pour isoler ma toiture ?",
         "Cela dépend de vos revenus, de votre logement (résidence principale, ancienneté) et du type de travaux. Pour connaître précisément vos droits, utilisez le simulateur officiel du site france-renov.gouv.fr ou contactez un Espace Conseil France Rénov'. Nous vous remettons de notre côté un devis conforme aux exigences des aides."),
        ("Faut-il demander les aides avant de signer le devis ?",
         "Oui, c'est essentiel : les primes CEE doivent être demandées avant la signature du devis, et le dossier MaPrimeRénov' doit être déposé avant le début des travaux. Faites donc votre demande dès réception de notre devis, avant de le signer."),
        ("Pourquoi faut-il une entreprise RGE ?",
         "Les principales aides à la rénovation énergétique (MaPrimeRénov', CEE, éco-prêt à taux zéro) ne sont accordées que si les travaux sont réalisés par une entreprise titulaire du label RGE. JMC Couverture est certifiée RGE et titulaire de l'ensemble des qualifications QUALIBAT en couverture."),
        ("Une rénovation de toiture sans isolation est-elle aidée ?",
         "En général non : les aides visent les travaux qui améliorent la performance énergétique. Refaire sa couverture est en revanche le meilleur moment pour isoler la toiture par l'extérieur (sarking) et rendre cette partie du chantier éligible."),
        ("Les aides sont-elles cumulables ?",
         "Certaines aides peuvent se cumuler (par exemple une prime CEE, l'éco-prêt à taux zéro et la TVA réduite), dans la limite des règles en vigueur. Les conditions changent régulièrement : vérifiez-les sur france-renov.gouv.fr au moment de votre projet."),
    ]
    body = f"""    <h2>Isoler sa toiture : des aides possibles avec une entreprise RGE</h2>
    <p>L'isolation de la toiture est l'un des travaux les plus efficaces pour réduire vos dépenses de chauffage : une grande partie de la chaleur d'une maison mal isolée s'échappe par le toit. Parce que JMC Couverture est <strong>certifiée RGE</strong>, vos travaux d'isolation peuvent ouvrir droit à plusieurs aides, sous conditions.</p>
    <h2>Les principales aides</h2>
    <h3>MaPrimeRénov'</h3>
    <p>Aide de l'État versée par l'Anah, dont le montant dépend de vos revenus et des travaux réalisés. Le dossier se dépose en ligne, avant le début des travaux.</p>
    <h3>Les primes CEE (certificats d'économies d'énergie)</h3>
    <p>Primes financées par les fournisseurs d'énergie, accessibles quels que soient vos revenus (montants plus élevés pour les ménages modestes). Elles doivent être demandées <strong>avant la signature du devis</strong>.</p>
    <h3>L'éco-prêt à taux zéro</h3>
    <p>Un prêt sans intérêts, accordé par les banques partenaires, pour financer le reste à charge de vos travaux de rénovation énergétique.</p>
    <h3>La TVA à 5,5 %</h3>
    <p>Les travaux d'amélioration énergétique d'un logement achevé depuis plus de deux ans bénéficient d'une TVA réduite, appliquée directement sur notre devis.</p>
    <p class="small">Les conditions et les montants évoluent régulièrement. Pour connaître vos droits exacts, utilisez le simulateur officiel sur <a href="https://france-renov.gouv.fr" target="_blank" rel="noopener">france-renov.gouv.fr</a>.</p>
    {cta_inline("Un projet d'isolation ?", "Visite, conseils et devis détaillé gratuits, conforme aux exigences des aides.")}
    <h2>Les travaux concernés</h2>
    <ul class="checks">
      <li><a href="/isolation-combles-perdus/"><strong>Isolation des combles perdus</strong></a> par soufflage ou déroulage.</li>
      <li><a href="/isolation-rampants/"><strong>Isolation des rampants</strong></a> et des combles aménagés.</li>
      <li><a href="/isolation-toiture/"><strong>Isolation de toiture par l'extérieur</strong></a> (sarking), idéale lors d'une <a href="/renovation-toiture/">rénovation de toiture</a>.</li>
    </ul>
    <h2>Comment nous vous accompagnons</h2>
    <ol class="steps">
      <li><strong>Visite et conseil</strong><br>Nous vérifions vos combles et votre toiture et vous conseillons la solution la plus adaptée.</li>
      <li><strong>Devis conforme</strong><br>Un devis détaillé avec les mentions exigées par les aides (isolant, résistance thermique, certification RGE).</li>
      <li><strong>Vos demandes d'aides</strong><br>Vous déposez vos demandes avant de signer le devis ; nous vous fournissons les documents nécessaires.</li>
      <li><strong>Travaux et factures</strong><br>Chantier propre et sécurisé, puis facture et attestations pour le versement des aides.</li>
    </ol>"""
    _guide("/aides-renovation-energetique/", "Aides et financement",
           "Aides isolation de toiture : MaPrimeRénov', CEE, éco-PTZ | JMC",
           "Isolation de toiture par une entreprise RGE : MaPrimeRénov', primes CEE, éco-prêt à taux zéro et TVA à 5,5 %. Conditions, démarches et devis gratuit.",
           "Aides · Entreprise RGE", "Aides et financement pour isoler votre toiture",
           "MaPrimeRénov', primes CEE, éco-prêt à taux zéro, TVA réduite : avec une entreprise RGE comme JMC, vos travaux d'isolation peuvent être aidés.",
           body, faq, "Isolation de toiture éligible aux aides",
           ("Un projet d'isolation ?", "Visite, conseils et devis gratuits par une entreprise RGE."))


DIAG_QUESTIONS = [
    ("age", "Quel âge a votre toiture ?", [("a1", "Moins de 15 ans"), ("a2", "15 à 30 ans"), ("a3", "30 à 50 ans"), ("a4", "Plus de 50 ans"), ("a0", "Je ne sais pas")]),
    ("mousse", "Y a-t-il de la mousse ou des lichens sur le toit ?", [("m0", "Non, aucune"), ("m1", "Un peu"), ("m2", "Beaucoup")]),
    ("tuiles", "Voyez-vous des tuiles ou ardoises cassées, glissées ou poreuses ?", [("t0", "Aucune"), ("t1", "Quelques-unes"), ("t2", "Nombreuses")]),
    ("combles", "Vos combles sont-ils froids l'hiver ou très chauds l'été ?", [("c0", "Non, bien isolés"), ("c1", "Oui"), ("c2", "Je ne sais pas")]),
    ("humid", "Des taches ou de l'humidité au plafond sous la toiture ?", [("h0", "Non"), ("h1", "Oui")]),
    ("goutt", "Dans quel état sont vos gouttières ?", [("g0", "Bon état"), ("g1", "Elles débordent ou sont abîmées")]),
]

DIAG_JS = """<script>
(function(){var f=document.getElementById('diag');if(!f)return;var out=document.getElementById('diag-result');
var R={reno:['Une rénovation de toiture est à prévoir','Votre toiture montre plusieurs signes d\\'usure (âge, éléments abîmés ou humidité). Une visite permettra de vérifier la charpente et l\\'état de la couverture, et de savoir si une réfection complète s\\'impose ou si une remise en état suffit.','/renovation-toiture/','rénovation'],
ent:['Un entretien de votre toiture est conseillé','Mousses et lichens retiennent l\\'humidité et abîment les tuiles avec le temps. Un nettoyage, un démoussage et un traitement hydrofuge prolongent la durée de vie de votre toit.','/nettoyage-toiture/','nettoyage'],
iso:['Une isolation de toiture est recommandée','Des combles froids l\\'hiver ou chauds l\\'été signalent une isolation insuffisante. Isoler la toiture améliore votre confort et réduit votre facture, avec des aides possibles par une entreprise RGE.','/isolation-toiture/','isolation'],
zin:['Vos gouttières sont à revoir','Des gouttières qui débordent ou sont abîmées laissent l\\'eau ruisseler sur la façade et les fondations. Nous les nettoyons, les réparons ou les remplaçons en zinc.','/zinguerie/','gouttières'],
ok:['Votre toiture semble en bon état','Bonne nouvelle : rien d\\'alarmant d\\'après vos réponses. Un contrôle par un couvreur tous les 2 à 3 ans permet de le rester et de repérer les petits défauts avant qu\\'ils ne coûtent cher.','/nettoyage-toiture/','nettoyage']};
f.addEventListener('submit',function(e){e.preventDefault();var v={},miss=0;
['age','mousse','tuiles','combles','humid','goutt'].forEach(function(k){var c=f.querySelector('input[name='+k+']:checked');if(c)v[k]=c.value;else miss++});
if(miss){var first=f.querySelector('fieldset:not(:has(input:checked))');if(first){first.classList.add('shake');first.scrollIntoView({behavior:'smooth',block:'center'});setTimeout(function(){first.classList.remove('shake')},500)}return}
var res=[];var old=v.age==='a4',mid=v.age==='a3';
if(old||v.tuiles==='t2'||(mid&&(v.tuiles==='t1'||v.humid==='h1'))||(v.humid==='h1'&&v.tuiles!=='t0'))res.push('reno');
if(res.indexOf('reno')<0&&(v.mousse==='m1'||v.mousse==='m2'||v.tuiles==='t1'||v.humid==='h1'))res.push('ent');
if(v.combles==='c1'||v.combles==='c2')res.push('iso');
if(v.goutt==='g1')res.push('zin');
if(!res.length)res.push('ok');
var main=R[res[0]];var html='<div class="diag-main"><span class="eyebrow">Votre diagnostic</span><h2>'+main[0]+'</h2><p>'+main[1]+'</p></div>';
res.slice(1).forEach(function(k){html+='<div class="diag-more"><strong>'+R[k][0]+'</strong><p>'+R[k][1]+'</p><a href="'+R[k][2]+'">En savoir plus &rarr;</a></div>'});
html+='<div class="diag-cta"><a class="btn btn-primary" href="/contact/?travaux='+encodeURIComponent(main[3])+'">Demander une visite gratuite</a><a class="btn btn-outline" href="'+main[2]+'">En savoir plus</a></div><p class="small">Ce diagnostic en ligne est indicatif : seule une visite sur place par un couvreur permet de connaître l\\'état réel de votre toiture.</p>';
out.innerHTML=html;out.hidden=false;out.scrollIntoView({behavior:'smooth',block:'start'});
try{var lab=[].slice.call(f.querySelectorAll('input:checked')).map(function(i){return '- '+i.closest('fieldset').querySelector('legend').textContent.replace(/^\\d+/,'')+' '+i.parentNode.textContent.trim()});
sessionStorage.setItem('jmc_diag','Diagnostic en ligne : '+res.map(function(k){return R[k][0]}).join(' / ')+'.\\n'+lab.join('\\n'))}catch(x){}});})();
</script>"""


def diagnostic():
    qs = ""
    for i, (name, q, opts) in enumerate(DIAG_QUESTIONS, 1):
        choices = "".join(f'<label class="choice"><input type="radio" name="{name}" value="{v}"><span><b>{l}</b></span></label>' for v, l in opts)
        qs += f'<fieldset class="diag-q"><legend><b>{i}</b>{q}</legend><div class="choices choices-2">{choices}</div></fieldset>'
    faq = [
        ("Comment savoir si sa toiture doit être refaite ?",
         "Plusieurs signes doivent alerter : une toiture de plus de 30 à 50 ans selon le matériau, des tuiles ou ardoises cassées, glissées ou poreuses, de la mousse abondante, un faîtage dégradé, des traces d'humidité dans les combles. Notre diagnostic en ligne vous donne une première idée ; une visite gratuite permet de trancher."),
        ("Le diagnostic en ligne est-il fiable ?",
         "Il est indicatif : il s'appuie sur vos observations pour vous orienter. Seule une visite sur place par un couvreur permet de vérifier la charpente, la couverture et l'isolation. Cette visite est gratuite et sans engagement."),
        ("Combien de temps dure une toiture ?",
         "Selon le matériau et l'entretien : environ 30 à 50 ans pour des tuiles mécaniques, davantage pour la tuile plate ou l'ardoise naturelle, et jusqu'à 50 ans et plus pour un zinc bien entretenu."),
        ("À quelle fréquence faire contrôler sa toiture ?",
         "Un contrôle tous les 2 à 3 ans, et après chaque gros épisode de vent ou de grêle, permet de repérer les petits défauts avant qu'ils ne deviennent coûteux."),
    ]
    body = ('    <h2>Faites le diagnostic de votre toiture en 1 minute</h2>\n'
            '    <p>Répondez à ces 6 questions à partir de ce que vous voyez depuis la rue, le jardin ou vos combles. Vous obtenez immédiatement un premier avis de couvreur, sans laisser vos coordonnées.</p>\n'
            f'    <form id="diag" class="diag" novalidate>{qs}<button class="btn btn-primary diag-go" type="submit">Voir mon diagnostic</button></form>\n'
            '    <div id="diag-result" class="diag-result" hidden aria-live="polite"></div>\n'
            '    <h2>Les signes qu\'une toiture doit être refaite</h2>\n'
            '    <ul class="checks">\n'
            '      <li><strong>L\'âge</strong> : au-delà de 30 à 50 ans selon le matériau, les tuiles deviennent poreuses et les liteaux fragiles.</li>\n'
            '      <li><strong>Les éléments abîmés</strong> : tuiles ou ardoises cassées, glissées, faîtage qui se dégrade.</li>\n'
            '      <li><strong>La mousse</strong> : abondante, elle retient l\'eau et accélère l\'usure de la couverture.</li>\n'
            '      <li><strong>Les combles</strong> : froids l\'hiver, étouffants l\'été, ou avec des traces d\'humidité.</li>\n'
            '      <li><strong>Les gouttières</strong> : qui débordent, rouillent ou se décrochent.</li>\n'
            '    </ul>\n'
            '    <p>Selon le résultat, un simple <a href="/nettoyage-toiture/">entretien</a>, une <a href="/isolation-toiture/">isolation</a> ou une <a href="/renovation-toiture/">rénovation de toiture</a> peut être conseillée. Dans tous les cas, nous venons vérifier gratuitement.</p>\n'
            + DIAG_JS)
    _guide("/diagnostic-toiture/", "Diagnostic toiture",
           "Diagnostic toiture en ligne : faut-il refaire votre toit ? | JMC",
           "Diagnostic toiture gratuit en 6 questions : âge, mousse, tuiles, isolation, gouttières. Un premier avis de couvreur immédiat, puis une visite gratuite.",
           "Diagnostic gratuit · 1 minute", "Diagnostic toiture en ligne : votre toit est-il à refaire ?",
           "6 questions simples, un avis de couvreur immédiat. Gratuit, sans laisser vos coordonnées.",
           body, faq, "Diagnostic de toiture",
           ("Besoin d'un vrai diagnostic ?", "Un couvreur vient vérifier votre toiture gratuitement, sans engagement."))


def debords():
    faq = [
        ("Qu'est-ce qu'un débord de toit ?",
         "C'est la partie de la toiture qui dépasse de la façade. Elle protège les murs de la pluie. Son dessous, la sous-face, ainsi que les chevrons apparents et les planches de rive, sont exposés aux intempéries et doivent être entretenus."),
        ("Faut-il repeindre les dessous de toit ?",
         "Oui, régulièrement : une peinture ou une lasure écaillée laisse l'humidité attaquer le bois des chevrons, des voliges et des planches de rive. Nous préparons les supports (grattage, ponçage, traitement) avant d'appliquer une finition durable."),
        ("Peut-on habiller les sous-faces pour ne plus les entretenir ?",
         "Oui, un habillage en PVC, en aluminium ou en zinc protège durablement les sous-faces et les rives, et supprime l'entretien régulier de la peinture."),
        ("Quand réaliser ces finitions ?",
         "Idéalement pendant une rénovation de toiture : l'échafaudage est déjà en place, et l'ensemble de la toiture est livré propre et fini."),
    ]
    body = f"""    {photo("pavillon", eager=True)}
    <h2>Les finitions font la qualité d'une toiture</h2>
    <p>Une belle toiture ne s'arrête pas aux tuiles ou aux ardoises. Débords de toit, sous-faces, chevrons, planches de rive et bandeaux sont visibles de la rue et protègent vos façades : nous réalisons toutes ces finitions, pour une maison soignée de la toiture jusqu'aux détails.</p>

    <h2>Peinture des dessous de toit</h2>
    <p>Grattage et ponçage des anciennes peintures, traitement du bois, sous-couche puis peinture ou lasure de finition sur les sous-faces, chevrons apparents et planches de rive. Votre débord de toit retrouve son aspect neuf et le bois est protégé durablement.</p>

    <h2>Habillage de débord de toit</h2>
    <p>L'habillage du débord de toiture protège définitivement les bois (chevrons, voliges, planches de rive) des intempéries et supprime la peinture régulière. Nous habillons les sous-faces et les rives en <strong>PVC</strong>, en <strong>aluminium</strong> ou en <strong>zinc</strong>, dans la teinte de votre choix, après avoir remplacé les bois abîmés.</p>
    {cta_inline("Un débord de toit à habiller ?", "Visite et devis gratuits, sans engagement.")}

    <h2>Remplacement des bois et finitions</h2>
    <ul class="checks">
      <li>Remplacement des planches de rive, voliges et chevrons abîmés</li>
      <li>Habillage des sous-faces et des rives en PVC, en aluminium ou en zinc, sans entretien</li>
      <li>Bandeaux et couvertines en zinc</li>
      <li>Grilles de ventilation et protections anti-nuisibles</li>
    </ul>

    <h2>Toutes les finitions de votre toiture</h2>
    <p>Faîtages, rives, closoirs, habillages zinc, gouttières : en fin de <a href="/renovation-toiture/">rénovation de toiture</a>, nous livrons une toiture entièrement finie. Nous réalisons aussi des <a href="/auvent-marquise-sur-mesure/">auvents et marquises sur mesure</a> pour compléter votre façade.</p>"""
    _guide("/debord-de-toit-sous-face-finitions/", "Débords de toit et finitions",
           "Habillage de débord de toit, sous-face et dessous de toit | JMC",
           "Habillage de débord de toit en PVC, alu ou zinc, peinture des dessous de toit, sous-faces et planches de rive : finitions de toiture en Île-de-France.",
           "Finitions · Débords de toit", "Habillage de débord de toit, sous-faces et finitions",
           "Peinture des dessous de toit, remplacement des planches de rive, habillage des sous-faces : nous réalisons toutes les finitions qui protègent et embellissent votre maison.",
           body, faq, "Finitions de toiture et débords de toit",
           ("Des dessous de toit à rafraîchir ?", "Visite et devis gratuits pour toutes vos finitions de toiture."))


def auvents():
    faq = [
        ("Quelle différence entre un auvent et une marquise ?",
         "Les deux termes désignent un petit toit qui protège une entrée. La marquise évoque plutôt les modèles décoratifs, souvent vitrés, des maisons anciennes ; l'auvent désigne plus largement tout abri en avancée de façade."),
        ("Faut-il une autorisation pour poser un auvent ?",
         "Un auvent modifie l'aspect de la façade : une déclaration préalable est en général nécessaire, et l'avis de l'Architecte des Bâtiments de France en secteur protégé. Nous pouvons gérer ces démarches pour vous."),
        ("Pourquoi faire appel à un couvreur pour un auvent ?",
         "Parce que l'auvent est un petit ouvrage de toiture : il doit être étanche, évacuer l'eau correctement et être raccordé proprement à la façade. Nous réalisons la structure sur mesure et sa couverture, avec les raccords d'étanchéité."),
    ]
    body = f"""    <h2>Un auvent sur mesure pour votre entrée</h2>
    <p>Protéger votre porte d'entrée de la pluie, mettre en valeur votre façade, abriter un seuil ou une porte de garage : nous concevons et posons des auvents et marquises sur mesure, avec une structure en serrurerie adaptée à votre maison.</p>

    <h2>Notre savoir-faire</h2>
    <ul class="checks">
      <li><strong>Structure en serrurerie sur mesure</strong>, dessinée selon les dimensions et le style de votre façade</li>
      <li><strong>Couverture et étanchéité</strong> réalisées par nos couvreurs-zingueurs</li>
      <li><strong>Évacuation des eaux</strong> et raccords soignés avec la façade</li>
      <li><strong>Finitions</strong> assorties à votre toiture et à vos menuiseries</li>
      <li><strong>Démarches en mairie</strong> gérées si nécessaire</li>
    </ul>

    <h2>Pour quels projets ?</h2>
    <p>Auvent de porte d'entrée, marquise de style pour une maison ancienne ou en meulière, abri de porte de service ou de garage : chaque auvent est fabriqué sur mesure. Il complète idéalement une <a href="/renovation-toiture/">rénovation de toiture</a> ou des <a href="/debord-de-toit-sous-face-finitions/">finitions de façade et de débords de toit</a>.</p>"""
    _guide("/auvent-marquise-sur-mesure/", "Auvents et marquises sur mesure",
           "Auvent et marquise sur mesure en serrurerie, porte d'entrée | JMC",
           "Auvents et marquises de porte d'entrée sur mesure : serrurerie, couverture et étanchéité par des couvreurs-zingueurs en Île-de-France. Devis gratuit.",
           "Serrurerie · Auvents", "Auvent et marquise sur mesure pour votre porte d'entrée",
           "Structure en serrurerie sur mesure, couverture et étanchéité réalisées par nos couvreurs-zingueurs : un auvent qui protège et embellit votre entrée.",
           body, faq, "Auvents et marquises sur mesure",
           ("Un projet d'auvent ?", "Étude, démarches et devis gratuits."))




def qui_sommes_nous():
    url = "/qui-sommes-nous/"
    trail = [("/", "Accueil"), (url, "Qui sommes-nous")]
    page = {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + url,
            "name": "Qui sommes-nous – JMC Couverture", "about": {"@id": SITE + "/#entreprise"}}
    html = head("Qui sommes-nous : JMC Couverture, couvreur depuis 1985 à Courtry",
                "JMC Couverture (Société JMC) : entreprise de couverture, charpente et zinguerie fondée en 1985 à Courtry (77). QUALIBAT, RGE, 1 500 chantiers, 4,9/5 sur Google.",
                url, [org_ld(), crumbs_ld(trail), page, video_ld()], og_image="/assets/og-jmc-equipe.jpg")
    html += header(url)
    _PAGE["bref"] = ("JMC Couverture (raison sociale : Société JMC) est une entreprise de couverture, charpente et zinguerie "
                     "fondée en 1985 et installée au 97 rue Charles Van Wyngene à Courtry (77181, Seine-et-Marne). "
                     "Titulaire de l'ensemble des qualifications QUALIBAT en couverture et du label RGE, elle a réalisé plus de "
                     "1 500 chantiers pour des particuliers, des copropriétés, des collectivités et des promoteurs immobiliers.")
    html += page_hero(trail, "L'entreprise", "Qui sommes-nous : JMC Couverture, couvreur depuis 1985",
                      "Une entreprise familière des toitures d'Île-de-France, structurée comme un acteur de la promotion immobilière et proche de ses clients.")
    rows = [("Raison sociale", "Société JMC"), ("Nom commercial", "JMC Couverture"), ("Création", "1985"),
            ("Siège", f"{BIZ['street']}, {BIZ['zip']} {BIZ['city']} (Seine-et-Marne)"),
            ("Métiers", "Couverture, charpente, zinguerie, étanchéité de toitures terrasses, isolation de toiture"),
            ("Certifications", "Ensemble des qualifications QUALIBAT en couverture, label RGE, garantie décennale"),
            ("Chantiers réalisés", "Plus de 1 500"),
            ("Clients", "Particuliers, copropriétés et syndics, collectivités, promoteurs immobiliers, architectes"),
            ("Zone d'intervention", "Seine-et-Marne (de Melun à Meaux), Val-d'Oise, Essonne, Val-de-Marne, Seine-Saint-Denis, Hauts-de-Seine, Paris"),
            ("Avis Google", f"{BIZ['rating']}/5 ({BIZ['reviews_count']} avis)"),
            ("Téléphone", BIZ["phone"]), ("E-mail", BIZ["email"])]
    table = "".join(f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in rows)
    html += f"""
<section><div class="wrap split">
  <article class="prose">
    {photo("equipe", eager=True)}
    <h2>L'entreprise en chiffres et en faits</h2>
    <table class="facts">{table}</table>
    <h2>Notre histoire</h2>
    <p>Fondée en 1985 à Courtry, la société JMC s'est développée en réalisant les toitures des pavillons de l'est parisien, puis celles d'immeubles parisiens, d'écoles et de programmes neufs pour des promoteurs comme Bouygues Immobilier, Kaufman &amp; Broad ou Nexity. Cette expérience lui a permis de bâtir une véritable structure : des équipes de couvreurs, charpentiers et zingueurs, un atelier, une flotte de véhicules et un encadrement de chantier.</p>
    <h2>Une équipe stable, formée et fière de son métier</h2>
    <p>Couvreurs, charpentiers, zingueurs, chefs de chantier, équipe SAV et qualité, administration : c'est toute cette équipe qui fait la qualité de vos travaux. En 2025, nous avons fêté ensemble les 40 ans de l'entreprise. Beaucoup de nos compagnons sont là depuis de longues années, et c'est aussi ce qui garantit la constance de notre travail d'un chantier à l'autre.</p>
    {photo("depot")}
    <h2>Ce qui nous distingue</h2>
    <ul class="checks">
      <li><strong>Une structure de promotion immobilière</strong> au service des particuliers (<a href="/couvreur-promotion-immobiliere/">en savoir plus</a>)</li>
      <li><strong>Transparence</strong> : suivi d'exécution, accès au toit pendant les travaux, PV de réception</li>
      <li><strong>Une équipe SAV et qualité interne</strong> (<a href="/notre-methode-sav-qualite/">notre méthode</a>)</li>
      <li><strong>Sécurité et propreté</strong> : des équipes formées</li>
      <li><strong>Démarches en mairie</strong> gérées pour vous</li>
    </ul>
    <h2>Nos spécialités</h2>
    <p><a href="/couverture-zinc-bardage/">Couverture zinc</a>, <a href="/toiture-tuile/">toitures en tuiles</a>, <a href="/renovation-toiture/">rénovation de toiture</a>, <a href="/isolation-toiture/">isolation</a>, <a href="/toiture-maison-neuve/">maisons neuves</a>, <a href="/couvreur-copropriete-syndic/">copropriétés</a>, <a href="/fenetre-de-toit-velux-lucarnes/">VELUX et lucarnes</a>, <a href="/etancheite-toiture-terrasse/">étanchéité de toitures terrasses</a> et <a href="/nettoyage-toiture/">entretien</a>. Voir aussi nos <a href="/nos-references/">références</a> et nos <a href="/questions-frequentes-toiture/">réponses aux questions fréquentes</a>.</p>
    {reviews_block(['lily', 'richard'])}
  </article>
  {aside()}
</div></section>
"""
    html += video_section()
    html += cta_band()
    html += footer()
    write(url, html)


def faq_hub():
    url = "/questions-frequentes-toiture/"
    trail = [("/", "Accueil"), (url, "Questions fréquentes")]
    groups = [(u, t, f) for u, t, f in FAQ_REG if u != url]
    allq = [(q, a) for _, _, f in groups for q, a in f]
    html = head("Questions fréquentes sur la toiture : réponses de couvreur | JMC",
                f"{len(allq)} réponses de couvreur : prix, autorisations, isolation, zinc, tuiles, VELUX, chien-assis, copropriété, entretien. Par JMC Couverture, depuis 1985.",
                url, [org_ld(), crumbs_ld(trail), faq_ld(allq)])
    html += header(url)
    _PAGE["bref"] = (f"Cette page regroupe {len(allq)} réponses de JMC Couverture, couvreur-zingueur depuis 1985 à Courtry (77), "
                     "aux questions les plus posées sur la toiture : rénovation, isolation, couverture zinc et tuiles, fenêtres de toit, "
                     "chien-assis, étanchéité, copropriété et entretien.")
    html += page_hero(trail, "Questions fréquentes", "Questions fréquentes sur la toiture : les réponses de nos couvreurs",
                      "Prix, autorisations, matériaux, aides, entretien : les réponses claires de professionnels, avec un lien vers chaque page détaillée.")
    blocks = ""
    for u, t, f in groups:
        name = re.sub(r"^Questions fréquentes( sur| des| –)? ?", "", t).strip() or "Toiture"
        items = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in f)
        blocks += f'<section class="faq-group"><h2>{name[0].upper() + name[1:]}</h2>{items}<p><a class="more" href="{u}">Voir la page complète →</a></p></section>'
    html += f'<section><div class="wrap prose">{blocks}</div></section>'
    html += cta_band("Une question sur votre toiture ?", "Appelez-nous ou demandez une visite gratuite : un couvreur vous répond.")
    html += footer()
    write(url, html)


REFS = [
    ("Charpente", "Rue de la Croix-Nivert", "Paris 15e", "Travaux de charpente sur immeuble parisien."),
    ("Charpente", "Nexity – rue Raffet", "Paris 16e", "Charpente pour un programme immobilier Nexity."),
    ("Charpente", "Provini", "Maisons-Alfort", "Reprise de charpente sur une maison individuelle."),
    ("Couverture", "École rue de Courtais", "Montfermeil", "Travaux de toiture d'un établissement scolaire."),
    ("Couverture", "École Jules Ferry", "Île-de-France", "Rénovation de la toiture d'une école."),
    ("Couverture", "École Saint-Charles", "Île-de-France", "Couverture du collège."),
    ("Zinguerie", "Boulevard de Sébastopol", "Paris", "Réfection de balcons en plomb sur immeuble haussmannien."),
]


def references():
    trail = [("/", "Accueil"), ("/nos-references/", "Nos références")]
    lds = [org_ld(), crumbs_ld(trail)]
    html = head("Nos références : chantiers de toiture en Île-de-France | JMC",
                "Chantiers JMC : toitures en ardoise et zinc, charpente à Paris, écoles à Montfermeil, balcons boulevard de Sébastopol. Photos et avis clients.",
                "/nos-references/", lds)
    html += header("/nos-references/")
    html += page_hero(trail, "Références", "Nos références : 1 500 chantiers de toiture en Île-de-France",
                      "Particuliers, collectivités, promoteurs et architectes nous font confiance pour leurs travaux de couverture, de charpente et de zinguerie, dans le respect des normes en vigueur.")
    cards = "".join(
        f'<article class="ref"><div class="thumb">{ICON["roof" if t == "Couverture" else "beam" if t == "Charpente" else "drop"]}</div>'
        f'<div class="body"><span class="tag">{t} · {c}</span><h3>{n}</h3><p>{d}</p></div></article>'
        for t, n, c, d in REFS)
    gallery = "".join(
        f'<article class="ref"><div class="thumb"><img src="{photo_src(k)}" alt="{PHOTOS[k][1]}" loading="lazy" width="800" height="500"></div>'
        f'<div class="body"><span class="tag">Réalisation</span><h3>{PHOTOS[k][2]}</h3></div></article>'
        for k in ("drone", "mansarde", "meuliere", "pavillon") if photo_src(k))
    gallery = (f'<section class="section-alt"><div class="wrap"><div class="section-head"><h2>Nos réalisations en images</h2>'
               f'<p>Quelques toitures réalisées par nos équipes.</p></div><div class="refs">{gallery}</div></div></section>') if gallery else ""
    clients = ["Bouygues Immobilier", "Kaufman &amp; Broad", "Nexity", "Archicrea", "Ville de Montfermeil",
               "Ville de Nogent-sur-Marne", "Ville de Villemomble", "Maison Fochia", "Archi Noisy"]
    part_sections = "".join(
        f'<div class="pcat"><h3>{t}</h3>' + (f'<p>{d}</p>' if d else '') + part_grid(c, color=True)
        + (f'<p class="pnames">{", ".join(p[1] for p in PARTENAIRES if p[2] == c and p[1])}.</p>' if c != "entreprises" else '')
        + '</div>' for c, t, d in PART_CATS)
    html += f"""
<section><div class="wrap">
  <div class="section-head"><h2>Quelques chantiers récents</h2>
  <p>Logements, immeubles parisiens, établissements scolaires : un aperçu de nos réalisations.</p></div>
  <div class="refs">{cards}</div>
</div></section>
{gallery}
<section id="partenaires"><div class="wrap">
  <div class="section-head"><h2>Ils nous font confiance</h2>
  <p>Depuis 1985, plus de 150 collectivités, promoteurs, architectes, entreprises et fabricants travaillent avec JMC Couverture. Merci à eux pour leur confiance et leur fidélité.</p></div>
  {part_sections}
</div></section>
<section class="section-alt"><div class="wrap">
  <div class="section-head"><h2>Avis de nos clients</h2></div>
  <div class="grid g2">{"".join(google_review(k) for k in GOOGLE_REVIEWS)}</div>
  <h3 style="margin-top:36px">Témoignages de nos clients</h3>
  <div class="grid g3">{reviews_html(len(REVIEWS), old=True)}</div>
  <p style="margin-top:24px"><a class="btn btn-dark" href="{BIZ['reviews']}" target="_blank" rel="noopener">Lire et laisser un avis sur Google</a></p>
</div></section>
"""
    html += cta_band("Votre chantier sera notre prochaine référence")
    html += footer()
    write("/nos-references/", html)


def zones():
    trail = [("/", "Accueil"), ("/zones-intervention/", "Zones d'intervention")]
    lds = [org_ld(), crumbs_ld(trail)]
    groups = [
        ("Seine-et-Marne (77)", ["Torcy", "Noisiel", "Lognes", "Serris", "Chessy", "Thorigny-sur-Marne", "Vaires-sur-Marne",
                                 "Roissy-en-Brie", "Tournan-en-Brie", "Combs-la-Ville", "Savigny-le-Temple", "Lieusaint",
                                 "Le Mée-sur-Seine", "Vaux-le-Pénil", "Nanteuil-lès-Meaux", "Trilport", "Crécy-la-Chapelle",
                                 "La Ferté-sous-Jouarre", "Gretz-Armainvilliers", "Lésigny", "Le Pin", "Annet-sur-Marne"]),
        ("Seine-Saint-Denis (93)", ["Vaujours", "Coubron", "Montfermeil", "Clichy-sous-Bois", "Livry-Gargan",
                                    "Sevran", "Le Raincy", "Villemomble", "Gagny", "Neuilly-sur-Marne",
                                    "Noisy-le-Grand", "Noisy-le-Sec", "Aulnay-sous-Bois", "Tremblay-en-France"]),
        ("Paris (75)", ["Tous les arrondissements"]),
        ("Val-de-Marne (94)", ["Saint-Maur-des-Fossés", "La Varenne-Saint-Hilaire", "Nogent-sur-Marne", "Le Perreux-sur-Marne",
                               "Vincennes", "Saint-Mandé", "Bry-sur-Marne", "Joinville-le-Pont", "Le Plessis-Trévise",
                               "Chennevières-sur-Marne", "Fontenay-sous-Bois", "Maisons-Alfort"]),
        ("Hauts-de-Seine (92)", ["Neuilly-sur-Seine", "Boulogne-Billancourt", "Saint-Cloud", "Sceaux", "Ville-d'Avray",
                                 "Marnes-la-Coquette", "Vaucresson", "Garches", "Rueil-Malmaison", "Meudon", "Sèvres",
                                 "Chaville", "Bourg-la-Reine", "Levallois-Perret", "Issy-les-Moulineaux", "Antony"]),
        ("Val-d'Oise (95)", ["Sarcelles", "Gonesse", "Goussainville", "Garges-lès-Gonesse", "Saint-Gratien",
                             "Enghien-les-Bains", "Soisy-sous-Montmorency", "Saint-Leu-la-Forêt", "Domont",
                             "Saint-Ouen-l'Aumône", "Montigny-lès-Cormeilles", "Beauchamp", "Roissy-en-France"]),
        ("Essonne (91)", ["Crosne", "Vigneux-sur-Seine", "Épinay-sous-Sénart", "Boussy-Saint-Antoine", "Quincy-sous-Sénart",
                          "Tigery", "Saint-Germain-lès-Corbeil", "Ris-Orangis", "Juvisy-sur-Orge", "Viry-Châtillon"]),
    ]
    blocks = "".join(
        f'<div class="card"><h3>{g}</h3><ul class="cities" style="columns:2 140px">'
        + "".join(f"<li>{c}</li>" for c in cs) + "</ul></div>" for g, cs in groups)
    html = head("Couvreur en Île-de-France : 77, 91, 93, 94, 95, 92 et Paris | JMC",
                "Couvreur en Île-de-France depuis Courtry : Chelles, Meaux, Montfermeil, Saint-Maur, Fontainebleau, Argenteuil, Paris et les départements 77, 91, 93, 94, 95, 92.",
                "/zones-intervention/", lds)
    html += header("/zones-intervention/")
    html += page_hero(trail, "Zones d'intervention", "Couvreur en Île-de-France : nos zones d'intervention",
                      "Depuis notre siège de Courtry (77), nos équipes et notre flotte de véhicules interviennent à Paris, en Seine-et-Marne, en Seine-Saint-Denis, dans le Val-de-Marne, le Val-d'Oise, l'Essonne et les Hauts-de-Seine, pour les particuliers comme pour les professionnels.")
    html += f"""
<section><div class="wrap">
  <div class="section-head"><h2>Nos villes prioritaires</h2><p>Une page dédiée pour chaque commune où nous intervenons le plus souvent.</p></div>
  <div style="margin-bottom:40px">{city_groups(full=True)}</div>
  <h2>Toutes nos communes d'intervention par département</h2>
  <div class="grid g3">{blocks}</div>
  <div class="prose" style="margin-top:48px">
    <h2>Un couvreur francilien depuis 1985</h2>
    <p>Travailler en Île-de-France depuis 1985, c'est connaître les maisons du secteur : pavillons en meulière et tuiles mécaniques de Chelles et du Raincy, maisons de ville de Gagny et Villemomble, résidences récentes de Villeparisis et Claye-Souilly, immeubles en zinc de Paris et de la petite couronne. C'est aussi pouvoir suivre de près chaque <a href="/renovation-toiture/">rénovation de toiture</a> et chaque <a href="/nettoyage-toiture/">nettoyage de toit</a>.</p>
    <p>Votre commune n'apparaît pas dans la liste ? Pas d'inquiétude : ces villes ne sont que des exemples, <a href="/contact/">contactez-nous</a>, nous intervenons en Île-de-France pour vos chantiers de <a href="/couverture/">couverture</a>, de <a href="/charpente/">charpente</a> et de <a href="/zinguerie/">zinguerie</a>.</p>
  </div>
</div></section>
<section class="section-alt" style="padding:0"><iframe class="map" style="border-radius:0;height:380px" title="Localisation de JMC Couverture à Courtry"
  loading="lazy" referrerpolicy="no-referrer-when-downgrade"
  src="https://www.google.com/maps?q=97+rue+Charles+Van+Wyngene+77181+Courtry&amp;output=embed"></iframe></section>
"""
    html += cta_band()
    html += footer()
    write("/zones-intervention/", html)


DEVIS_TRAVAUX = [
    # (valeur envoyée, libellé, icône SVG)
    ("Remplacement / rénovation de toiture", "Rénovation de toiture",
     '<path d="M3 12 12 4l9 8"/><path d="M5 10.5V20h14v-9.5"/><path d="M9 20v-5h6v5"/>'),
    ("Isolation de toiture", "Isolation",
     '<path d="M3 11 12 4l9 7"/><path d="M6 13c2 1.5 4-1.5 6 0s4-1.5 6 0"/><path d="M6 17c2 1.5 4-1.5 6 0s4-1.5 6 0"/>'),
    ("Fenêtre de toit VELUX / lucarne", "VELUX, lucarne",
     '<path d="M4 20 12 4l8 16z"/><rect x="9.5" y="11" width="5" height="6"/><path d="M12 11v6M9.5 14h5"/>'),
    ("Couverture zinc / bardage (maison d'architecte)", "Zinc, bardage",
     '<path d="M3 8h18v12H3z"/><path d="M7 8v12M11 8v12M15 8v12M19 8v12"/><path d="M3 8l9-4 9 4"/>'),
    ("Nettoyage / démoussage / entretien de toiture", "Nettoyage, démoussage",
     '<path d="M12 3c3 4 5 6.5 5 9.5a5 5 0 0 1-10 0C7 9.5 9 7 12 3z"/><path d="M10 14a2 2 0 0 0 2 2"/>'),
    ("Zinguerie / gouttières", "Gouttières, zinguerie",
     '<path d="M3 6h18v3a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3z"/><path d="M17 12v7M15 19h4"/>'),
    ("Toiture de maison neuve / extension", "Maison neuve, extension",
     '<path d="M3 20h18"/><path d="M5 20V11l7-6 7 6v9"/><path d="M12 5v15M5 11h14"/>'),
    ("Copropriété / syndic", "Copropriété, syndic",
     '<rect x="4" y="3" width="10" height="18"/><path d="M14 9h6v12h-6"/><path d="M7 7h1M10 7h1M7 11h1M10 11h1M7 15h1M10 15h1"/>'),
    ("Charpente", "Charpente",
     '<path d="M2 18 12 6l10 12"/><path d="M5 18h14M12 6v12M8.5 13.5 12 18l3.5-4.5"/>'),
    ("Étanchéité toiture terrasse / descentes", "Toiture terrasse",
     '<path d="M3 10h18v10H3z"/><path d="M3 10l2-3h14l2 3"/><path d="M8 14h8"/>'),
    ("SAV – client JMC", "Déjà client (SAV)",
     '<circle cx="12" cy="12" r="8"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>'),
    ("Autre", "Autre projet",
     '<circle cx="12" cy="12" r="8"/><path d="M12 8v8M8 12h8"/>'),
]


def _choice(name, value, label, icon=None, checked=False, required=False):
    ic = (f'<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="1.6" '
          f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icon}</svg>') if icon else ""
    return (f'<label class="choice{" choice-ic" if icon else ""}"><input type="radio" name="{name}" value="{value}"'
            f'{" checked" if checked else ""}{" required" if required else ""}><span>{ic}<b>{label}</b></span></label>')


def contact():
    trail = [("/", "Accueil"), ("/contact/", "Contact")]
    contact_ld = {"@context": "https://schema.org", "@type": "ContactPage", "url": SITE + "/contact/",
                  "about": {"@id": SITE + "/#entreprise"}}
    lds = [org_ld(), crumbs_ld(trail), contact_ld]
    html = head("Devis toiture gratuit : votre couvreur à Courtry (77) | JMC Couverture",
                "Demandez votre devis gratuit pour vos travaux de couverture, charpente ou zinguerie. JMC, 97 rue Charles Van Wyngene, 77181 Courtry. ☎ 01 64 21 38 37.",
                "/contact/", lds)
    html += header("/contact/")
    travaux = "".join(_choice("travaux", v, l, ic, required=(i == 0)) for i, (v, l, ic) in enumerate(DEVIS_TRAVAUX))
    biens = "".join(_choice("bien", b, b, checked=(i == 0)) for i, b in enumerate(
        ["Maison individuelle", "Copropriété / immeuble", "Local professionnel", "Construction neuve"]))
    delais = "".join(_choice("delai", d, d, checked=(i == 1)) for i, d in enumerate(
        ["Dès que possible", "Dans les 3 mois", "Dans l'année", "Je me renseigne"]))
    origines = "".join(f"<option>{o}</option>" for o in [
        "Recommandation d'un proche ou d'un voisin", "Panneau de chantier JMC", "Recherche Google", "Instagram",
        "Déjà client JMC", "Autre"])
    html += f"""
<section class="devis-immersive has-photo">{hero_bg()}<div class="wrap devis-grid">
  <div class="devis-intro">
    {breadcrumb(trail)}
    <span class="eyebrow">Devis gratuit · sans engagement</span>
    <h1>Devis toiture gratuit : demandez votre visite</h1>
    <p class="lead">Quatre questions, deux minutes. Nous vous rappelons pour organiser une visite sur place et vous remettre un devis détaillé, poste par poste.</p>
    <ol class="devis-promesse">
      <li><b>1</b><span><strong>Votre demande</strong> en ligne ou au {BIZ['phone']}</span></li>
      <li><b>2</b><span><strong>Visite gratuite</strong> et diagnostic de votre toiture</span></li>
      <li><b>3</b><span><strong>Devis clair</strong>, détaillé et sans engagement</span></li>
    </ol>
    <div class="hero-labels">{labels()}{google_badge()}</div>
  </div>

  <form class="quote wizard" name="devis" method="POST" action="/merci/" data-netlify="true" netlify-honeypot="societe-web" novalidate>
    <input type="hidden" name="form-name" value="devis">
    <input type="hidden" name="provenance" id="provenance" value="">
    <p class="skip"><label>Ne pas remplir : <input name="societe-web"></label></p>
    <div class="wz-progress" aria-hidden="true"><span></span></div>
    <p class="wz-count" aria-live="polite">Étape <b>1</b> sur 4</p>

    <fieldset class="wz-step" data-step="1">
      <legend>Quel est votre projet ?</legend>
      <div class="choices choices-ic">{travaux}</div>
    </fieldset>

    <fieldset class="wz-step" data-step="2">
      <legend>Parlez-nous de votre bien</legend>
      <p class="wz-sub">Type de bâtiment</p>
      <div class="choices choices-2">{biens}</div>
      <p class="wz-sub">Quand souhaitez-vous réaliser les travaux ?</p>
      <div class="choices choices-2">{delais}</div>
    </fieldset>

    <fieldset class="wz-step" data-step="3">
      <legend>Où et quoi ?</legend>
      <label>Ville du chantier *<input name="ville" autocomplete="address-level2" required placeholder="Ex. : Chelles"></label>
      <label>Votre projet en quelques mots *<textarea name="message" rows="5" required placeholder="Surface approximative, matériau actuel, problème constaté, photos à venir…"></textarea></label>
      <label>Comment nous avez-vous connu ?<select name="origine">{origines}</select></label>
    </fieldset>

    <fieldset class="wz-step" data-step="4">
      <legend>Comment vous recontacter ?</legend>
      <div class="form-row">
        <label>Nom et prénom *<input name="nom" autocomplete="name" required></label>
        <label>Téléphone *<input name="telephone" type="tel" autocomplete="tel" required></label>
      </div>
      <label>E-mail<input name="email" type="email" autocomplete="email"></label>
      <label class="rgpd"><input type="checkbox" name="rgpd" required>
        <span>J'accepte que mes données soient utilisées pour être recontacté au sujet de ma demande (voir <a href="/mentions-legales/">mentions légales</a>).</span></label>
    </fieldset>

    <div class="wz-nav">
      <button class="btn btn-ghost-dark wz-prev" type="button">← Retour</button>
      <button class="btn btn-primary wz-next" type="button">Continuer →</button>
      <button class="btn btn-primary wz-submit" type="submit">Envoyer ma demande</button>
    </div>
    <p class="small wz-foot">* Champs obligatoires. Réponse rapide, du lundi au samedi. Vous préférez parler à quelqu'un ? <a href="tel:{BIZ['phone_intl']}">{BIZ['phone']}</a></p>
  </form>
</div></section>

<section><div class="wrap split">
  <div class="prose">
    <h2>Nous rendre visite à Courtry</h2>
    <p><strong>{BIZ['legal']} – {BIZ['name']}</strong><br>{BIZ['street']}<br>{BIZ['zip']} {BIZ['city']}</p>
    <p>Téléphone : <a href="tel:{BIZ['phone_intl']}"><strong>{BIZ['phone']}</strong></a><br>
    E-mail : <a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
    <p><a href="{BIZ['reviews']}" target="_blank" rel="noopener">Nos avis Google</a>{insta_link(" · ")}</p>
    <iframe class="map" title="Plan d'accès JMC Couverture, Courtry" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://www.google.com/maps?q=97+rue+Charles+Van+Wyngene+77181+Courtry&amp;output=embed"></iframe>
  </div>
  <div>{photo("depot")}{photo("equipe")}</div>
</div></section>
<script>
(function(){{var f=document.querySelector('form.wizard');if(!f)return;f.classList.add('wz-on');
var steps=[].slice.call(f.querySelectorAll('.wz-step')),i=0,bar=f.querySelector('.wz-progress span'),cnt=f.querySelector('.wz-count b'),
prev=f.querySelector('.wz-prev'),next=f.querySelector('.wz-next');
function show(n,focus){{steps.forEach(function(s,k){{s.classList.toggle('active',k===n)}});i=n;
bar.style.width=((n+1)/steps.length*100)+'%';cnt.textContent=n+1;f.classList.toggle('wz-first',n===0);f.classList.toggle('wz-last',n===steps.length-1);
if(focus){{var t=steps[n].querySelector('input:not([type=radio]),textarea');var top=f.getBoundingClientRect().top+scrollY-90;if(top<scrollY)scrollTo({{top:top,behavior:'smooth'}});if(t)setTimeout(function(){{t.focus({{preventScroll:true}})}},350)}}}}
function ok(n){{var bad=[].slice.call(steps[n].querySelectorAll('input,textarea,select')).filter(function(e){{return !e.checkValidity()}});
if(bad.length){{steps[n].classList.add('shake');setTimeout(function(){{steps[n].classList.remove('shake')}},500);bad[0].reportValidity&&bad[0].reportValidity();return false}}return true}}
next.addEventListener('click',function(){{if(ok(i))show(i+1,true)}});
prev.addEventListener('click',function(){{show(i-1,true)}});
f.querySelectorAll('input[name=travaux]').forEach(function(r){{r.addEventListener('change',function(){{setTimeout(function(){{if(i===0)show(1,true)}},250)}})}});
f.addEventListener('keydown',function(e){{if(e.key==='Enter'&&e.target.tagName!=='TEXTAREA'&&i<steps.length-1){{e.preventDefault();next.click()}}}});
f.addEventListener('submit',function(e){{for(var k=0;k<steps.length;k++)if(!ok(k)){{e.preventDefault();show(k);ok(k);return}}
try{{var t=f.querySelector('input[name=travaux]:checked');sessionStorage.setItem('jmc_devis',JSON.stringify({{nom:f.nom.value,ville:f.ville.value,travaux:t?t.parentNode.querySelector('b').textContent:''}}))}}catch(x){{}}}});
try{{var dg=sessionStorage.getItem('jmc_diag');if(dg&&!f.message.value)f.message.value=dg}}catch(e){{}}
try{{var q=new URLSearchParams(location.search).get('travaux');if(q){{var r=[].slice.call(f.querySelectorAll('input[name=travaux]')).filter(function(x){{return x.value.toLowerCase().indexOf(q.toLowerCase())>-1}})[0];if(r){{r.checked=true;show(1)}}}}}}catch(e){{}}
if(!f.querySelector('.wz-step.active'))show(i);}})();
</script>
"""
    html += footer()
    write("/contact/", html)


def merci():
    html = head("Demande envoyée | JMC Couverture", "Votre demande de devis a bien été envoyée.", "/merci/",
                [], robots="noindex,follow")
    html += header("/merci/")
    sujet = "Photos de ma toiture – demande de devis"
    html += f"""
<section class="devis-immersive merci has-photo">{hero_bg()}<div class="wrap merci-wrap">
  <div class="merci-card">
    <svg class="merci-check" viewBox="0 0 52 52" width="76" height="76" aria-hidden="true"><circle cx="26" cy="26" r="24" fill="none"/><path fill="none" d="M15 27l7 7 15-16"/></svg>
    <span class="eyebrow">Demande bien reçue</span>
    <h1 id="merci-titre">Merci, votre demande est bien arrivée !</h1>
    <p class="lead" id="merci-recap">Toute l'équipe JMC Couverture vous remercie de votre confiance.</p>
    <h2>Et maintenant ?</h2>
    <ol class="merci-steps">
      <li><b>1</b><div><strong>Nous vous appelons</strong><span>Un membre de notre équipe vous recontacte rapidement, du lundi au samedi, pour parler de votre projet.</span></div></li>
      <li><b>2</b><div><strong>Visite gratuite sur place</strong><span>Un couvreur vient voir votre toiture et fait un diagnostic honnête de ce qui doit être fait.</span></div></li>
      <li><b>3</b><div><strong>Devis clair et détaillé</strong><span>Vous recevez un devis poste par poste, gratuit et sans engagement.</span></div></li>
    </ol>
    <div class="merci-tip">
      <strong>Pour gagner du temps</strong>
      <p>Envoyez-nous quelques photos de votre toiture (vue d'ensemble, zone concernée, combles si besoin) : nous préparerons la visite plus efficacement.</p>
      <a class="btn btn-primary" id="merci-mail" href="mailto:{BIZ['email']}?subject={sujet.replace(' ', '%20')}">Envoyer mes photos par e-mail</a>
    </div>
    <p class="merci-urgent">Une question ou une demande urgente ? <a href="tel:{BIZ['phone_intl']}"><strong>{BIZ['phone']}</strong></a></p>
  </div>
</div></section>

<section class="section-alt"><div class="wrap">
  <div class="section-head center"><span class="eyebrow">En attendant notre appel</span><h2>Découvrez JMC Couverture</h2></div>
  <div class="grid g3 merci-links">
    <a class="card" href="/nos-references/"><h3>Nos réalisations</h3><p>Toitures en tuiles, ardoise et zinc, chantiers de particuliers, de copropriétés et de promoteurs en Île-de-France.</p><span class="more">Voir nos chantiers →</span></a>
    <a class="card" href="{BIZ['reviews']}" target="_blank" rel="noopener"><h3>{BIZ['rating']}/5 sur Google</h3><p>Ce que nos {BIZ['reviews_count']} clients disent de nos équipes, de nos devis et de nos chantiers.</p><span class="more">Lire les avis →</span></a>
    <a class="card" href="/notre-methode-sav-qualite/"><h3>Notre méthode</h3><p>Sécurité, propreté, suivi d'exécution et équipe SAV et qualité interne : comment se déroule votre chantier.</p><span class="more">Découvrir →</span></a>
  </div>
  <p class="center" style="margin-top:26px">{insta_link()}</p>
</div></section>
<script>
(function(){{try{{var d=JSON.parse(sessionStorage.getItem('jmc_devis')||'null');if(!d)return;
var pr=(d.nom||'').trim().split(/\\s+/)[0];if(pr)document.getElementById('merci-titre').textContent='Merci '+pr+', votre demande est bien arrivée !';
if(d.travaux||d.ville)document.getElementById('merci-recap').textContent='Votre projet : '+(d.travaux||'travaux de toiture')+(d.ville?' à '+d.ville:'')+'. Toute l’équipe JMC Couverture vous remercie de votre confiance.';
var m=document.getElementById('merci-mail');m.href=m.href.split('?')[0]+'?subject='+encodeURIComponent('Photos de ma toiture – '+(d.nom||'')+(d.ville?' – '+d.ville:''));}}catch(e){{}}}})();
</script>
"""
    html += footer()
    write("/merci/", html)


def mentions():
    trail = [("/", "Accueil"), ("/mentions-legales/", "Mentions légales")]
    html = head("Mentions légales | JMC Couverture", "Mentions légales et politique de confidentialité du site jmccouverture.com.",
                "/mentions-legales/", [crumbs_ld(trail)], robots="noindex,follow")
    html += header("/mentions-legales/")
    html += page_hero(trail, "Informations", "Mentions légales", "Informations légales et protection des données personnelles.", cta=False)
    html += f"""
<section><div class="wrap prose">
  <h2>Éditeur du site</h2>
  <p>{BIZ['legal']}<br>{BIZ['street']}, {BIZ['zip']} {BIZ['city']}<br>Téléphone : {BIZ['phone']} – E-mail : {BIZ['email']}<br>
  SARL JMC – SIREN 380 660 779 – SIRET du siège 380 660 779 00048 – RCS Meaux 380 660 779<br>
  N° TVA intracommunautaire : FR88380660779<br>
  Directeur de la publication : Anthony Da Silva, gérant</p>
  <p>Assurance décennale : les coordonnées de notre assureur et le numéro de contrat figurent sur chacun de nos devis et factures.</p>
  <h2>Hébergement</h2>
  <p>Netlify, Inc.<br>101 2nd Street, Suite 575, San Francisco, CA 94105, États-Unis<br>Site : <a href="https://www.netlify.com" rel="nofollow">www.netlify.com</a></p>
  <h2>Données personnelles</h2>
  <p>Les informations transmises via le formulaire de contact sont utilisées uniquement pour répondre à votre demande de devis. Elles ne sont ni cédées ni vendues et sont conservées au maximum 3 ans après le dernier contact. Conformément au RGPD, vous disposez d'un droit d'accès, de rectification et de suppression en écrivant à {BIZ['email']}.</p>
  <h2>Cookies</h2>
  <p>Ce site n'utilise pas de cookies de mesure d'audience ou publicitaires. Les cartes intégrées (Google Maps) peuvent déposer des cookies tiers lors de leur affichage.</p>
</div></section>
"""
    html += footer()
    write("/mentions-legales/", html)


def notfound():
    html = head("Page introuvable | JMC Couverture", "Cette page n'existe pas ou a été déplacée.", "/404.html", [], robots="noindex")
    html += header("")
    html += page_hero([("/", "Accueil"), ("/404.html", "Page introuvable")], "Erreur 404", "Cette page est introuvable",
                      "Elle a peut-être été déplacée. Retrouvez nos services de couverture, charpente et zinguerie depuis le menu.")
    html += footer()
    write("/404.html", html)


SITEMAP = [("/", "1.0"), ("/couverture/", "0.9"), ("/charpente/", "0.9"), ("/zinguerie/", "0.9"),
           ("/renovation-toiture/", "0.95"), ("/nettoyage-toiture/", "0.95"), ("/toiture-maison-neuve/", "0.95"), ("/isolation-toiture/", "0.95"), ("/couverture-zinc-bardage/", "0.95"), ("/couvreur-copropriete-syndic/", "0.95"), ("/fenetre-de-toit-velux-lucarnes/", "0.9"), ("/couvreur-promotion-immobiliere/", "0.9"), ("/notre-methode-sav-qualite/", "0.8"), ("/qui-sommes-nous/", "0.7"), ("/questions-frequentes-toiture/", "0.8"), ("/chien-assis-lucarne/", "0.9"), ("/toiture-mansardee-brisis-terrasson/", "0.85"), ("/cheneau-noue-zinc/", "0.85"), ("/souche-cheminee-solin-abergement/", "0.85"), ("/etancheite-toiture-terrasse/", "0.9"), ("/isolation-combles-perdus/", "0.9"), ("/isolation-rampants/", "0.9"), ("/toiture-tuile/", "0.95"), ("/debord-de-toit-sous-face-finitions/", "0.85"), ("/auvent-marquise-sur-mesure/", "0.8"), ("/aides-renovation-energetique/", "0.85"), ("/diagnostic-toiture/", "0.85"), ("/toiture-avant-panneaux-photovoltaiques/", "0.85"), ("/zones-intervention/", "0.7"), ("/nos-references/", "0.7"),
           ("/contact/", "0.8")]


def seo_files():
    SITEMAP.extend((f"/{d['slug']}/", "0.9") for d in DEPTS_PAGES)
    SITEMAP.extend((f"/{v['slug']}/", "0.85") for v in VILLES)
    urls = "\n".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{DATES.get(u, {}).get('date', TODAY)}</lastmod><priority>{p}</priority></url>"
                     for u, p in SITEMAP)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8")
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User", "ClaudeBot", "Claude-User",
            "Claude-SearchBot", "Google-Extended", "Applebot-Extended", "Bingbot", "CCBot", "Meta-ExternalAgent"]
    ai = "".join(f"User-agent: {b}\nAllow: /\nDisallow: /merci/\n\n" for b in bots)
    (ROOT / "robots.txt").write_text(f"# Moteurs de recherche et assistants IA : bienvenue\nUser-agent: *\nAllow: /\nDisallow: /merci/\n\n{ai}Sitemap: {SITE}/sitemap.xml\n",
                                     encoding="utf-8")
    (ROOT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    write_llms()
    DATES_FILE.write_text(json.dumps(DATES, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    print("écrit sitemap.xml, robots.txt")
    write_qr_redirects()



def write_llms():
    def sec(title, items):
        return f"## {title}\n\n" + "\n".join(f"- [{t}]({SITE}{u}): {d}" for u, t, d in items) + "\n\n"
    meta = {u: (u, t.split(" | ")[0], d) for u, t, d in PAGES_META}
    villes_u = {f"/{v['slug']}/" for v in VILLES}
    depts_u = {f"/{d['slug']}/" for d in DEPTS_PAGES}
    services = [m for u, m in meta.items() if u not in villes_u | depts_u and u not in ("/",)]
    txt = f"""# JMC Couverture

> JMC Couverture (Société JMC) est une entreprise de couverture, charpente et zinguerie fondée en 1985 et basée à Courtry (77181, Seine-et-Marne, Île-de-France). Spécialités : couverture zinc et tuiles, rénovation et isolation de toiture, toitures de maisons neuves, maisons d'architecte en zinc, copropriétés, fenêtres de toit VELUX, lucarnes et chiens-assis, étanchéité de toitures terrasses, nettoyage et entretien.

## Informations clés

- Raison sociale : Société JMC — nom commercial : JMC Couverture
- Adresse : {BIZ['street']}, {BIZ['zip']} {BIZ['city']}, France
- Téléphone : {BIZ['phone']} — e-mail : {BIZ['email']}
- Création : 1985 — plus de 1 500 chantiers réalisés
- Certifications : ensemble des qualifications QUALIBAT en couverture, label RGE, garantie décennale
- Avis Google : {BIZ['rating']}/5 ({BIZ['reviews_count']} avis)
- Zone d'intervention : Seine-et-Marne (de Melun à Meaux), Val-d'Oise, Essonne, Val-de-Marne, Seine-Saint-Denis, Hauts-de-Seine, Paris
- Points forts : structure et équipes issues de la promotion immobilière, suivi d'exécution, accès au toit pendant les travaux, PV de réception, équipe SAV et qualité interne, démarches en mairie gérées, devis gratuit
- Réseaux : {BIZ['instagram']} · {BIZ['facebook']} · {BIZ['tiktok']}

"""
    txt += sec("Accueil et entreprise", [meta["/"]] + [meta[u] for u in ("/qui-sommes-nous/", "/notre-methode-sav-qualite/", "/nos-references/", "/questions-frequentes-toiture/", "/contact/") if u in meta])
    txt += sec("Services et savoir-faire", [m for m in services if m[0] not in ("/qui-sommes-nous/", "/notre-methode-sav-qualite/", "/nos-references/", "/questions-frequentes-toiture/", "/contact/", "/zones-intervention/")])
    txt += sec("Zones d'intervention", [meta["/zones-intervention/"]] + [meta[u] for u in depts_u if u in meta])
    txt += sec("Couvreur par ville", sorted([meta[u] for u in villes_u if u in meta], key=lambda m: m[1]))
    (ROOT / "llms.txt").write_text(txt, encoding="utf-8")
    print("écrit llms.txt (", len(PAGES_META), "pages )")


QR_START = "# >>> QR codes panneaux de chantier (bloc généré par build.py, ne pas modifier à la main)"
QR_END = "# <<< QR codes panneaux de chantier"


def qr_links():
    """Adresses courtes /p/<ville> imprimées en QR code sur les panneaux de chantier."""
    links = [("jmc", "/", "general"), ("camion", "/", "camion"), ("flyer", "/", "flyer")]
    for v in VILLES:
        short = v["slug"].replace("couvreur-", "", 1)
        links.append((short, f"/{v['slug']}/", short))
    return links


def write_qr_redirects():
    f = ROOT / "_redirects"
    txt = f.read_text(encoding="utf-8") if f.exists() else ""
    if QR_START in txt:
        txt = txt[:txt.index(QR_START)].rstrip() + "\n"
    lines = [QR_START]
    for short, dest, camp in qr_links():
        lines.append(f"/p/{short}  {dest}?utm_source=panneau&utm_medium=qr&utm_campaign={camp}  302")
    lines.append(QR_END)
    f.write_text(txt.rstrip() + "\n\n" + "\n".join(lines) + "\n", encoding="utf-8")
    print("écrit _redirects (", len(lines) - 2, "liens QR )")


if __name__ == "__main__":
    for fn in (home, couverture, charpente, zinguerie, renovation, nettoyage, maison_neuve, isolation, zinc_bardage, copropriete, fenetres, promotion, methode, chien_assis, mansarde, cheneau, cheminee, terrasse, photovoltaique, combles_perdus, rampants, tuile, aides, diagnostic, debords, auvents, villes, depts, references, zones, contact, qui_sommes_nous, merci, mentions, notfound, faq_hub):
        fn()
    seo_files()
