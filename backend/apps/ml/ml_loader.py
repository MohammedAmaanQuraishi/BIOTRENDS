import pickle

class MLLoader:
    def __init__(self):
        self.models = {}
        self.load_all()

    def load_pickle(self, path):
        with open(path, "rb") as f:
            return pickle.load(f)

    def load_all(self):
        self.models["results_df"] = self.load_pickle(
            "apps/ml_artifacts/results_df.pkl"
        )

loader = MLLoader()