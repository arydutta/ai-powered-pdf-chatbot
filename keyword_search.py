def search_pdf(content: str, target: str) -> list[str]:

    results = []

    for line in content.splitlines():
        if target.lower() in line.lower():
            results.append(line)

    return results