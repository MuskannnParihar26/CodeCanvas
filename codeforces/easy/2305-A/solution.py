import sys

def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        a = int(data[idx])
        d = int(data[idx + 1])
        l = int(data[idx + 2])
        r = int(data[idx + 3])
        k = int(data[idx + 4])
        idx += 5

        curr = a
        for ring in range(k):
            if l <= curr <= r:
                curr = r + 1
            if ring == k - 1:
                out.append(str(curr))
            else:
                curr += d

    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    solve()