# API Documentation

Complete documentation for the User API endpoints.

## Base URL

```
http://127.0.0.1:5000
```

## Authentication

All API requests require authentication using an API key.

### API Key Header

Include the API key in the request header:

```
X-API-Key: your-secret-api-key-here
```

### Authentication Errors

**401 Unauthorized**
```json
{
  "success": false,
  "error": "Unauthorized"
}
```

## Endpoints

### Get User by ID

Retrieve user information by user ID.

#### Request

```http
GET /api/user/{user_id}
```

**Parameters:**

| Parameter | Type    | Required | Description           |
|-----------|---------|----------|-----------------------|
| user_id   | integer | Yes      | Positive integer user ID |

**Headers:**

| Header     | Type   | Required | Description |
|------------|--------|----------|-------------|
| X-API-Key  | string | Yes      | Your API key |

#### Response

**Success Response (200 OK)**

```json
{
  "success": true,
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

**User Not Found (404 Not Found)**

```json
{
  "success": false,
  "error": "User not found"
}
```

**Invalid User ID (400 Bad Request)**

```json
{
  "success": false,
  "error": "Invalid user ID format. Must be a positive integer."
}
```

**Unauthorized (401 Unauthorized)**

```json
{
  "success": false,
  "error": "Unauthorized"
}
```

## Example Requests

### cURL

```bash
curl -H "X-API-Key: your-secret-api-key-here" \
     http://127.0.0.1:5000/api/user/1
```

### Python

```python
import requests

url = "http://127.0.0.1:5000/api/user/1"
headers = {"X-API-Key": "your-secret-api-key-here"}

response = requests.get(url, headers=headers)
print(response.json())
```

### JavaScript (Fetch)

```javascript
fetch('http://127.0.0.1:5000/api/user/1', {
  headers: {
    'X-API-Key': 'your-secret-api-key-here'
  }
})
.then(response => response.json())
.then(data => console.log(data));
```

### Postman

1. Set request type to `GET`
2. Enter URL: `http://127.0.0.1:5000/api/user/1`
3. Go to Headers tab
4. Add header: `X-API-Key` with value `your-secret-api-key-here`
5. Send request

## Status Codes

| Code | Description           | When Used                          |
|------|-----------------------|------------------------------------|
| 200  | OK                    | Request successful                 |
| 400  | Bad Request           | Invalid user ID format             |
| 401  | Unauthorized          | Missing or invalid API key         |
| 404  | Not Found             | User doesn't exist                 |
| 500  | Internal Server Error | Database or server error           |

## Rate Limiting

Currently, there is no rate limiting implemented. For production use, consider implementing rate limiting to prevent abuse.

## Security Considerations

- Always use HTTPS in production
- Keep your API key secure and never commit it to version control
- Rotate API keys regularly
- Monitor API usage for suspicious activity

---

[← Back to Home](Home.md) | [Next: Security Guide →](Security-Guide.md)
