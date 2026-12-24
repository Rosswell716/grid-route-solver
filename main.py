from collections import deque
import gc
import os
import sys


def solve_one(
    g: list[int],
    w: int,
    b: int,
    base: int,
    b2: list[list[int]],
    b_app: list,
    bucket: list[int],
    guard: list[int],
) -> int:
    try:
        while True:
            for u in bucket:
                if g[v := u + 1]:
                    b_app[b + g[v]](v)
                    g[v] = 0
                if g[u - 1]:
                    v = u - 1
                    b_app[b + g[v]](v)
                    g[v] = 0
                if g[v := u + w]:
                    b_app[b + g[v]](v)
                    g[v] = 0
                if g[u - w]:
                    v = u - w
                    b_app[b + g[v]](v)
                    g[v] = 0
            bucket.clear()
            b += 1
            while not (bucket := b2[b]):
                b += 1
            if bucket is guard:
                b = 0
                base += 1024
                while not (bucket := b2[b]):
                    b += 1
    except ValueError:
        return base + b


def solve_text(text: str) -> str:
    gc.disable()
    lines = text.splitlines()
    if not lines:
        return ""
    t = int(lines[0])
    pos = 1

    buckets = [[] for _ in range(1024)]
    guard = [-1]
    b2 = buckets + [guard]
    stopper = [].remove
    base_app = [bkt.append for bkt in buckets]
    b_app = base_app + base_app + [stopper] * 1024

    clear_list = list.clear
    join_zero = " 0 ".join
    int_fn = int
    map_fn = map
    list_fn = list
    dq = deque
    run_one = solve_one
    zeros_cache = [[0] * k for k in range(105)]
    out = []

    for grid_idx in range(t):
        if grid_idx:
            dq(map_fn(clear_list, buckets), maxlen=0)

        rc = lines[pos].split()
        r = int_fn(rc[0])
        c = int_fn(rc[1])
        pos += 1

        g = list_fn(map_fn(int_fn, join_zero(lines[pos : pos + r]).split()))
        pos += r
        g.extend(zeros_cache[c + 2])

        w = c + 1
        target = r * w - 2
        d0 = g[0]
        if target == 0:
            out.append(str(d0))
            continue

        t_cost = g[target]
        g[0] = 0
        g[target] = 2048

        b = d0 & 1023
        bucket = buckets[b]
        bucket.append(0)
        out.append(str(run_one(g, w, b, d0 - b, b2, b_app, bucket, guard) + t_cost))

    return "\n".join(out) + "\n"


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = os.listdir(in_dir)
    except FileNotFoundError:
        sys.stdout.write(solve_text(sys.stdin.read()))
        return

    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            out_path = os.path.join(out_dir, name[:-3] + ".out")
            with open(in_path, "r", encoding="ascii") as f:
                text = f.read()
            ans = solve_text(text)
            with open(out_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ans)


if __name__ == "__main__":
    main()
