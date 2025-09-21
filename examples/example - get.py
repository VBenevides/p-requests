import asyncio

from p_requests import Request, fetch_parallel
from p_requests.core import fetch_parallel_async


def test_get():
    url = "https://api.restful-api.dev/objects"
    reqs: list[Request] = []
    for i in range(1, 26):
        reqs.append(Request(url=url, method="GET", params={"id": i}, metadata={"id": i}))
    resps = fetch_parallel(reqs, max_concurrency=10, raise_exception=False)

    for resp in resps:
        req = resp.request
        print(
            f"req {req.metadata['id']} - time elapsed = {resp.time_elapsed} - response = {resp.response}"
        )


async def test_get_async():
    url = "https://api.restful-api.dev/objects"
    reqs: list[Request] = []
    for i in range(1, 26):
        reqs.append(Request(url=url, method="GET", params={"id": i}, metadata={"id": i}))
    resps = await fetch_parallel_async(reqs, max_concurrency=10, raise_exception=False)

    for resp in resps:
        req = resp.request
        print(
            f"req {req.metadata['id']} - time elapsed = {resp.time_elapsed} - response = {resp.response}"
        )


if __name__ == "__main__":
    test_get()
    asyncio.run(test_get_async())
