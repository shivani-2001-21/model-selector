from recommender import model_selector


def run(task: str):
    return {
        "task": task,
        "model_recommendation": model_selector(task)
    }

if __name__ == "__main__":
    task = "Generate code in sanskrit for sanskrit writing minority"
    result = run(task)
    print(result)
