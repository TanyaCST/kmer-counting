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
        kmer = text[i:i+k]
        if kmer not in kmers.keys():
            kmers[kmer] = kmers.get(kmer, 0) + 1
        else:
            kmers[kmer] = kmers.get(kmer, 0) + 1

    return kmers
