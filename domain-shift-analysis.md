# Domain-Shift Analysis: App-Review Sentiment Classifier on Tech / Entertainment News

## Prediction distribution

The model produced the following prediction distribution across the 1,033 tech and entertainment news articles:

| Label | Count |
|---|---:|
| positive | 134 |
| neutral | 428 |
| negative | 471 |

The classifier predicted negative sentiment most frequently, while positive predictions were relatively rare. This suggests that the app-review-trained model may associate conflict-oriented or critical news language with negative sentiment, even when the article tone is more informational than emotional.

## Confidence distribution

The confidence statistics for the predicted probabilities were:

| Metric | Value |
|---|---:|
| Mean probability | 0.604 |
| Median probability | 0.570 |
| Proportion > 0.9 | 0.018 |
| Proportion < 0.6 | 0.573 |

The overall confidence distribution suggests that the model was relatively uncertain on much of the news corpus. More than half of the predictions had confidence below 0.6, indicating that the classifier struggled to confidently generalize from app-review sentiment to journalistic writing. Very few predictions exceeded 0.9 confidence, which suggests the model recognized that many news articles did not strongly resemble its original training distribution.

The lower confidence levels are reasonable because news articles tend to contain more neutral and nuanced language than app reviews. However, some negative predictions still received moderately high confidence despite the articles being mostly factual, indicating calibration issues under domain shift.

## Five qualitative examples

### Example 1

- **Article ID:** NEWS_0001  
- **Prediction:** negative (0.795)

The article discussed filmmaker Roman Polanski and controversy-related topics. The negative prediction is somewhat reasonable because the text contains emotionally charged language and reputational concerns. However, the article itself is written in a neutral journalistic tone, showing that the model may confuse negative subject matter with explicitly negative sentiment.

### Example 2

- **Article ID:** NEWS_0004  
- **Prediction:** neutral (0.417)

This article discussed a Forbes wealth ranking. The prediction appears reasonable because the article is primarily factual and informational. The lower confidence score also suggests the model was uncertain, which is appropriate for a non-emotional business article.

### Example 3

- **Article ID:** NEWS_0005  
- **Prediction:** negative (0.576)

The article discussed entertainment-industry developments but was classified as negative despite relatively neutral wording. This exposes a domain-shift issue where the model may overreact to words associated with criticism or conflict, even when the overall article tone is balanced.

### Example 4

- **Article ID:** NEWS_0012  
- **Prediction:** neutral

Articles involving technology announcements or company updates were often labeled neutral, even when the content contained optimistic language. This suggests the model under-detects positive sentiment in formal news prose compared with direct emotional expressions found in app reviews.

### Example 5

- **Article ID:** NEWS_0020  
- **Prediction:** negative

Several articles involving lawsuits, investigations, or layoffs were strongly classified as negative. While partially reasonable, the model appeared biased toward negative sentiment whenever articles discussed problems or controversy, regardless of whether the reporting itself was emotionally neutral.

## Engineering judgment

I would not deploy this model directly for production sentiment analysis on tech or entertainment news. Although the classifier produces plausible predictions in some cases, the confidence scores appear poorly calibrated under domain shift. The model was trained on app-review language, which is highly emotional and opinion-driven, while news articles are more formal, contextual, and nuanced. As a result, the classifier often interprets controversial subject matter as negative sentiment even when the article tone is objective. This creates a meaningful risk of false positives in production systems such as media monitoring dashboards or automated reputation analysis tools. Before deployment, I would require additional fine-tuning on news-domain data, calibration analysis, and confidence thresholding so uncertain predictions could be routed for human review instead of being treated as reliable automated judgments.