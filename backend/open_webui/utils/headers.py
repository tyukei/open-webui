from urllib.parse import quote


def include_user_info_headers(headers, user):
    return {
        **headers,
        "X-Be Higashi Free LLM-User-Name": quote(user.name, safe=" "),
        "X-Be Higashi Free LLM-User-Id": user.id,
        "X-Be Higashi Free LLM-User-Email": user.email,
        "X-Be Higashi Free LLM-User-Role": user.role,
    }
