import itertools

def get_gametes(genotype):
    """Generate all possible gametes from a given genotype."""
    genes = [genotype[i:i+2] for i in range(0, len(genotype), 2)]
    allele_pairs = [(g[0], g[1]) for g in genes]
    gametes = [''.join(p) for p in itertools.product(*allele_pairs)]
    return gametes


def punnett_square(parent1, parent2):
    """Generate Punnett square as a dictionary."""
    g1 = get_gametes(parent1)
    g2 = get_gametes(parent2)

    square = {}
    for a in g1:
        square[a] = []
        for b in g2:
            # Combine alleles gene by gene
            offspring = ""
            for i in range(0, len(a)):
                pair = sorted([a[i], b[i]])  # dominant first
                offspring += "".join(pair)
            square[a].append(offspring)
    return g1, g2, square


def print_punnett_table(g1, g2, square):
    """Pretty print Punnett Square."""
    header = "     " + "  ".join([f"{g}" for g in g2])
    print(header)
    print("-" * len(header))

    for gamete in g1:
        row = f"{gamete} | " + "  ".join(square[gamete])
        print(row)



if __name__ == "__main__":
    print("\nPunnett Square Generator (Mono & Dihybrid)")


    p1 = input("Enter Parent 1 genotype (e.g., Aa or AaBb): ").strip()
    p2 = input("Enter Parent 2 genotype (e.g., Aa or AaBb): ").strip()

    g1, g2, square = punnett_square(p1, p2)
    print("\nGenerated Gametes:")
    print("Parent 1:", g1)
    print("Parent 2:", g2)

    print("\nPunnett Square:\n")
    print_punnett_table(g1, g2, square)
