
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from joblib import dump
# Toy sample dataset - replace with real dataset for production
X = [
    'The government announces tax relief for small businesses',
    'Celebrity miracle cure goes viral online',
    'Official report confirms climate policies are working',
    'Shocking: pills that melt fat without exercise (fake)',
    'Elections postponed by emergency (official statement)',
    'This headline is fake and intentionally misleading'
]
y = [0,1,0,1,0,1]  # 0=real, 1=fake
pipeline = make_pipeline(TfidfVectorizer(max_features=5000, ngram_range=(1,2)), LogisticRegression(max_iter=1000))
pipeline.fit(X,y)
dump(pipeline, 'backend/fake_news_pipeline.joblib')
print('Saved backend/fake_news_pipeline.joblib')
