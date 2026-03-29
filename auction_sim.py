#!/usr/bin/env python3
"""auction_sim: Auction mechanism simulations (English, Dutch, Vickrey, sealed-bid)."""
import random, sys

class Bidder:
    def __init__(self, name, valuation):
        self.name = name; self.valuation = valuation

def english_auction(bidders, reserve=0, increment=1):
    price = reserve
    active = list(bidders)
    winner = None
    rounds = 0
    while len(active) > 1:
        rounds += 1
        new_active = [b for b in active if b.valuation >= price + increment]
        if len(new_active) <= 1:
            if new_active:
                winner = new_active[0]
                price = price + increment
            elif active:
                winner = max(active, key=lambda b: b.valuation)
            break
        active = new_active
        price += increment
    if winner is None and active:
        winner = active[0]
    return {"winner": winner.name if winner else None, "price": price, "rounds": rounds}

def vickrey_auction(bidders, reserve=0):
    valid = [b for b in bidders if b.valuation >= reserve]
    if not valid: return {"winner": None, "price": 0}
    valid.sort(key=lambda b: -b.valuation)
    winner = valid[0]
    price = valid[1].valuation if len(valid) > 1 else reserve
    return {"winner": winner.name, "price": price}

def sealed_bid(bidders, reserve=0):
    valid = [b for b in bidders if b.valuation >= reserve]
    if not valid: return {"winner": None, "price": 0}
    winner = max(valid, key=lambda b: b.valuation)
    return {"winner": winner.name, "price": winner.valuation}

def dutch_auction(bidders, start_price, decrement=1):
    price = start_price
    while price > 0:
        takers = [b for b in bidders if b.valuation >= price]
        if takers:
            winner = max(takers, key=lambda b: b.valuation)
            return {"winner": winner.name, "price": price}
        price -= decrement
    return {"winner": None, "price": 0}

def test():
    bidders = [Bidder("A", 100), Bidder("B", 80), Bidder("C", 60)]
    # English
    r1 = english_auction(bidders, reserve=0, increment=5)
    assert r1["winner"] == "A"
    assert r1["price"] <= 100
    # Vickrey (second-price)
    r2 = vickrey_auction(bidders)
    assert r2["winner"] == "A"
    assert r2["price"] == 80  # Second highest bid
    # Sealed (first-price)
    r3 = sealed_bid(bidders)
    assert r3["winner"] == "A"
    assert r3["price"] == 100
    # Dutch
    r4 = dutch_auction(bidders, start_price=120, decrement=5)
    assert r4["winner"] == "A"
    assert r4["price"] == 100
    # Reserve not met
    r5 = vickrey_auction(bidders, reserve=200)
    assert r5["winner"] is None
    # Single bidder
    r6 = vickrey_auction([Bidder("X", 50)], reserve=0)
    assert r6["winner"] == "X"
    assert r6["price"] == 0  # No second bidder
    print("All tests passed!")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test": test()
    else: print("Usage: auction_sim.py test")
