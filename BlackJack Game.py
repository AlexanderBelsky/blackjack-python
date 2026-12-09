import random
class Game:
    def __init__(self):
        games_played = 0
        self.deck = Deck()
        self.player = Player("Player")
        self.dealer = Dealer()



    def gameui(self):
        for num in range(2):
            self.player.draw_card(self.deck.deal_card())
            self.dealer.draw_card(self.deck.deal_card())

        print(self.player)
        self.player.score_cards()
        print(f"Total score is: {self.player.score}")
        print(self.dealer)
        is_running = True
        while is_running:
            choice = str(input("Do you want to hit or stand?\n: ")).lower()
            if choice == "hit":
                self.player.draw_card(self.deck.deal_card())

                if self.player.score > 21:
                    print("BUST! You went over 21!")
                    is_running = False

                print(f"Total score is: {self.player.score}")
                print(self.dealer.reveal())
            elif choice == "stand":
                self.player.score_cards()
                self.dealer.score_cards()
                if self.player.score > 21:
                    is_running = False
                elif self.player.score > self.dealer.score:
                    print("Congrats! You've won!")
                    is_running = False
            else:
                print("Double check your spelling, must be spelled exactly hit or stand, ignoring capitalization")




class Deck:
    def __init__(self):
        ranks = [2, 3, 4, 5, 6, 7, 8, 9, 10, "Ace", "Queen", "Jack", "King"]
        suits = ["Spades", "Clubs", "Hearts", "Diamonds"]
        self.deck = [(rank, suit) for rank in ranks for suit in suits]
        random.shuffle(self.deck)

    def __str__(self):
        if len(self.deck) <= 0:
            return f"NO CARDS LEFT!"
        return f"{len(self.deck)} cards"

    def deal_card(self):
        if len(self.deck) > 0:
            card = self.deck.pop()
            return card

class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.score = 0

    def __str__(self):
        return_string = f"{self.name}'s hand is \n"
        for card in range(len(self.hand)):
            return_string += str(self.hand[card][0]) + " of " + self.hand[card][1] + "\n"


        return return_string

    def draw_card(self, card):
        self.hand.append(card)
        self.score_cards()

    def score_cards(self):
        self.score = 0
        acecounter = 0
        for card in range(len(self.hand)):
            if self.hand[card][0] in ("Queen", "Jack", "King"):
                self.score += 10
            elif self.hand[card][0] == "Ace":
                    acecounter += 1
                    self.score += 11
            else:
                self.score+= self.hand[card][0]


        while acecounter > 0 and self.score > 21:
            acecounter -= 1
            self.score -= 10




        return self.score


class Dealer(Player):
    def __init__(self):
        super().__init__("Dealer")

    def __str__(self):
        return f"{self.name}'s visible hand is a {str(self.hand[0][0])} of {self.hand[0][1]}\n "

    def reveal(self):
        return_string = ""
        for card in range(len(self.hand)):
            return_string += str(self.hand[card][0]) + " of " + self.hand[card][1] + "\n"
        return return_string







def main():
    game = Game()
    game.gameui()



if __name__ == "__main__":
    main()

