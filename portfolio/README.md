# Publish a reviewed lab

The [portfolio](https://joeydunham.com/projects/#lab-index) reads `published.json` from the public main branch. It only displays reviewed entries that match the schema. Every link points to a lab folder in this repository. If the index cannot be loaded, the site keeps its bundled links. GitHub caches can delay updates.

1. Work on a local draft. Keep private material outside this public repository, including draft branches.
2. Include a README, a runnable test and a synthetic example. Run the lab and its tests and check its claims against the output. Review the entire diff for privacy, ownership and accuracy.
3. Add one object to the list only after review. Use a lowercase folder slug, a title of 4 to 60 characters, a sentence of 4 to 145 characters and the boolean `reviewed` set to true. Use plain English letters, numbers and simple punctuation. Do not include URLs, identifying data or new fields.
4. From the root run `python3 tools/check_portfolio.py` and `python3 -m unittest discover -s tools -v`. These checks validate structure. They cannot establish consent, privacy or truth.
5. Review the final diff and merge the approved change to main. Confirm the new link and summary on the portfolio. Case studies, articles and the résumé are edited separately.

To withdraw an entry, remove it from the list and check the live page after caches expire. For the original two bundled links, also update the static fallback on the website. Removing an entry does not erase a public Git history.
