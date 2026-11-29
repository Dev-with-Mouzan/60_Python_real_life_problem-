# Problem 23: Text Analyzer
# A blogging tool needs stats for a paragraph. Print word count, sentence count (split by . ! ?) and the most frequent word.
# Input I love code. Code loves me!
# Output Words: 5, Sentences: 2, Top: code

from collections import Counter
def most_time(a:str):
    counter=Counter(a.split())
    return max(counter,key=counter.get)
def word_counter(a:str):
    "count the no of the world in the text"
    return len(a.split())
def sentence_counter(a:str):
    "count the no of the sentence in the text"
    return len(a.split('.|!|?'))
#try :
text = input("Enter the text: ").lower()
print("Number of words:", word_counter(text))
print("Number of sentences:", sentence_counter(text))
print("most frequent ",most_time(text))
# except Exception as e:
#     print("An error occurred:", e)