# wanderlens

Independent open-source v0.1 prototype.

Schedules supplied candidate activities by traveller profile, daily time and activity budget. Preserves source links and flags unscheduled items. Does not fetch social media, validate accessibility, optimise geographical routes or verify current prices and hours.

## Run locally

Python 3.10+ recommended.

```sh
git clone https://github.com/divysrivastava-code/wanderlens.git
cd wanderlens
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Edit the bundled synthetic example, evaluate and download results. No paid AI API required for this prototype.

## Tests

```sh
python -m unittest discover -s tests -v
```

See [product roadmap](docs/roadmap.md) and [example](examples/sample.json). Contributions welcome. Use authorised data only. MIT license.
