import requests

def check_headers(url):

    security_headers = {
        "Strict-Transport-Security": "MEDIUM",
        "Content-Security-Policy": "HIGH",
        "X-Frame-Options": "MEDIUM",
        "X-Content-Type-Options": "LOW"
    }

    results = {}

    try:
        response = requests.get(url, timeout=5)

        for header, severity in security_headers.items():
            if header in response.headers:
                results[header] = "Present"
            else:
                results[header] = f"Missing ({severity})"

    except Exception as e:
        results["Error"] = str(e)

    return results