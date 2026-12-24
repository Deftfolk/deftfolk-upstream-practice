def slugify(text):
    """Lowercase words joined by hyphens."""
    return "-".join(text.lower().split())


def truncate(text, n):
    """At most n characters."""
    return text[:n]
