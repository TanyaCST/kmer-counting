def count_kmers(text: str, k: int) -> dict[str, int]:
    """Count overlapping, case-sensitive k-mers in uppercase DNA text.

    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    """
    # Check whether the length of text >= k
    if len(text) < k:
        return {}

    
