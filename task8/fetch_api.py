import requests


def main() -> None:
    response = requests.get("https://httpbin.org/get", timeout=10)
    print("Status code:", response.status_code)
    print("JSON response:", response.json())


if __name__ == "__main__":
    main()