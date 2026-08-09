from web_reader import get_web_results

results = get_web_results("latest Python version")

for result in results:
    print("\n---")
    print(result)