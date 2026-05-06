from flask import Flask, request, Response
import requests

load_balancer = Flask(__name__)

targets = [
    "http://127.0.0.1:5000",
    "http://127.0.0.1:5001",
    "http://127.0.0.1:5003",
    "http://127.0.0.1:5004"
]

index = 0


@load_balancer.route("/", methods=["GET", "POST"])
def balance():
    global index

    target = targets[index]
    index = (index + 1) % len(targets)

    try:
        resp = requests.request(
            method=request.method,
            url=target,
            data=request.get_data(),
            allow_redirects=False
        )

        return Response(resp.content, status=resp.status_code)

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}, 500


if __name__ == "__main__":
    load_balancer.run(port=8000)