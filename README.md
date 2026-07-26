# NextWordPrediction

## Overview

`NextWordPrediction` is a simple Python desktop application for predicting the next word in a sentence using a Markov chain model. It reads training text from `t1.txt`, learns probable word transitions, and provides real-time suggestions as you type.

## Features

- Markov chain-based next-word prediction
- Live suggestions in a Tkinter GUI
- Spell-check correction suggestions using `TextBlob`
- Autocomplete button for fast word insertion

## Files

- `code.py` - Main application script
- `t1.txt` - Training text data used to build the Markov model
- `README.md` - Project documentation

## Requirements

- Python 3.x
- `tkinter` (usually included with standard Python installs)
- `textblob`

## Installation

1. Install Python 3 if it is not already installed.
2. Install the required package:

```bash
python -m pip install textblob
```

3. Download TextBlob corpora if needed for spelling correction:

```bash
python -m textblob.download_corpora
```

## Usage

1. Ensure `t1.txt` exists in the same directory as `code.py`.
2. Run the application:

```bash
python code.py
```

3. Type into the input field. The app will show next-word suggestions after you type a space.
4. Click a suggestion button to append that word, or use `Autocomplete` to insert the top suggestion.

## Notes

- The prediction quality depends on the content of `t1.txt`.
- You can update `t1.txt` with your own sentences to improve suggestions for a specific domain.
- If the training file is missing, the app will show an error message and exit.

## Example Training Data

The default `t1.txt` currently contains a simple sentence for testing the Markov predictor.

```text
hello world this is a test of the markov text predictor
markov models can learn likely next words from previous text examples
the application uses a simple chain to propose suggestions as the user types
a larger training file improves the accuracy of predicted words and phrases
you can extend this text with additional sentences from your own writing
natural language often repeats common word patterns and phrase structures
predicting the next word is helpful for typing assistance and text composition
starting with varied sentences helps the model generalize beyond one fixed phrase
```
