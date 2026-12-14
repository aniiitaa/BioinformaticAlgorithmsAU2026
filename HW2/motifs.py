def score(motifs: list[str]) -> int:
    """Return the total number of mismatches from the consensus."""
    if not motifs:
        return 0
    
    k = len(motifs[0])
    t = len(motifs)
    total_mismatches = 0
    
    # Проходим по каждой позиции (столбцу) мотивов
    for i in range(k):
        # Считаем частоту каждого нуклеотида в текущей позиции
        counts = {'A': 0, 'C': 0, 'G': 0, 'T': 0}
        for motif in motifs:
            counts[motif[i]] += 1
        
        # Находим самый частый нуклеотид (консенсус для этой позиции)
        max_count = max(counts.values())
        
        # Количество несовпадений в этом столбце = общее число мотивов минус количество самого частого
        total_mismatches += (t - max_count)
        
    return total_mismatches


def profile_with_pseudocounts(motifs: list[str]) -> dict[str, list[float]]:
    """Build a profile matrix using pseudocount +1."""
    if not motifs:
        return {}
        
    k = len(motifs[0])
    t = len(motifs)
    profile = {'A': [1.0] * k, 'C': [1.0] * k, 'G': [1.0] * k, 'T': [1.0] * k}
    
    # Считаем реальные частоты
    for motif in motifs:
        for i, nucleotide in enumerate(motif):
            profile[nucleotide][i] += 1.0
            
    # Делим на (t + 4), так как мы добавили по 1 псевдосчету для каждого из 4 нуклеотидов
    for nucleotide in profile:
        for i in range(k):
            profile[nucleotide][i] /= (t + 4)
            
    return profile


def profile_probability(pattern: str, profile: dict[str, list[float]]) -> float:
    """Return Pr(pattern | profile)."""
    prob = 1.0
    for i, nucleotide in enumerate(pattern):
        prob *= profile[nucleotide][i]
    return prob


def profile_most_probable_kmer(text: str, k: int, profile: dict[str, list[float]]) -> str:
    """Return the first profile-most probable k-mer in text."""
    best_kmer = text[:k]
    max_prob = -1.0
    
    # Скользящее окно по всей строке text
    for i in range(len(text) - k + 1):
        kmer = text[i:i+k]
        prob = profile_probability(kmer, profile)
        
        # Если нашли более вероятный k-mer, обновляем лучший результат
        # Строгое неравенство (>), чтобы при равных вероятностях сохранить первый найденный
        if prob > max_prob:
            max_prob = prob
            best_kmer = kmer
            
    return best_kmer


def greedy_motif_search(dna: list[str], k: int) -> list[str]:
    """Return motifs found by greedy search with pseudocounts."""
    if not dna:
        return []
        
    t = len(dna)
    # Инициализируем лучшие мотивы первыми k-мерами каждой строки
    best_motifs = [seq[:k] for seq in dna]
    
    # Перебираем каждый k-mer первой последовательности как начальный мотив
    first_seq = dna[0]
    for i in range(len(first_seq) - k + 1):
        motifs = [first_seq[i:i+k]]
        
        # Для каждой следующей последовательности находим самый вероятный k-mer
        for j in range(1, t):
            profile = profile_with_pseudocounts(motifs)
            motif = profile_most_probable_kmer(dna[j], k, profile)
            motifs.append(motif)
            
        # Если новый набор мотивов лучше (меньше Score), чем лучший найденный ранее
        if score(motifs) < score(best_motifs):
            best_motifs = motifs
            
    return best_motifs