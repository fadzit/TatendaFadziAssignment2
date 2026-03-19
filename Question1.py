def find_teammates(n):
    print(f"Finding {n} teammates...")

def battle_royale():
    players = int(input("Enter number of players: "))   # Reads in the number of players
    find_teammates(3 - players)                         # Computes teammates still needed & calls find_teammates()
    print("Match starting . . .")                       # Prints "Match starting . . ."

def practice():
    desired_map = input("Enter desired map: ")          # Reads in a string representing the desired map
    print(f"Launching practice on {desired_map}")       # Prints "Launching practice on [desired map]"

def main():
    mode = input("Select game mode (br/practice): ")
    battle_royale() if mode == "br" else practice()

# Demonstration block
if __name__ == "__main__":
    print("Demo 1: Battle Royale mode")
    # Example run: type 'br' then '2'
    main()
    print("\nDemo 2: Practice mode")
    # Example run: type 'practice' then 'Poker'
    main()
