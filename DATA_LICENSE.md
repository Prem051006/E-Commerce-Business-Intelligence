# Data attribution and license

This project's prepared CSV files in `data/cleaned/` are derived from the **Brazilian E-Commerce Public Dataset by Olist**.

- Source: [Olist dataset on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- Attribution: Brazilian E-Commerce Public Dataset by Olist
- Dataset license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- Changes: column names and selected text values standardized; date fields parsed; geolocation exact duplicates removed; item-level derived fields added. See `python/04_data_cleaning.py`.

The dataset license applies to the source data and its derivatives, including the prepared CSV files. It is separate from the MIT license for the project's original code. Review the current Kaggle dataset terms before redistribution or commercial use.
