# AI Dev Helper

**Design better. Code smarter.**

An open-source preview for designers and developers. The development branch implements screenshot UX review, color contrast calculation, code review and documentation generation. AI integration and hosted deployment are not yet validated.

## Local setup

Requires Python 3.11 or newer.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

On Windows, activate with `.venv\\Scripts\\activate` instead. Color contrast works without an API key. For AI features, configure `GEMINI_API_KEY` as an environment variable or hosting secret. Optionally set `GEMINI_MODEL` to an available compatible model. Never commit keys.

## Tests

```sh
python -m unittest discover -s tests -v
python -m py_compile app.py contrast.py
```

## Privacy and limitations

AI features send submitted content to Google Gemini after user consent. Do not submit confidential material, personal data or credentials. AI feedback requires human review. Screenshot analysis and color contrast alone cannot certify accessibility compliance. Submitted code is not executed.

## Contributing

Open an issue with reproducible steps or a proposed improvement. Include tests where applicable.

## License

See the repository license file.
