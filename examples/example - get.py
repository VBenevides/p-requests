from p_requests import Request, dispatch_requests


def test_get():
    url = "https://api.restful-api.dev/objects"
    reqs: list[Request] = []
    for i in range(1, 30):
        reqs.append(Request(url=url, method="GET", params={"id": i}, extra={"id": i}))
    dispatch_requests(reqs, retries=2)

    for req in reqs:
        print(
            f"req {req['extra']['id']} - attempts = {req.attempts} - time elapsed = {req.time_elapsed} - response = {req.response.json()}"
        )


if __name__ == "__main__":
    test_get()
