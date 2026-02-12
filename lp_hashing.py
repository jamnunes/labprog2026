import doctest, random
doctest.testmod()

def hash_func(c:int, m:int)-> int:
    """AI is creating summary for hash_func

    Args:
        c (int): [description]
        m (int): [description]

    Raises:
        ValueError: [description]
        ValueError: [description]

    Returns:
        int: [description]
    """
    if m > 1:
        if c >= 0:
            return c % m
        else:
            raise ValueError("Chave deve ser >= 0")
    else:
        raise ValueError("Módulo deve ser > 1")

def main() -> None:
    hash_tab = []
    modulo = 17
    nro_entra = 400
    nro_pesq = 800
    lim_inf = 600
    lim_sup = 999
    list_entra = []
    for _ in range(nro_entra):
        chave = random.randint(lim_inf,lim_sup)
        if chave not in list_entra:
            list_entra.append(chave)

    for chave in list_entra:
        val_hash = hash_func(chave,modulo)
        existe = False
        for ht in hash_tab:
            if ht["hash"] == val_hash:
                existe = True
                if chave not in ht["sino"]:  # não duplica chaves
                    ht["sino"].append(chave)
        if not existe:
            nova = {"hash":val_hash,"sino":[chave]}
            hash_tab.append(nova)

    print("Nro hashs",len(hash_tab))
    nro_chaves = 0
    for ht in hash_tab:
        print("hash",ht["hash"], "sino", len(ht["sino"]))
        nro_chaves += len(ht["sino"])
    print("Nro chaves", nro_chaves)

    list_pesq = []
    for _ in range(nro_pesq):
        chave = random.randint(lim_inf,lim_sup)
        if chave not in list_pesq:
            list_pesq.append(chave)
    print("Nro pesquisas",len(list_pesq))

    random.seed()
    nro_suces = 0
    for chave in list_pesq:
        val_hash = hash_func(chave,modulo)
        sucesso = False
        ih = 0
        while ih < len(hash_tab) and not sucesso:
            ht= hash_tab[ih]
            if ht["hash"] == val_hash:
                if chave in ht["sino"]:
                    sucesso = True
                    nro_suces += 1
            ih += 1
    print("nro sucessos",nro_suces)

main()
