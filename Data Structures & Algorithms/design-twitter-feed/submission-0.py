from collections import defaultdict
from heapq import nlargest

class Twitter:

    def __init__(self):
        self.user_tweets = defaultdict(list)
        self.user_followings = defaultdict(set)
        self.tweet_timecodes = defaultdict()
        self.time = 0 # increments by 1 per tweet

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.user_tweets[userId].append(tweetId)
        self.tweet_timecodes[tweetId] = self.time
        self.time += 1
        
    def getNewsFeed(self, userId: int) -> List[int]:
        following = self.user_followings[userId]
        users = set(following)
        users.add(userId)
        tweets = [self.user_tweets[user][::-1][:10] for user in users]
        tweets = sum(tweets, [])

        return nlargest(10, tweets, key=lambda tweet_id: self.tweet_timecodes[tweet_id])

        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_followings[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        following = self.user_followings[followerId]
        if followeeId in following:
            following.remove(followeeId)
