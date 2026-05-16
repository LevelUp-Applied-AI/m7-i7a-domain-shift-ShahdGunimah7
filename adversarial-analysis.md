# Adversarial Evaluation Analysis

## Per-hypothesis accuracy

Overall accuracy: 43.33%

| Hypothesis category | Accuracy | Correct | Incorrect |
|---|---:|---:|---:|
| domain_shift | 80% | 4 | 1 |
| length_extreme | 60% | 3 | 2 |
| lexical_trigger | 0% | 0 | 5 |
| negation | 60% | 3 | 2 |
| other | 60% | 3 | 2 |
| sarcasm | 0% | 0 | 5 |

## Confirmed hypotheses

The lexical_trigger hypothesis was strongly confirmed. The model got 0 out of 5 examples correct, which suggests it was overly influenced by strong sentiment words rather than the full sentence meaning.

The sarcasm hypothesis was also strongly confirmed. The model got 0 out of 5 sarcasm examples correct, showing that positive surface words such as "fantastic," "love," "great," and "wonderful" pulled the prediction toward positive sentiment even when the intended meaning was negative.

## Refuted hypotheses

The domain_shift hypothesis was mostly refuted. I expected the model to struggle with non-app-review domains such as sports, recipes, politics, construction, and music, but it correctly handled 4 out of 5 examples.

The negation and length_extreme categories were only partially confirmed. The model made mistakes in both categories, but it still performed better than expected, with 60% accuracy in each.

## What the results reveal about the decision boundary

The model appears to rely heavily on surface-level sentiment cues. When a sentence contains words like "excellent," "fantastic," "amazing," "love," or "wonderful," the model often predicts positive sentiment even when the full sentence is negative.

This suggests that the decision boundary is more lexical than compositional. The model can generalize reasonably well across domains, but it struggles when the sentiment depends on sarcasm, contrast, or a sentiment word being reversed by context.



