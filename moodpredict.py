from textblob import TextBlob
sentence="i hate space but the people are nice"
answer=TextBlob(sentence)
number= answer.sentiment.polarity
print(number)