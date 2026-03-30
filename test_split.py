from split_evens_odds import SplitEvensOdds

lst = SplitEvensOdds()

for value in [5, 8, 3, 10, 7]:
    lst.insert_end(value)
    
print("Original List:", lst)

evens, odds = lst.split()

print("Evens:", evens)
print("Odds:", odds)
print("Original list after split:", lst)