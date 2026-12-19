import json, socket

def check_tcp(host, port, timeout=1.0):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False

def handler(event, context):
    path = event.get("rawPath", "/")
    if path == "/health/ready":
        pg_ok = check_tcp("host.docker.internal", 5432)
        redis_ok = check_tcp("host.docker.internal", 6379)
        ready = pg_ok and redis_ok
        return {
            "statusCode": 200 if ready else 503,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "status": "ready" if ready else "not_ready",
                "postgres": pg_ok,
                "redis": redis_ok
            })
        }
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"service": "bookstash", "path": path})
    }
