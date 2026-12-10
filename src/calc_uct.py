#!/usr/bin/python3
"""
Calculate UCT.
"""

import math
import argparse

def calc_utc(wins, visits, available, temperature):

    # Win rate calculated for the decision maker
    # (= active player in parent node)
    win_rate = wins / visits
    print(f"win_rate: {win_rate:.3f}")
    bonus = (temperature * math.sqrt(math.log(available) / visits))
    print(f"bonus: {bonus:.3f}")

    return win_rate + bonus

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--wins', '-w', type=float,
                        help="wins accumulated in this child node.")
    parser.add_argument('--visits', '-v', type=int,
                        help="number of visits to this child node.")
    parser.add_argument('--available', '-a', type=int,
                        help="number of times this child node was available as legal play.")
    parser.add_argument('--temp', '-t', default=0.7, type=float,
                        help="temperature.")
    args = parser.parse_args()

    utc = calc_utc(args.wins, args.visits, args.available, args.temp)
    print(f"UTC = {utc:.3f}")
