# Writer — barrières des lanceurs historiques

Ces deux scripts constituent des refus temporaires, pas une implémentation Writer : ils retournent le code 78, sans appel réseau, Git ou fournisseur. Ils remplacent seulement les anciens `run_pipeline.py` et `writer_new_theme.py` lorsqu'ils sont installés explicitement, avec copie préalable de leur contenu et de leurs permissions pour restauration contrôlée.

Ils ne protègent pas les processus déjà chargés en mémoire, les autres scripts, ni les déclencheurs externes. Ne pas terminer ou reprendre les processus de `yos-writer-quarantine-20261111.scope`. L'ancienne génération n'est pas démontrée sûre ; ne pas retirer ces barrières avant un pipeline borné à un chapitre et une revue des coûts et des effets Git.

Test local sans fournisseur : `python3 -m unittest -v test_paused_entrypoints.py`.
