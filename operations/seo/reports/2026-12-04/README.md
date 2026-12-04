# Audit SEO et accès des agents IA — 4 décembre 2026

Contrôles publics et lecture de la configuration sur `ovh-rise`, vers 23 h 34–23 h 39 CET. Aucune modification de production. Les données détaillées figurent dans `public.json`.

## Résultat

Le socle technique est opérationnel. La découverte des contenus récents par sitemap fonctionne, avec les délais des tâches planifiées. Les fichiers complémentaires `llms.txt` n'intègrent pas encore les ajouts du soir. Cet audit établit l'explorabilité ; il ne prouve ni l'indexation effective ni les citations dans les réponses des moteurs d'IA.

- 413 articles non redirigés inventoriés par l'API : FR 237, EN 69, ES 54, DE 38, NL 15. Aucun ne manque dans le sitemap de sa langue.
- 428 URL dans les sitemaps, catégories comprises : FR 247, EN 74, ES 54, DE 38, NL 15.
- Sitemaps générés à 23 h 17 CET. Cron à la minute 17 de chaque heure ; cache HTTP d'une heure.
- 46 articles modifiés aujourd'hui vérifiés en HTML : 42 FR, un par autre langue. Tous répondent HTTP 200, possèdent une canonique conforme, une description, un seul H1, un hreflang propre et un JSON-LD Article avec dateModified égale à la dernière révision. Aucun noindex constaté dans les métadonnées ou l'en-tête X-Robots-Tag.
- Le contrôle existant `operations/seo/verify.py` passe pour les cinq pages d'accueil, les robots.txt et les sitemaps.
- Le HTML contient directement le contenu et les métadonnées : aucune exécution JavaScript nécessaire pour ces contrôles.
- Robots.txt autorise les articles aux moteurs et agents IA, notamment OAI-SearchBot, ChatGPT-User, Claude-SearchBot et PerplexityBot. Il exclut les API et les variantes techniques.
- Requêtes de test sur Shadow AI avec six User-Agent : Googlebot, bingbot, OAI-SearchBot, ChatGPT-User, Claude-SearchBot, PerplexityBot. Toutes répondent HTTP 200. Cela ne vérifie pas les accès depuis les adresses IP réelles de ces opérateurs.

## Écarts et priorités

1. **Actualiser llms.txt après les publications importantes.** Les cinq fichiers servis datent du 4 décembre à 4 h 23 CET. Le fichier français omet 30 nouvelles fiches : notamment Calcul quantique et ses notions associées, Neurotechnologies, Human Augmentation, 6G, Agent sprawl, Prompt debt et Jihad butlérien. Le générateur existant `/usr/local/bin/wiki-generate-llms` tourne quotidiennement à 4 h 23 sous www-data2. La prochaine exécution doit récupérer les ajouts. Déclencher ce générateur en fin de lot éviterait l'attente sans augmenter la fréquence en permanence.
2. **Actualiser le sitemap après la dernière publication.** Le Guide des Achats Numériques Responsables a été modifié à 23 h 30 min 47 s, après la génération de 23 h 17. Son lastmod dans le sitemap reste ancien. La prochaine génération est prévue le 5 décembre à 0 h 17 CET ; un cache externe peut conserver la version précédente jusqu'à expiration. La page elle-même et son dateModified JSON-LD sont déjà à jour.
3. **Nettoyer les descriptions automatiques.** 27 des 46 descriptions contiennent littéralement `&nbsp;` après analyse HTML, signe d'entités doublement échappées dans la sortie. Corriger la conversion du texte avant échappement HTML améliorerait les extraits. Toutes les descriptions existent ; ce défaut ne bloque pas l'indexation.
4. **Mesurer la visibilité effective.** Aucun accès Search Console/Bing Webmaster Tools n'a été utilisé. L'audit ne valide ni la soumission des sitemaps, ni l'indexation de chaque article, ni les performances de recherche ou les citations IA. Consulter ces outils après réexploration des nouvelles pages.

## Journaux et limites

Sur les 12 000 dernières lignes du journal nginx, des User-Agent déclarent Googlebot, bingbot et OAI-SearchBot avec réponses 200/304 ou redirections 301. Les tests de cet audit sont inclus dans la fenêtre ; les identités des robots n'ont pas été authentifiées par vérification IP/DNS. Aucun journal brut contenant des adresses de visiteurs n'est enregistré dans le dépôt.

Le contrôle des métadonnées couvre les 46 articles modifiés aujourd'hui, et non les 413 articles. L'inventaire sitemap couvre les 413 articles. Pas de mesure Core Web Vitals, d'audit complet des liens internes ou de validation de réciprocité de tous les hreflang dans cette intervention.

Le générateur llms.txt présente l'API comme ressource, alors que robots.txt en exclut le crawl. Les articles HTML restent accessibles ; cela ne justifie pas d'ouvrir l'ensemble des endpoints techniques aux robots.

## Références officielles consultées

- Google : https://developers.google.com/search/docs/fundamentals/ai-optimization-guide — conserver les fondamentaux SEO, l'accessibilité du contenu et les liens internes ; pas de bénéfice garanti d'un fichier llms.txt.
- OpenAI : https://developers.openai.com/api/docs/bots — OAI-SearchBot concerne la recherche ; GPTBot concerne l'entraînement. Les autorisations sont indépendantes.

Ces mécanismes facilitent l'accès au contenu sans garantir son classement ou sa citation.

## Correction déployée après l'audit

À la demande de l'utilisateur, le correctif Description2 a été déployé le même soir avec sauvegarde protégée. Les 413 caches de rendu des articles ont été purgés ; sitemaps et llms.txt ont été régénérés vers 23 h 41 CET. Les tâches planifiées restent inchangées.

Le rapport `after.json` confirme : aucune absence des 413 articles dans les sitemaps ou llms.txt ; aucun `&nbsp;` littéral dans les 46 descriptions contrôlées ; aucune date de sitemap antérieure à la dernière révision pour ces 46 articles. Canonical, HTTP 200, H1, absence de noindex et dateModified JSON-LD restent valides. Les six tests de User-Agent répondent toujours HTTP 200.

Voir `../../2026-12-04-fix/README.md` pour le correctif, le test avant/après, la sauvegarde et l'actualisation après publication. Le patch local de Description2 devra être contrôlé lors des futures mises à jour de l'extension. Aucune mesure d'indexation effective ou de citation IA n'a été effectuée.
