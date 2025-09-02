from dotenv import load_dotenv
load_dotenv()
import os

def main():
    print("Hello from langchain-course!")
    print("Your OpenAPI API Key is:", os.getenv("OPENAPI_API_KEY"))


if __name__ == "__main__":
    main()
