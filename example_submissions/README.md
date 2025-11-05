# Example Submission Files

These JSON files contain example predictions for testing the leaderboard app.

## Format
Each submission is a JSON file with predictions for 100 data points (indexed 0-99).
- **Key**: String index (e.g., "0", "1", "2", ...)
- **Value**: Binary prediction (0 or 1)

## Ground Truth Pattern
The ground truth labels follow this pattern:
- Label is **1** if index is divisible by 3 (i.e., index % 3 == 0)
- Label is **0** otherwise

Examples:
- Index 0, 3, 6, 9, 12, ... → Label = 1
- Index 1, 2, 4, 5, 7, 8, ... → Label = 0

## Provided Examples

1. **perfect_submission.json** 
   - 100% accurate predictions
   - Expected: F1=1.0, Precision=1.0, Recall=1.0

2. **good_submission.json**
   - ~95% accurate with a few errors
   - Expected: F1~0.95, Precision~0.9, Recall~1.0

3. **average_submission.json**
   - ~60-70% accurate (mix of correct and incorrect)
   - Expected: F1~0.5-0.6

4. **poor_submission.json**
   - Inverted predictions (worst possible)
   - Expected: F1=0, Precision=0, Recall=0

## How to Use

1. Create an account on the leaderboard app
2. Upload one of these JSON files using the submission sidebar
3. View your scores on the leaderboard
4. Compare different submissions to see the progress chart

## Creating Your Own Submissions

You can create your own submission file following this format:

```json
{
  "0": 1,
  "1": 0,
  "2": 0,
  "3": 1,
  ...
  "99": 1
}
```

Try to predict which indices are divisible by 3!
