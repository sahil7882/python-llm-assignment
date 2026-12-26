# Assignment submission: Sahil Vaghasiya

All the written answers, code and outputs are in
[Sahil_Vaghasiya_Assignment.docx](Sahil_Vaghasiya_Assignment.docx). My assumptions are on its first page.

## Assignment 1: Python and databases

| Question | Answer |
|---|---|
| 1. Books from an API into SQLite | [q1_books.py](assignment-1/q1_books.py) |
| 2. Average scores and bar chart | [scores_api.py](assignment-1/scores_api.py), [q2_scores.py](assignment-1/q2_scores.py) |
| 3. CSV import into SQLite | [q3_csv_to_db.py](assignment-1/q3_csv_to_db.py), [users.csv](assignment-1/users.csv) |
| 4. Most complex Python code | [from_tags.py](https://github.com/sahil7882/pdf-accessibility-review/blob/d1f1bbab8a34b77f70b7260634a3d5c4b88d7350/backend/src/pdf_accessibility_review/from_tags.py) |
| 5. Most complex database code | [store.py](https://github.com/sahil7882/pdf-accessibility-review/blob/d1f1bbab8a34b77f70b7260634a3d5c4b88d7350/backend/src/pdf_accessibility_review/server/store.py) |

### Run the code

You need Python 3.

```bash
cd assignment-1
pip install -r requirements.txt
python q1_books.py
python q3_csv_to_db.py
```

Question 2 needs two terminals, both in `assignment-1`. Start the small local API in the first:

```bash
python scores_api.py
```

Then run this in the second:

```bash
python q2_scores.py
```

![Bar chart of the average score per student](assignment-1/scores.png)

## Assignment 2: LLMs and vector databases

Self-rating, chatbot architecture and vector databases: see the
[document](Sahil_Vaghasiya_Assignment.docx).

## Assignment 3: A project I'm proud of

[PDF Accessibility Review](https://github.com/sahil7882/pdf-accessibility-review), a free tool that makes PDFs
work with screen readers. The document explains why it's hard.
