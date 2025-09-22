import re
import urllib.request

url = ("https://raw.githubusercontent.com/rasbt/"
    "LLMs-from-scratch/main/ch02/01_main-chapter-code/"
    "the-verdict.txt"
)

file_path = "the-verdict.txt"
urllib.request.urlretrieve(url, file_path)

with open(file_path, "r", encoding="utf-8") as f:
    raw_text = f.read()

preprocessed = re.split(r'([,.:;?!"()\']|\s)', raw_text)
preprocessed = [ item.strip() for item in preprocessed if item.strip()]

all_words = sorted(set(preprocessed))
vocab_size = len(all_words)

vocab = {token:integer for integer, token in enumerate(all_words)}
for i, item in enumerate(vocab.items()):
    print(item)
    if i >= 50:
        break

# print(vocab_size)

# print(preprocessed[:30])

# text = "Hello, world. Is this-- a test?"
# result = re.split(r'([,.:;?!"()\']|\s)', text)
# result = [ item.strip() for item in result if item.strip()]
# print(result)