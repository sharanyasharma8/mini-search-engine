# Mini Search Engine

A small Python command-line search tool that builds an in-memory inverted index from text files and returns the matching lines for an exact word query.

## What it does

- Reads every `.txt` file in a `documents/` directory.
- Tokenizes each line with a regular expression and converts tokens to lowercase.
- Stores each token with the source filename, line number, and original line text.
- Accepts one search term at a time and prints every matching line.
- Builds the index once when the program starts.

## How search works

The index is keyed by individual tokens. A query is lowercased and looked up as one exact token. The current implementation does not split a multi-word query into terms, rank results, or search for partial words.

The search index is held in memory and is rebuilt at startup. Files added or changed while the program is running are not picked up until the program is restarted.

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run locally

From the repository root, make sure `documents/` is a directory and add one or more UTF-8 `.txt` files to it. The repository currently contains an empty file named `documents`; remove that placeholder and create a directory with the same name before running the program.

Run:

```bash
python "search engine.py"
```

Enter a single word when prompted. Type `exit` to stop the program.

The root-level `sample.txt` is an example text file, but the script does not read it automatically. Copy it into `documents/` to include it in the search index.

## Project structure

- `search engine.py`: indexing, tokenization, search, and interactive command-line loop.
- `sample.txt`: sample text that can be copied into the input directory.
- `documents/`: input directory expected by the program at runtime.

## Current scope and limitations

This project demonstrates the basics of a line-oriented inverted index. It is not a web search engine and does not currently include ranking, phrase search, Boolean queries, stemming, stop-word removal, persistent indexes, incremental updates, or a graphical interface.