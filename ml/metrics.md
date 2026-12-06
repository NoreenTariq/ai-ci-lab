# Build Failure Prediction - Metrics

## Setup
- Dataset: `ml/build_history.csv`
- Split: `train_test_split(test_size=0.25, random_state=42)`
- Target: `failed`

## Before (3 features)
Features: `files_changed`, `lines_changed`, `deps_updated`

| Model | Precision | Recall | False Alarm Rate |
| --- | --- | --- | --- |
| Logistic Regression | 0.636 | 0.662 | 0.368 |
| Random Forest | 0.603 | 0.635 | 0.408 |

## After (5 features)
Features: `files_changed`, `lines_changed`, `deps_updated`, `test_duration_trend`, `author_recent_commits`

| Model | Precision | Recall | False Alarm Rate |
| --- | --- | --- | --- |
| Logistic Regression | 0.646 | 0.689 | 0.368 |
| Random Forest | 0.595 | 0.635 | 0.421 |

## Comparison
- Logistic Regression: precision +0.010 (0.636 -> 0.646), recall +0.027 (0.662 -> 0.689), false_alarm_rate unchanged (0.368 -> 0.368). Improvement.
- Random Forest: precision -0.008 (0.603 -> 0.595), recall unchanged (0.635 -> 0.635), false_alarm_rate +0.013 (0.408 -> 0.421). Slight regression.
- Conclusion: Adding `test_duration_trend` and `author_recent_commits` helps Logistic Regression, but does not help Random Forest on this dataset.