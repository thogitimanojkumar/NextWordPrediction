from textblob import TextBlob


def check_spelling(word):
    corrected_word = str(TextBlob(word).correct())
    return corrected_word if corrected_word != word else None
