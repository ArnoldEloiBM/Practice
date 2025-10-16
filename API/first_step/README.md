## SMS Transactions REST API (Plain Python)

### Authentication
- Basic Auth required for all endpoints.
- Default users: `admin:password123`, `user:user123`.

### Endpoints

1) GET `/transactions`
- Returns all transactions.
```bash
curl -u admin:password123 http://localhost:8000/transactions
```

2) GET `/transactions/{id}`
- Returns a single transaction by id.
```bash
curl -u admin:password123 http://localhost:8000/transactions/1
```

3) POST `/transactions`
- Create a transaction.
```bash
curl -u admin:password123 -H "Content-Type: application/json" -d '{
  "address": "TEST123",
  "body": "You sent 200.00 to 254711223344",
  "transaction_type": "sent",
  "amount": 200.00,
  "sender": "You",
  "receiver": "254711223344"
}' http://localhost:8000/transactions
```

4) PUT `/transactions/{id}`
- Update a transaction.
```bash
curl -u admin:password123 -X PUT -H "Content-Type: application/json" -d '{
  "amount": 250.00
}' http://localhost:8000/transactions/10
```

5) DELETE `/transactions/{id}`
- Delete a transaction.
```bash
curl -u admin:password123 -X DELETE http://localhost:8000/transactions/10
```

### Errors
- 401 Unauthorized: Missing/invalid credentials
- 404 Not Found: Resource missing
- 400 Bad Request: Invalid payload

### Security Notes
- Basic Auth is weak because credentials are sent on every request (often base64 only), making them vulnerable if TLS is not enforced and susceptible to replay/credential stuffing. Prefer stronger mechanisms:
  - JWT (Bearer tokens) with expiration and refresh tokens
  - OAuth2 Authorization Code/Client Credentials for third-party clients
  - Always enforce HTTPS

### Data Structures & Algorithms
- The API maintains both:
  - List of transactions: preserves order and supports iteration
  - Dictionary `id -> transaction`: O(1) average-time lookups
- See `dsa_analysis.py` to compare linear search vs dict lookup for at least 20 records. Dictionary lookup is faster due to hash table addressing instead of scanning.

### How to run
```bash
python api_server.py
```


