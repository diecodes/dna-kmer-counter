# This block of code opens the "sequence.fasta" file
try:
    with open("sequence.fasta", "r") as arquivo:
        seq = arquivo.read()

    # Remove the header from the fasta sequence file
    clean_fasta_file = [line for line in seq.splitlines() if not line.startswith(">")]
    seq = "\n".join(clean_fasta_file)

    # K-mer
    seq_len = len(seq)  # sequence length
    k = 3  # sliding window

    nucleo_counter = {}
    for i in range(seq_len - k + 1):
        k_mer = seq[i:i+k]

        if k_mer in nucleo_counter:
            nucleo_counter[k_mer] += 1
        else:
            nucleo_counter[k_mer] = 1

    if nucleo_counter:
        max_nucleo_counter = max(nucleo_counter.values())

        if max_nucleo_counter == 1:
            print("NENHUM TRECHO SE REPETIU")
        else:
            for k_mer, quantity in nucleo_counter.items():
                if quantity == max_nucleo_counter:
                    print(f"{k_mer} apareceu {quantity} vezes")
    else:
        print("A sequência é menor que o tamanho do trecho")

except FileNotFoundError:
    print("Arquivo FASTA não encontrado")