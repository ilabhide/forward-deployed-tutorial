
dataset_patch = [
    {
        "task_id": "T1",
        "confidence":0.98,
        "label":"Positive"
    },
    {
        "task_id": "T2",
        "confidence":0.42,
        "label":"Neutral"
    },
    {
        "task_id": "T3",
        "confidence":0.87,
        "label":"Negative"
    }
]

failed_tasks = []

for task in dataset_patch:
    if task["confidence"] < 0.50:
        failed_tasks = task["task_id"]

    
print("Tasks requiring immediate review:", failed_tasks)

