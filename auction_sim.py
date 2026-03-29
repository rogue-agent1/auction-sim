#!/usr/bin/env python3
"""Auction simulator — English, Dutch, sealed-bid, Vickrey."""
import sys, random

class Bidder:
    def __init__(self, name, valuation): self.name, self.valuation = name, valuation

def english_auction(bidders, start=0, increment=1):
    price, active = start, list(bidders)
    winner = None
    while len(active) > 1:
        still_in = [b for b in active if b.valuation >= price + increment]
        if len(still_in) <= 1:
            winner = still_in[0] if still_in else active[0]
            break
        active = still_in; price += increment
    if not winner: winner = active[0]
    return {"winner": winner.name, "price": price, "type": "english"}

def vickrey_auction(bidders):
    sorted_b = sorted(bidders, key=lambda b: b.valuation, reverse=True)
    return {"winner": sorted_b[0].name, "price": sorted_b[1].valuation, "type": "vickrey"}

def sealed_first(bidders):
    sorted_b = sorted(bidders, key=lambda b: b.valuation, reverse=True)
    return {"winner": sorted_b[0].name, "price": sorted_b[0].valuation, "type": "sealed_first"}

def dutch_auction(bidders, start=100, decrement=1):
    price = start
    while price > 0:
        takers = [b for b in bidders if b.valuation >= price]
        if takers:
            winner = max(takers, key=lambda b: b.valuation)
            return {"winner": winner.name, "price": price, "type": "dutch"}
        price -= decrement
    return None

def main():
    if len(sys.argv) < 2: print("Usage: auction_sim.py <demo|test>"); return
    if sys.argv[1] == "test":
        bs = [Bidder("A", 50), Bidder("B", 80), Bidder("C", 60)]
        e = english_auction(bs, start=10, increment=5)
        assert e["winner"] == "B"; assert e["price"] <= 80
        v = vickrey_auction(bs)
        assert v["winner"] == "B"; assert v["price"] == 60  # second-highest
        s = sealed_first(bs)
        assert s["winner"] == "B"; assert s["price"] == 80
        d = dutch_auction(bs, start=100, decrement=5)
        assert d["winner"] == "B"
        # Single bidder
        r = english_auction([Bidder("X", 100)])
        assert r["winner"] == "X"
        print("All tests passed!")
    else:
        bs = [Bidder("Alice", 75), Bidder("Bob", 90), Bidder("Carol", 60)]
        for fn in [english_auction, vickrey_auction, sealed_first]:
            r = fn(bs) if fn != english_auction else fn(bs, 10, 5)
            print(f"  {r['type']}: winner={r['winner']}, price={r['price']}")

if __name__ == "__main__": main()
