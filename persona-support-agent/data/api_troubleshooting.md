# API Troubleshooting Guide

## Authentication Errors

### 401 Unauthorized

A 401 error means your API key is missing or invalid.

**Steps to resolve:**

1. Verify your API key is included in the `Authorization` header as a Bearer token:
   ```
   Authorization: Bearer YOUR_API_KEY
   ```
2. Ensure there are no leading/trailing whitespace characters in the key.
3. Confirm the key has not expired by checking the API Dashboard → Settings → API Keys.
4. If the key was recently rotated, update it in your `.env` file and redeploy.

### 403 Forbidden

Your key is valid but lacks permission for the requested resource.

- Check the key's assigned scopes under Dashboard → API Keys → Manage Scopes.
- Request elevated permissions from your account administrator.

### 429 Too Many Requests (Rate Limit)

You have exceeded the allowed request rate.

- Default rate limit: 100 requests/minute per key.
- Implement exponential back-off in your client code.
- Contact support to request a rate-limit increase for production workloads.

## Database Integration Errors

### Connection Timeout

- Confirm the database host and port are reachable from your server.
- Check firewall rules; port 5432 (PostgreSQL) or 3306 (MySQL) must be open.
- Increase the `connect_timeout` parameter in your connection string.

### SSL Certificate Error

- Ensure `sslmode=require` is set in your connection string.
- Download the latest root CA certificate from your database provider's dashboard.

## Cookie / Session Issues

### Interface Not Loading After Login

1. Open your browser's DevTools (F12) → Application → Cookies.
2. Delete all cookies for the domain.
3. Hard-refresh the page (Ctrl + Shift + R / Cmd + Shift + R).
4. Disable browser extensions that may block third-party cookies.
5. If using Safari, enable cross-site tracking: Preferences → Privacy → uncheck "Prevent cross-site tracking".
