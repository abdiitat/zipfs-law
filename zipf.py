# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "requests",
#   "beautifulsoup4",
#   "numpy",
#   "pymupdf",
#   "pathlib",
#   "plotly",
# ]
# ///

import requests
from bs4 import BeautifulSoup
import numpy as np
import pymupdf
from pathlib import Path
from plotly import express as ply, graph_objects as go

valid = False

while valid != True:
    pathtotext = str(input("Accepted Types: .pdf, .txt\nPaste the name of your file here, with suffix (make sure it's in the same folder): "))
    extensiontype = str(Path(pathtotext).suffix)
    try:
        full_text = ""
        if extensiontype == ".txt":
            with open(pathtotext, "r") as file:
                valid = True
                for line in file:
                    full_text = full_text + " " + line.strip()
        elif extensiontype == ".pdf":
            with pymupdf.open(pathtotext) as file:
                valid = True
                for page in file:
                    full_text = full_text + " " + " ".join(page.get_text().split())
        else:
            raise ValueError
    except:
        print("\nInvalid input; please try again\n")

#print(full_text[:10000000000000])

word_freq = {}

current_str = ""
for i in range(len(full_text)):
    if full_text[i].isalpha() == True:
        current_str += str(full_text[i].lower())
    else:
        if current_str in word_freq:
            word_freq[current_str] = word_freq[current_str] + 1
            current_str = ""
        else:
            word_freq[current_str] = 1
            current_str = ""

word_freq.pop('')
word_freq = dict(sorted(word_freq.items(), key=lambda item: item[1], reverse=True))
wordfreq = sorted(word_freq.items(), key=lambda item: item[1], reverse=True)
words, freqs = zip(*wordfreq)

ranks = np.arange(1, len(freqs) + 1)
C = int(word_freq[list(word_freq.keys())[0]])
s = 1.0
frequencies = C / (ranks ** s)


fig = ply.scatter(
    log_x=True,
    log_y=True,
    labels={"x": "Rank of word", "y": "Frequency"},
    title=f'Zipf\'s law of {pathtotext}'
)
fig.add_trace(
    go.Scatter(
        x = ranks,
        y = freqs,
        mode='lines',
        text=words,
        hovertemplate="<b>%{text}</b><br>Rank: %{x}<br>Freq: %{y}",
        line=dict(color='blue'),
        name='Actual freqs',
    )
)
fig.add_trace(
    go.Scatter(
        x=ranks,
        y=(C / (ranks ** s)),
        mode='lines',
        line=dict(color='orange'),
        name="Zipf's law"
    )
)
fig.update_traces(mode="lines+markers", marker=dict(size=5))

fig.show()
