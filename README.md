# TP3 - CI/CD FastAPI

## Fonctionnalité ajoutée
- Endpoint `GET /soustraction` dans `main.py` calculant la différence `a - b`.

## Tests unitaires et couverture de code
- Suite de tests avec `pytest` dans `test_main.py`.
- Mesure de couverture avec `pytest-cov` (couverture totale supérieure à 90 %) et export JUnit (`report.xml`) / Cobertura (`coverage.xml`).

## Qualité de code et pipeline CI
- Vérification statique avec `pylint` (note de 10/10).
- Pipeline configuré dans `.gitlab-ci.yml` avec les stages `code_quality` (`pylint`) et `test` (`run-test`, `calculate-coverage`).