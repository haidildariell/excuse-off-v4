"""The excuse line, assembled from named parts.

Splitting the line into its beats keeps the joke's structure visible:
the reckless act, the concrete number, the real damage, and the
deadpan punchline. The assembled text is the entry, byte for byte.
"""

ACTION = "I deleted the kube-system CoreDNS pod"
MOTIVE = "to free 40 MB"
DAMAGE = "the cluster now resolves nothing"
PUNCHLINE = "but its memory usage is beautiful"


def build_excuse() -> str:
    """Assemble the single excuse line from its named parts."""
    return f"{ACTION} {MOTIVE}; {DAMAGE}, {PUNCHLINE}."
