# Contributing to Awesome AI Iran

1. Edit [`data/resources.json`](data/resources.json) to add or update a resource (HTTPS only, neutral factual description, no duplicate URLs).
2. In Persian copy, always write **«ایران روتر»** with a regular space.
3. Regenerate `README.md` and `site/resources.json`, then run tests:
   ```bash
   python3 scripts/build_and_validate.py
   python3 -m unittest discover -s tests -v
   ```
4. Prefer opening a PR or using the [Add Resource issue form](https://github.com/IranRouter/awesome-ai-iran/issues/new?template=add-resource.yml).
