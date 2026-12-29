# Original datasets

Run `python setup_data.py` from the repository root. The script uses Python’s standard library to extract the five CSVs into this directory. It checks each file against [SHA256SUMS](SHA256SUMS) and leaves any changed local copies untouched. Allow about 165 MiB of free space for the extracted files.

| CSV after extraction | Rows | Role in the project |
|---|---:|---|
| `Shared_wsj_headlines_2023.csv` | 146,462 | Wall Street Journal headlines, dates and company mentions |
| `ProjectB_sp500_daily_2023.csv` | 1,015,133 | Individual stock returns, prices and firm identifiers |
| `ProjectA_spx_index_daily_2023.csv` | 2,012 | S&P 500 benchmark |
| `Shared_ff_factors_daily_2023.csv` | 2,012 | Fama–French factors and risk-free rate |
| `Shared_ibes_consensus_2023.csv` | 459,508 | Supplementary analyst consensus data supplied with the project |

The notebook reads the first four files. The I/B/E/S file is included for completeness. The files use their original project names so that the notebook can read them from `../Data/` when launched in `notebooks/`. The year in the filenames denotes the end of the sample.
