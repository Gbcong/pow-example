# PoW finder script
# Nickname: 军桂
# Usage: python pow_finder.py
import hashlib, time, json

nickname = "军桂"
def find_prefix(prefix, start_nonce=0, max_nonce=10**9):
    nonce = start_nonce
    t0 = time.time()
    while nonce < max_nonce:
        s = f"{nickname}{nonce}"
        h = hashlib.sha256(s.encode("utf-8")).hexdigest()
        if h.startswith(prefix):
            return {
                "nonce": nonce,
                "input": s,
                "hash": h,
                "time_seconds": time.time() - t0
            }
        nonce += 1
    return None

if __name__ == "__main__":
    res4 = find_prefix("0000", 0)
    print("Found 4-leading-zeros:", res4)
    res5 = find_prefix("00000", res4["nonce"]+1 if res4 else 0)
    print("Found 5-leading-zeros:", res5)
    with open("pow_results.json", "w", encoding="utf-8") as f:
        json.dump({"4zeros": res4, "5zeros": res5}, f, ensure_ascii=False, indent=2)
    print("Results saved to pow_results.json")
