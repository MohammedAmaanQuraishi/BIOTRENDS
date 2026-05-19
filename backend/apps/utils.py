from .ml_loader import model, vectorizer, encoder


def predict_text(input_text):

    # Step 1: convert text → vector
    X = vectorizer.transform([input_text])

    # Step 2: prediction
    pred = model.predict(X)

    # Step 3: decode label
    result = encoder.inverse_transform(pred)

    return {"prediction": result[0]}
