# Contributing to DataForge

Start with a small change and one reproducible example. Use synthetic CSV or SQLite data. Include the expected row count and any active filter.

## Check your changes

After following the [setup guide](README.md), run the following from the project root.

```sh
python -m compileall -q app.py
streamlit run app.py
```

Check the sample in Table Explorer before and after filtering. Confirm that profiling works with no provider key.

Open a pull request with the expected result, actual result, commands run and any checks you skipped. Remove private information from logs and screenshots. See [security reporting](SECURITY.md).
