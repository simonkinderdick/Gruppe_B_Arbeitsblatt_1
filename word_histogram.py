'''
Don't Repeat Yourself

Create a new brach called exercise_1 in your repository, based on your main branch.
Write all four functions into a single Python file. If possible, commit each task (1, 2, 3, 4) separately
with a short message (e.g. "Completed Task 1", etc.). Your file should also include an example call for each function
which prints the distributions (histograms) to the console.

Afterwards, create a Merge Request to the main branch of your own repository
and submit the link to the Merge Request in the Moodle submission for Exercise Sheet 1 (if the Moodle page is available by the time you complete the exercise, otherwise email me your scripts).
On the morning of May 11th, you will be assigned to another exercise group whose submission you are expected to review.

Note: do no use any pre-made libraries to solve this exercise. Write the whole code by yourselves in pure Python.

Task 1:
write a function called count_selected_words(input_file) which takes the alice.txt file,
containing a snippet of the book Alice In Wonderland, and returns a histogram with frequencies of how many time the words
from this list SELECTED_WORDS: ["alice", "rabbit", "book", "sister", "tunnel"] are mentioned as a dictionary.
Note that cases should be ignored (Alice == alice).
Also, for now count words exactly as they appear separated by spaces (so e.g. rabbit-hole does not count as a mention of rabbit)
The correct output should be {"alice": 6, "rabbit": 4, "book": 1, "sister": 2, "tunnel": 1}.

Task 2:
Write a function called count_selected_words_stripped(input_file) which again counts how many times the words from the list
SELECTED_WORDS: ["alice", "rabbit", "book", "sister", "tunnel"] appear and returns a histogram in the form of a dictionary.
This time, however, before counting, the function should modify the text by substituting any non-alphabetic character (such as punctuation, underscores, and hyphens) with a white space
and converting everything to lowercase.
The correct output should be {"alice": 6, "rabbit": 6, "book": 2, "sister": 2, "tunnel": 1}.

Task 3:
Write a function called count_all_words(input_file) which counts the occurrences of all the words in the text
except for the stop words "the", "to", "it", "a", "of" and returns a frequency histogram as a dictionary.
Before counting, the function should modify the text by substituting any non-alphabetic character
(such as punctuation, underscores, and hyphens) with a white space and converting everything to lowercase.

Task 4:
You have probably noticed that for each new function you wrote, you copied a lot of source code from the previous tasks
and made minor changes.
Whenever you copy a block of code, tweak it slightly, and insert it as a new method,
alarm bells should ring — this violates the principle of avoiding repetition (Don't Repeat Yourself).
In this case, we can easily avoid repetition by writing a single method that receives
as parameters whether non-alphabetical characters should be converted or not,
and whether stop words should appear in the histogram.
As the final part of this exercise sheet, write this function:
make_histogram(input_file, strip_non_alpha=False, exclude_stop_words=True, selected_words_only=True).
The parameters are as follows:
strip_non_alpha: whether non alphabetical characters should be converted into white spaces.
By default this is set to False (no conversion).
If set to True, special characters are converted as in Tasks 2 and 3.
exclude_stop_words: whether the histograms should exclude the listed stop words or not.
By default it is set to True (True == as in Task 3).
selected_words_only: whether occurrences of all words should be counted or just those in SELECTED_WORDS.
By default it is set to True (only selected words are counted, as in Task 1).
'''

import re

SELECTED_WORDS = ["alice", "rabbit", "book", "sister", "tunnel"]
STOP_WORDS = ["the", "to", "it", "a", "of"]


# Completed Task 1

def count_selected_words(input_file):
    with open(input_file, "r") as f:
        input_text = f.read()
    words = input_text.lower().split()
    
    counts = {word: 0 for word in SELECTED_WORDS}
    
    for w in words:
        if w in counts:
            counts[w] += 1
    
    return counts
print(count_selected_words("alice.txt"))


# Completed Task 2

def count_selected_words_stripped(input_file):
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    text = re.sub(r"[^A-Za-z]", " ", text).lower()

    counts = {word: 0 for word in SELECTED_WORDS}

    for word in text.split():
        if word in counts:
            counts[word] += 1

    return counts
print(count_selected_words_stripped("alice.txt"))


# Completed Task 3

def normalize_text(text):
    return re.sub(r"[^A-Za-z]", " ", text).lower()


def count_words(text, stop_words=None):
    stop_words = stop_words or set()
    counts = {}
    for word in text.split():
        if word not in stop_words:
            counts[word] = counts.get(word, 0) + 1
    return counts


def count_all_words(input_file):
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()
    text = normalize_text(text)
    return count_words(text, STOP_WORDS)
print(count_all_words("alice.txt"))


# Completed Task 4

def prepare_words(input_file, strip_non_alpha=False):
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read().lower()

    if strip_non_alpha:
        text = re.sub(r"[^a-z]", " ", text)

    return text.split()


def count_histogram(words, selected_words_only=True, exclude_stop_words=True):
    if selected_words_only:
        histogram = {word: 0 for word in SELECTED_WORDS}
        for word in words:
            if word in histogram:
                histogram[word] += 1
        return histogram

    histogram = {}
    for word in words:
        if exclude_stop_words and word in STOP_WORDS:
            continue
        histogram[word] = histogram.get(word, 0) + 1

    return histogram


def count_selected_words(input_file):
    return count_histogram(prepare_words(input_file, strip_non_alpha=False), selected_words_only=True)


def count_selected_words_stripped(input_file):
    return count_histogram(prepare_words(input_file, strip_non_alpha=True), selected_words_only=True)


def count_all_words(input_file):
    return count_histogram(prepare_words(input_file, strip_non_alpha=True), selected_words_only=False, exclude_stop_words=True)


def make_histogram(input_file,
                   strip_non_alpha=False,
                   exclude_stop_words=True,
                   selected_words_only=True):
    words = prepare_words(input_file, strip_non_alpha=strip_non_alpha)
    return count_histogram(
        words,
        selected_words_only=selected_words_only,
        exclude_stop_words=exclude_stop_words
    )


def main():
    print(count_selected_words("alice.txt"))
    print(count_selected_words_stripped("alice.txt"))
    print(count_all_words("alice.txt"))
    print(make_histogram("alice.txt"))


if __name__ == '__main__':
    main()
