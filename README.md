# actions-practice

A tiny app for learning GitHub Actions. It compares two row counts.

    python -m rowcheck 100 100

The pipeline is in `.github/workflows/pipeline.yml`:

    test  ->  build-wheel  ->  publish-image  ->  deploy-dev

Pull requests stop after `build-wheel`. Merges to `main` run all four jobs.
