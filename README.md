# Script d'analyse de l'usage de la nouvelle orthographe dans Le Monde — Gallicagram

Ce projet analyse l'évolution de l'utilisation des mots rectifiés par la réforme orthographique de 1990 dans le corpus du journal Le Monde de [Gallicagram](https://shiny.ens-paris-saclay.fr/app/gallicagram).

L'étude a été publiée sur [La langue française](https://www.lalanguefrancaise.com/articles/etude-usage-reforme-orthographe-le-monde).

## Description

Le projet contient deux scripts Python qui utilisent l'API [pyllicagram](https://github.com/regicid/pyllicagram) pour interroger le corpus du journal Le Monde et analyser la fréquence d'utilisation des mots selon leur orthographe (traditionnelle ou rectifiée).

### `script.py`
Compare l'évolution temporelle (1979-2023) de la fréquence d'utilisation entre l'orthographe traditionnelle et l'orthographe rectifiée. Le script génère un graphique montrant l'évolution des deux courbes sur la même échelle.

### `query_rectified_words.py`
Interroge individuellement chaque mot rectifié pour obtenir sa fréquence totale (1989-2023) et génère un fichier CSV (`rectified_words_by_frequency.csv`) classant les mots par ordre de fréquence décroissante.

## Utilisation

### Prérequis

```bash
pip install pandas numpy pyllicagram matplotlib
```

### Exécution

**Pour comparer l'évolution des orthographes :**
```bash
python script.py
```

**Pour obtenir la liste des mots rectifiés classés par fréquence :**
```bash
python query_rectified_words.py
```

## Note

La liste de nouvelles graphies proposées par la réforme a été réalisée à partir de la liste des mots rectifiés du [Wiktionnaire](https://fr.wiktionary.org/wiki/Annexe:Rectifications_orthographiques_du_fran%C3%A7ais_en_1990#Liste_de_mots_rectifi%C3%A9s).

## Licence

Copyright (c) 2026 Nicolas Le Roux

Ce projet est sous licence [Creative Commons Attribution-NonCommercial 4.0 International](https://creativecommons.org/licenses/by-nc/4.0/) (CC-BY-NC-4.0).

Vous êtes libre de :
- **Partager** — copier et redistribuer le matériel dans n'importe quel format
- **Adapter** — remixer, transformer et créer à partir du matériel

Sous les conditions suivantes :
- **Attribution** — Vous devez créditer l'auteur, fournir un lien vers la licence et indiquer si des modifications ont été apportées
- **NonCommercial** — Vous ne pouvez pas utiliser le matériel à des fins commerciales

Voir le fichier [LICENSE](LICENSE) pour plus de détails.
