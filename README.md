# Can financial news sentiment predict stock returns?

[Open the original notebook](notebooks/ProjectB_FINAL.ipynb) · [Browse the five datasets](Data/) · [Run the project](#run-the-project)

This group project at Queen Mary University of London tested whether companies with different news sentiment subsequently earned different returns. We linked *Wall Street Journal* headlines to S&P 500 constituents, compared sentiment models and backtested a monthly stock selection strategy from 2016 to 2023.

The notebook preserves the original code and all 138 saved outputs, including 38 figures and 12 HTML tables. The results below come directly from that run.

## From headlines to firms

The dataset contains 146,462 headline records. We normalised company names, compared character n-grams using TF-IDF and cosine similarity, and reviewed ambiguous matches. The resulting sample contained **34,746 distinct headlines** linked to **592 firms**. A headline could refer to multiple firms.

## What changed when we used FinBERT?

We trained on 28,928 distinct headlines through 2021 and tested on 5,818 from 2022–2023. Both approaches used logistic regression. The main difference was how each represented the text.

| Text representation | Accuracy | Macro F1 | Negative class recall |
|---|---:|---:|---:|
| TF-IDF and PCA | 73.01% | 0.47 | 0.05 |
| FinBERT embeddings | 72.07% | 0.54 | 0.20 |

FinBERT recovered more negative headlines despite slightly lower overall accuracy. TextBlob supplied the sentiment labels, so the scores measure agreement with a labelling rule. Human annotation would provide a separate test of sentiment quality.

![Accuracy, precision and recall by class for the two models](figures/sentiment-classification.png)

## Portfolio results

The final signal combined the TextBlob rank with the reversed FinBERT rank at equal weights. We used a trailing 30-day window, required at least three headlines, and ranked firms within sectors. The strategy bought the highest-ranked quintile (Q5) and sold short the lowest (Q1), weighting firms equally within each side.

The main **Part C** tables use daily returns. The Sharpe ratio uses excess returns, and alpha comes from a Fama–French three-factor regression.

| Q5 minus Q1 | Annualised gross return | Sharpe ratio | Annualised alpha | Alpha t-statistic | Maximum drawdown |
|---|---:|---:|---:|---:|---:|
| Full sample, 2016–2023 | 7.20% | 0.586 | 6.95% | 1.98 | −17.00% |
| In sample, 2016–2021 | 5.00% | 0.473 | 5.17% | 1.49 | −11.22% |
| Out of sample, 2022–2023 | 13.94% | 0.845 | 14.51% | 1.60 | −10.23% |

![Growth of one dollar across quintiles, the long-short strategy and the index over the full sample and in 2022–2023](figures/portfolio-returns.png)

The full-sample Sharpe ratio fell from 0.586 to 0.504 under the five-basis-point trading cost assumption. The two-year test period and the number of strategies explored limit the conclusions we can draw about future performance.

The final consolidated table in the notebook uses **monthly** returns and reports a 7.52% annualised return and a 0.614 Sharpe ratio. Part B also reports a simplified Sharpe ratio for comparing signals. Each set of figures should be read with its own calculation method.

## Run the project

To inspect the saved results, simply open the [notebook](notebooks/ProjectB_FINAL.ipynb). To rerun it, clone the repository or download and extract the repository ZIP. From the project root, run the following commands.

```bash
python setup_data.py
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter lab notebooks/ProjectB_FINAL.ipynb
```

On Windows PowerShell, activate the environment with `.\.venv\Scripts\Activate.ps1`. The extraction script uses the Python standard library and checks all five CSVs against [their original SHA-256 checksums](Data/SHA256SUMS). The notebook reads four CSVs. The I/B/E/S consensus file is supplementary.

Start with the imports cell after installing the dependencies. Skip the first cell, which contains the original system-wide installation command. Keep the notebook in `notebooks/` so that `../Data/` resolves correctly. The first uncached FinBERT run needs internet access to download [ProsusAI/finbert](https://huggingface.co/ProsusAI/finbert) and may take time on a CPU.

The saved notebook records Python 3.14.3. The [requirements file](requirements.txt) lists direct dependencies. The original package versions were not locked, so a new run may vary.

---

**Coursework** · ECOM217, Large Language Models and Textual Analysis in Finance · Queen Mary University of London
