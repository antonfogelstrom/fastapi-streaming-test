import asyncio
import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()


async def json_object_generator():
    """Generates a series of JSON objects, incrementing a count each time."""
    count = 0
    while True:
        count += 1
        data = {"count": count}
        json_data = json.dumps(data)

        yield f"{json_data}\n"

        await asyncio.sleep(1)


@app.get("/stream-json", response_class=StreamingResponse)
async def stream_json_endpoint():
    """Endpoint that streams JSON objects periodically."""
    return StreamingResponse(
        json_object_generator(),
        media_type="application/json",
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
