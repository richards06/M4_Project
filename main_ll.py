from split_evens_odds import SplitEvensOdds

def main():
    lst = SplitEvensOdds()
    
    values = [5, 8, 3, 10, 7]
    for v in values:
        lst.insert_end(v)
        
    print("Original List:", lst)
    
    evens, odds = lst.split()
    
    print("Evens:", evens)
    print("Odds:", odds)
    print("Original list after split:", lst)
    
if __name__ == "__main__":
    main()