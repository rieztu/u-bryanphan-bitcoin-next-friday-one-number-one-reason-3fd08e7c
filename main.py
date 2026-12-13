import os

LINE = (
    "BTC $50,850 on Friday, December 18: crowded shorts after the "
    "midweek flush leave no sellers left, so any spot dip-buying into "
    "thin pre-Christmas liquidity triggers a forced squeeze into quad witching."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
