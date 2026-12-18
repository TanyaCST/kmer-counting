def mapping(genome: str, k:int):
    for i in range(len(genome)-k+1):
        yield (genome[i:i+k], 1)

def shuffle(map_result):
    kmers = {}

    for kmer, count in map_ressult:
        if kmer not in kmers:
            kmers[kmer] = []
        kmers[kmer].append(count)

    return kmers

def reduce(shuffle_result):
    kmers = {}

    for kmer, counts in shuffle_result.items():
        kmers[kmer] = sum(counts)
    
    return kmers

def count_kmers(text: str, k: int, counts) -> dict[str, int]:
    """Count overlapping, case-sensitive k-mers in uppercase DNA text.

    Return only observed k-mers with positive integer counts. Return an empty
    dictionary if k exceeds len(text). The CLI guarantees k >= 1 and A/C/G/T input.
    Reverse complements are counted separately.
    """
    # Check whether the length of text >= k
    if len(text) < k:
        return {}
        
    # Try to implement map reduce
    mappings = mapping(text, k)
    shuffling = shuffle(mappings)
    kmers = reduce(shuffling)

    # kmers = counts

    # # Update kmer frequency based on the text
    # for i in range(len(text)-k+1):
    #     kmer = text[i:i+k]
    #     if kmer not in kmers.keys():
    #         kmers[kmer] = kmers.get(kmer, 0) + 1
    #     else:
    #         kmers[kmer] = kmers.get(kmer, 0) + 1

    # For the if else statement here, 
    # Vivian did:
    # Define kmer = text[i:i+k] --> So this part might affect the efficiency slightly
    # kmers[kmer] = kmers.get(kmer, 0) + 1
    # --> for dict kmers, find kmer's value. If kmer not in kmers, set the value to 0 as default

    return kmers
