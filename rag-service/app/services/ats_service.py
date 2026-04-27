def calculate_ats_score(text):

    text = text.lower()

    keywords = [
        "python", "java", "react", "reactjs",
        "node", "nodejs", "node.js",
        "sql", "mysql", "postgresql",
        "mongodb", "mongo",
        "api", "rest api",
        "docker", "kubernetes",
        "javascript", "typescript",
        "html", "css"
    ]

    score = 0

    for k in keywords:
        if k in text:
            score += 5

    return min(score, 100)