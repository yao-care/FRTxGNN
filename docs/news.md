---
layout: default
title: Actualités santé
nav_order: 30
permalink: /news/
has_children: true
description: "Actualités santé collectées automatiquement sur les médicaments et les indications prédites de FRTxGNN"
---

# Actualités santé

<div class="key-takeaway">
Actualités santé collectées automatiquement sur les médicaments et les indications prédites de FRTxGNN. Chaque page renvoie au rapport du médicament et indique pourquoi l'article a été rattaché.
</div>

---

## Toutes les actualités

{% assign items = site.news | where_exp: "n", "n.layout != 'id_redirect'" | sort: 'title' %}
{% if items.size == 0 %}
Aucune actualité liée pour le moment.
{% else %}
{% for item in items %}- [{{ item.title }}]({{ item.url | relative_url }})
{% endfor %}
{% endif %}

---

<div class="disclaimer">
<strong>Avertissement</strong><br>
Les actualités de cette page sont collectées automatiquement et servent uniquement de référence pour la recherche ; elles ne constituent pas un avis médical.
</div>
