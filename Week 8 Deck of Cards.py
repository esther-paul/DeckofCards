# Esther Paul
# CIS261 DeckofCards
# August 21, 2025
import random
class Card:
    def __init__(self,rank, suit):
        self.rank=rank
        self.suit=suit

    def __str__(self):
        return f"{self.rank} of {self.suit}"


class Deck:
    def __init__(self):
        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        self.deck = [Card(rank, suit) for suit in suits for rank in ranks]

    def shuffle(self):
        random.shuffle(self.deck)
    
   
    def deal(self, num_cards):
        dealt_cards = []
        for _ in range(num_cards):
            if len(self.deck) > 0:
                dealt_cards.append(self.deck.pop(0))  # pop from top
        return dealt_cards
    
    def count_cards(self):
        return len(self.deck)


def main():
    print("Card Dealer \n")

    deck = Deck()
    deck.shuffle()
    print(f"I have shuffled a deck of {deck.count_cards()} cards.\n")
  
    hand = deck.deal(int(input("How many cards Would You like?: ")))
    
    print("\n Here are your cards:")
    
    for card in hand:
        print(card)   

    print(f"\n There are {deck.count_cards()} cards left in the deck.")

if __name__ == "__main__":
    main()