#Dwayne Streeter
#CIS261
#DeckofCards

import random
#Card class with rank and suit
class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
    def __str__(self):
        return f"{self.rank} of {self.suit}"

#Deck class
class Deck:
        def __init__(self):
            ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
            suits = ['Clubs', 'Diamonds', "Hearts", "Spades"]
            self.deck = [Card(rank, suit) for suit in suits for rank in ranks]
        def shuffle(self):
            random.shuffle(self.deck)

        def deal(self, num):
            dealt_cards = self.deck[:num]
            self.deck = self.deck[num:]
            return dealt_cards

        def count(self):
            return len(self.deck)
   #Main Program
def main():
    print("Card Dealer")
    deck = Deck()
    deck.shuffle()
    print("\nI have shuffled a deck of 52 cards.")

    try:
        num = int(input("How many cards would you like?: "))
        print("\nHere are you cards:")
        for card in deck.deal(num):
            print(card)
        print(f"\nThere are {deck.count()} cards left in the deck.\n")
        print("Good Luck!")
        input("Press any key to continue...")
    except ValueError:
        print("Please enter a valid number.")
if __name__ == "__main__":
    main()