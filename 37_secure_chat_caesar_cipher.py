# Problem 53: Chat Censor
# A chat app replaces banned words (given in a list) with stars of equal length, ignoring case. Print the cleaned message.
# Input 'You are a Fool' ['fool']
# Output You are a ****

word=["fool","rude"]
chat='you are fool and rude '
for i in chat.split():
    if i in word:
        print("*"*len(i),end=" ")
    else:
        print("".join(i),end=" ")
