# api-test

A minimal FastAPI project with greeting and timezone endpoints.

## Prerequisites

- Python 3.8+
- [uv](https://docs.astral.sh/uv/) — fast Python package manager

## Setup

```bash
git clone <repo-url>
cd api-test
make install
```

## Run

```bash
make run
```

The server starts at `http://127.0.0.1:8000`. Visit `/docs` for the interactive Swagger UI.

For a network-accessible server (host `0.0.0.0`, port `8000`):

```bash
make dev
```

## Endpoints

### `GET /greeting`

Returns a greeting message.

| Parameter | Type   | Required | Default  | Description          |
|-----------|--------|----------|----------|----------------------|
| `name`    | string | No       | `World`  | Name to greet        |

**Examples:**

```
GET /greeting
→ {"message": "Hello, World!"}

GET /greeting?name=Phani
→ {"message": "Hello, Phani!"}
```

---

### `GET /timezone`

Returns the server's local timezone and UTC offset.

**Example:**

```
GET /timezone
→ {"timezone": "America/New_York", "utc_offset": "-05:00"}
```

---

### `POST /analyze`

Analyzes a block of text and returns statistics.

**Request body (JSON):**

```json
{"text": "FastAPI is great. It is fast, modern, and easy to use!"}
```

**Response:**

```json
{
  "char_count": 54,
  "word_count": 11,
  "sentence_count": 2,
  "top_words": [
    {"word": "is", "count": 2},
    {"word": "fast", "count": 1},
    ...
  ],
  "estimated_reading_seconds": 3
}
```
