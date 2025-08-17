from prefect import flow, task
import requests

MCP_URL = "http://127.0.0.1:8000/run_dbt"

@task
def call_dbt(target: str):
    response = requests.get(MCP_URL, params={"target": target})
    return response.json()

@flow
def run_dbt_flow(target: str = "dev"):
    result = call_dbt(target)
    print(f"dbt run result for {target}: {result}")
    return result

# テスト用
if __name__ == "__main__":
    run_dbt_flow("dev")
