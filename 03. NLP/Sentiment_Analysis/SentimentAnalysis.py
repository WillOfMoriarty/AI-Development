import nltk
from nltk.corpus import movie_reviews
from nltk.classify import NaiveBayesClassifier
from nltk.classify.util import accuracy as nltk_accuracy
from nltk.corpus import stopwords
import random

nltk.download("movie_reviews")
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

def extract_features(words):
    return {word: True for word in words}

documents = [(list(movie_reviews.words(fileid)), category)
             for category in movie_reviews.categories()
             for fileid in movie_reviews.fileids(category)]

random.shuffle(documents)

featuresets = [(extract_features(d), c) for (d, c) in documents]
train_set, test_set = featuresets[:1600], featuresets[1600:]

classifier = NaiveBayesClassifier.train(train_set)

accuracy = nltk_accuracy(classifier, test_set)
print(f"Accuracy : {accuracy * 100:2f}%")

classifier.show_most_informative_features(10)

# Test on new input sentences
def analyze_sentiment(text):
    words = nltk.word_tokenize(text)
    words = [word for word in words if word.lower() not in stopwords.words('english')]

    features = extract_features(words)
    return classifier.classify(features)

test_sentences = [
    "This movie is absolutely fantastic! The acting, the story, everything was amazing.",
    "I hate this movie. It was a waste of time and money.",
    "The plot was a bit dull, but the performances were great.",
    "I have mixed feelings about the film. it was okay, not great, not great but not terrible either."
]

for sentence in test_sentences:
    print(f"Sentence : {sentence}")
    print(f"Predicted Sentiment : {analyze_sentiment(sentence)}")
    print()
