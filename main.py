from recommender import model_selector
import json

def run(task: str):
    return {
        "task": task,
        "model_recommendation": model_selector(task)
    }

if __name__ == "__main__":
    task = "writing code in sanskrit"
    result = run(task)
    with open("result.txt", "a+", encoding="utf-8") as f:
        f.write(str(result) + "\n\n")
    f.close
    print(result)
