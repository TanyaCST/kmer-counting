def count_kmers(text: str, k: int, counts) -> dict[str, int]:
    """Count overlapping, case-sensitive k-mers in uppercase DNA text.

    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    """
    # Check whether the length of text >= k
    if len(text) < k:
        return {}

    kmers = counts

    # Update kmer frequency based on the text
    for i in range(len(text)-k+1):
        if text[i:i+k] not in kmers.keys():
            kmers[text[i:i+k]] = 1
        else:
            kmers[text[i:i+k]] += 1

    return kmers
