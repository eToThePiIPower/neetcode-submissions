from collections import defaultdict
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0: return False # fast return
        hand = sorted(hand)
        freqs = defaultdict(int)
        for card in hand: freqs[card] += 1
        
        for card in hand:
            if freqs[card] > 0: # otherwise stating card is used so we skip it
                for next_card in range(card, card + groupSize):
                    if freqs[next_card] == 0: return False
                    freqs[next_card] -= 1
        
        return True

