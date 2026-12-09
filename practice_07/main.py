def solve():
    K1, M, K2, P2, N2 = map(int, input().split())

    if N2 > M:
        print("-1 -1")
        return
    
    possible_P1 = set()
    possible_N1 = set()

    for kv in range(1, K2 + 1):
        
        pod2 = (K2 - 1) // (kv * M) + 1
        etazh2 = ((K2 - 1) % (kv * M)) // kv + 1

        if pod2 == P2 and etazh2 == N2:
            
            pod1 = (K1 - 1) // (kv * M) + 1
            etazh1 = ((K1 - 1) % (kv * M)) // kv + 1
            
            possible_P1.add(pod1)
            possible_N1.add(etazh1)

    if not possible_P1:
        print("-1 -1")
        return

    if len(possible_P1) == 1:
        for p in possible_P1: 
            ans_p = p          
    else:
        ans_p = 0

    if len(possible_N1) == 1:
        for n in possible_N1:
            ans_n = n
    else:
        ans_n = 0

    print(ans_p, ans_n)

if __name__ == "__main__":
    solve()