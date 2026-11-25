# Day 1 — Data Cleaning Report

## 1. Route, source, provenance and fields

- **Route:** Practice exercise within the **AI Engineering** internship track, using the supplied fictional document-routing inventory. No specific project has been assigned, and no real project data was processed.
- **Raw source:** `Data/project_inventory_raw.csv` from the provided Day 1 exercise.
- **Submitted raw copy:** `Output/04_project_sample_raw.csv`.
- **Submitted cleaned dataset:** `Output/04_project_sample_clean.csv`.
- **Provenance/permission:** Fictional practice records supplied for the Day 1 learning exercise; no private or real project records were used.
- **Row unit:** One document inventory record.
- **Stable ID:** `filename` (verified unique across the 12 cleaned records).
- **Fields:** `filename` (document identifier), `type` (document category), `pages` (page count), `words` (word count) and `lines` (line count).

## 2. Counts and missing values before and after cleaning

| Metric | Raw | Cleaned |
|---|---:|---:|
| Rows | 14 | 12 |
| Exact duplicate rows | 2 | 0 |
| Missing `filename` | 0 | 0 |
| Missing `type` | 0 | 0 |
| Missing `pages` | 2 | 2 |
| Missing `words` | 0 | 0 |
| Missing `lines` | 0 | 0 |

After cleaning, the document types are evenly distributed: **Guide: 4**, **Invoice: 4**, and **Policy: 4**. The 12 cleaned filenames are unique.

## 3. Cleaning rules and before/after examples

**Rule 1 — Remove exact duplicate rows.** The `prepare()` function applies `drop_duplicates()` so identical records are not counted twice. For example, `invoice_01.pdf` appeared twice in the raw data with `type=invoice`, `pages=2`, `words=320` and `lines=32`; one identical row was removed, leaving one record for that filename. The same duplicate-removal rule eliminated a repeated `policy_02.pdf` row. The raw row count decreased from 14 to 12.

**Rule 2 — Standardize category labels and numeric types.** The function applies `.str.strip().str.title()` to `type`, making category values consistent. For example, `guide_02.pdf` changed from `GUIDE` to `Guide`, and `policy_03.pdf` changed from `POLICY ` to `Policy`. The function also converts `pages`, `words` and `lines` with `pd.to_numeric(errors='coerce').astype('Int64')` so numeric measurements use a nullable integer type. Missing numeric values are retained rather than invented. Finally, the cleaned rows are sorted by `filename` and their index is reset.

## 4. Retained blanks and limitations

The page counts for `policy_01.pdf` and `policy_04.pdf` are blank in the source and remain missing in the cleaned dataset. The records were kept because they have valid filenames and other measurements; no page counts were guessed. This dataset is fictional practice data and does not demonstrate that the same cleaning rules are suitable for an actual assigned project. The cleaning function removes *exact* duplicates; it does not independently resolve conflicting rows with the same filename. The cleaned-file uniqueness check passed for this sample.

## 5. Notebook run order and reproducibility

The executed notebooks, in order, are:

1. `Practice/01_python_basics.ipynb` — CSV reading, record processing and exception handling.
2. `Practice/02_numpy_operations.ipynb` — array operations, statistics, matrix multiplication and broadcasting.
3. `Practice/03_pandas_cleaning.ipynb` — data inspection, cleaning and CSV export.

In Task 4, `prepare(raw)` produced the cleaned table from `Data/project_inventory_raw.csv`. The notebook's `pd.testing.assert_frame_equal(clean, prepare(pd.read_csv(raw_path)))` check completed without an assertion error, confirming that rerunning from the raw source reproduced the same cleaned DataFrame. The `assert clean.filename.is_unique` check also passed. The raw file was copied to Output without modification, and the cleaned data was exported separately.

## 6. Future project data requirements (AI Engineering track)

- **Internship track:** AI Engineering.
- **Project assignment status:** No specific project has been assigned yet. The current work consists of the Day 1 Python Programming and Data Handling tasks.
- **Practice data used:** `Data/project_inventory_raw.csv`, a fictional inventory supplied with the internship learning materials.
- **Project source to seek:** Once a project is assigned, request a permitted, representative dataset from the internship team or another approved source, including the meaning of each row, a stable record identifier and the relevant measurement fields. The exact source is not yet known.
- **Cleaning rule to test before reuse:** Check whether the proposed record ID is unique. Investigate repeated IDs to distinguish exact duplicates from legitimate repeated events or conflicting records; also validate required fields and numeric measurements against the assigned project's rules.

No real project dataset was accessed or claimed in this Day 1 submission.
