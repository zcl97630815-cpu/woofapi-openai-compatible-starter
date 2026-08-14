import argparse


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate success rate and cost per successful AI workflow."
    )
    parser.add_argument("--total-cost", type=float, required=True)
    parser.add_argument("--successful", type=int, required=True)
    parser.add_argument("--attempted", type=int, required=True)
    parser.add_argument("--retries", type=int, default=0)
    args = parser.parse_args()

    if args.total_cost < 0:
        parser.error("--total-cost must be zero or greater")
    if args.attempted <= 0:
        parser.error("--attempted must be greater than zero")
    if args.successful <= 0:
        parser.error("--successful must be greater than zero")
    if args.successful > args.attempted:
        parser.error("--successful cannot exceed --attempted")
    if args.retries < 0:
        parser.error("--retries must be zero or greater")

    success_rate = args.successful / args.attempted
    cost_per_success = args.total_cost / args.successful
    retries_per_attempt = args.retries / args.attempted

    print(f"Success rate: {success_rate:.2%}")
    print(f"Cost per successful workflow: {cost_per_success:.4f}")
    print(f"Retries per attempted workflow: {retries_per_attempt:.4f}")


if __name__ == "__main__":
    main()

