import argparse
from openai import OpenAI
from src.lr3.config import load_endpoint

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Check the imported OpenAI-compatible LR1 endpoint")
    p.add_argument("--endpoint", default="endpoint.yaml")
    args = p.parse_args()
    endpoint = load_endpoint(args.endpoint)
    client = OpenAI(base_url=endpoint["base_url"], api_key=endpoint.get("api_key", "none"), timeout=30, max_retries=0)
    try:
        models = client.models.list()
        names = [m.id for m in models.data]
        print({"endpoint": endpoint["base_url"], "configured_model": endpoint["model"], "available_models": names})
        if endpoint["model"] not in names:
            raise SystemExit("Configured model ID not returned by /v1/models; correct endpoint.yaml")
    finally:
        client.close()
