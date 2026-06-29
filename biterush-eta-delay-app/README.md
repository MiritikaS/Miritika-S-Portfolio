# BiteRush ETA and Delay Streamlit App

Public portfolio deployment for Miritika Sivasankaran's BiteRush food delivery analytics project.

## What this app includes

- EDA analysis
- Live dashboard views
- Delivery time prediction
- Trained Random Forest model compressed for GitHub browser upload
- BiteRush logo and training data

## Key metrics

- Training records: 45,593 orders
- Delayed order share: 29.84%
- Random Forest MAE: 3.17 minutes
- Random Forest R2: 0.821

## Deployment

Deploy on Streamlit Community Cloud:

1. Push this folder to a GitHub repository.
2. Go to https://share.streamlit.io/
3. Select the repo, branch `main`, and file `app.py`.
4. Click Deploy.

## Notes

The trained model is stored as `bite_rush_best_model.pkl.xz` so it stays below GitHub's browser upload limit. The app loads this compressed model directly.
