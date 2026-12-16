# Tell a line code from a partial match

**Public transit information** · [Watch the animated Workbench lesson](https://originchaindb.com/university/#3309) · [Market Store](https://originchaindb.com/university/animated/market-store/index.html#tell-a-line-code-from-a-partial-match)

**Did I just find the wrong train line?** A rider searches for line one. The digit also appears in line ten and on a platform sign. Three matches make a confusing answer.

Imagine a timetable with a separate pocket for the exact line code. Labels on the rest of the page can mention any number.

## Get the project

Use Python 3.12. The included sample is fictional. You can start with the offline preview without credentials.

```sh
git clone https://github.com/originchaindb/example-tell-a-line-code-from-a-partial-match.git
cd example-tell-a-line-code-from-a-partial-match
python3 -m venv .venv
source .venv/bin/activate
python run.py --check
```

On Windows activate the environment with `.venv\Scripts\Activate.ps1`. The preview uses SQLite in memory. For the actual OriginChainDB exercise, continue below.

## Sample data

The editable input is [sample.json](sample.json). Each row has a unique `id`.

| id | body | route |
| --- | --- | --- |
| A | line 1 | 1 |
| B | line 10 | 10 |
| C | platform 1 | 3 |

## Connect OriginChainDB

1. Create or choose a **development** database in [OriginChainDB](https://originchaindb.com/). Open **Connect** and copy its complete HTTPS database URL. Use a database access token that can create, insert into and read the sample table. Leave production data out of the exercise.
2. In a Bash or Zsh terminal, install the [Python SDK](https://github.com/originchaindb/originchaindb-python) and set the connection for this session. Paste the token at the hidden prompt. Keep it out of files and source control.

```sh
python -m pip install -r requirements.txt
export OC_URL='https://replace-with-the-database-address-from-Connect'
printf 'Database token > '
read -rs OC_TOKEN
echo
export OC_TOKEN
python run.py --live --load --check
```

3. The first load creates `unishop.signs` and inserts the sample. Rerun with `python run.py --live --check` to read it without loading again. If a load fails partway, inspect that table first and start the exercise in a fresh sandbox. The script never drops an existing table.
4. To follow along in Workbench instead, open SQL and run [workbench.sql](workbench.sql) one statement at a time. Skip CREATE and INSERT if the sample already exists.

## Read the results

### 1. Inspect the data

```sql
SELECT id, body
FROM unishop.signs
WHERE body LIKE '%1%'
ORDER BY id;
```

Search descriptions for the digit one. Every sign in our example contains it somewhere.

### 2. Answer the question

```sql
SELECT id, body
FROM unishop.signs
WHERE route = '1';
```

Match the whole route field instead. Only sign A belongs to line one. The platform number was a distraction.

```json
[
  {
    "id": "A",
    "body": "line 1"
  }
]
```

[expected.json](expected.json) contains both results captured on OriginChainDB. The check compares row values and counts without requiring a particular display order.

## Take it further

Index the sample text in the `body` field with the SDK. Search for **line** using BM25, then look up each hit by its identifier. Change the words by passing search terms on the command line. A word index and a literal substring test can return different matches. The SQL step demonstrates the exact project rule. This extra command writes the sample word index, so only use it on your practice database.

After the connected sample run, leave the environment variables set and run `python explore.py`.

## Try a change

Use text for descriptions and a dedicated code for an exact identity. Try asking for line ten.

Edit a local copy of `sample.json` and run `python run.py`. Leave off `--check` when you change the input. For a new connected run, use a fresh development database. Clear the terminal variables when you finish with `unset OC_TOKEN OC_URL`.
