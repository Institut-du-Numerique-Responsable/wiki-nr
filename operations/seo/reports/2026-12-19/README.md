# Audit SEO, AEO et GEO : 19 décembre 2026

Contrôles publics en lecture seule, vers 22 h 30 CET, après la publication du lot `2026-12-19-categories`. Aucune modification de production. Les données figurent dans `public.json` et `verify.json`.

Cet audit établit l'explorabilité des pages. Il ne mesure ni l'indexation ni les citations par les moteurs d'IA : la Search Console et Bing Webmaster Tools n'ont pas été consultés.

## Résultat

| Langue | Articles | Catégories | URL du sitemap | Absentes du sitemap |
|---|---:|---:|---:|---:|
| Français | 244 | 10 | 254 | 0 |
| English | 83 | 9 | 92 | 0 |
| Español | 59 | 8 | 67 | 0 |
| Deutsch | 43 | 9 | 52 | 0 |
| Nederlands | 20 | 8 | 28 | 0 |

- **Sitemaps** : générés à 22 h 19 CET, ils listent les 449 articles et les 44 catégories. Cache HTTP d'une heure.
- **136 pages du lot contrôlées en HTML** (98 articles, 34 catégories, 4 pages d'accueil) : HTTP 200, URL canonique conforme, description présente et sans entité échappée, un seul H1, aucun noindex dans les métadonnées ni dans l'en-tête X-Robots-Tag, date du sitemap égale à la dernière révision.
- **Articles** : JSON-LD `Article` avec `dateModified` égale à la dernière révision, hreflang de la langue courante et `x-default`.
- **Accès des robots** : `Categorie:Concepten` répond HTTP 200 à six User-Agent (Googlebot, bingbot, OAI-SearchBot, ChatGPT-User, Claude-SearchBot, PerplexityBot). Le test ne vérifie pas les adresses IP réelles de ces opérateurs.
- **`verify.py`** : le contrôle passe pour les cinq langues, après correction (voir ci-dessous).

## Écarts

1. **`llms.txt` date de 4 h 23 CET.** Il omet les pages créées dans la journée : six fiches en français (Architecture Informatique Responsable, Dette d'intégration, Données ROT, Loi REEN, Maturité Numérique Responsable, Équation de Kaya), quatre en anglais, quatre en espagnol, quatre en allemand, cinq en néerlandais. Ses compteurs d'articles sont ceux de la veille. La tâche de 4 h 23 corrigera l'écart ; `wiki-generate-llms` le corrige sans attendre.
2. **Les hreflang des pages de catégorie ne sont pas réciproques.** Les catégories EN, ES, DE et NL renvoient vers la catégorie française, qui ne renvoie pas vers elles. Le lot `2026-12-19-categories-fr` ajoute les liens retour sur neuf pages.
3. **Les pages de catégorie n'ont ni hreflang de leur propre langue ni `x-default`.** Le hook SEO ne les ajoute que sur les articles. Les 34 catégories contrôlées sont concernées. La correction passe par le hook du serveur.
4. **Les pages de catégorie n'ont pas de JSON-LD.** Un type `CollectionPage` décrirait la liste aux moteurs. Priorité basse.
5. **`verify.py` exigeait des règles robots retirées le 18 décembre.** Il échouait sur `Disallow: /*?action=`. Il contrôle maintenant les règles en vigueur : `/api.php`, `/rest.php` et `action=raw`.
6. **Les pages d'accueil annoncent des compteurs périmés.** La page néerlandaise compte sept articles ; le wiki en a 20.

## Limites

Le contrôle HTML couvre les 136 pages du lot, pas les 493 pages indexables. Pas de mesure Core Web Vitals, pas d'audit des liens internes, pas de contrôle de réciprocité des hreflang des articles.
