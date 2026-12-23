def honest_score(predictions, answers, trained_on):
    # predictions: what the model guessed for each of this month's customers, 1 = comes back, 0 = doesn't (a numpy array)
    # answers: what each customer really did, 1 = came back, 0 = didn't (a numpy array)
    # trained_on: 1 where the model was trained on that customer (it saw the answer), else 0 (a numpy array)
    # return the model's score: higher is better
    sum = 0
    trained = 0
    for p, a, t in zip(predictions.flat, answers.flat, trained_on.flat):
        if not t and p == a:
            sum += 1
        if t:
            trained += 1
    d = 20 - trained
    return sum/d

    pass
