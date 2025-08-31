import logging
import pandas as pd
import tweepy

logger = logging.getLogger(__name__)

class TwitterScraper:
    def __init__(self, bearer_token: str, query: str, limit: int = 50):
        """
        Twitter scraper using Tweepy + Twitter API v2.
        
        Args:
            bearer_token (str): Your Twitter API Bearer Token.
            query (str): Search query (e.g., "#nifty50 OR #sensex").
            limit (int): Number of tweets to fetch (max 100 per request).
        """
        self.client = tweepy.Client(bearer_token=bearer_token, wait_on_rate_limit=True)
        self.query = query
        self.limit = min(limit, 100)  # Twitter caps results per call

    def scrape(self) -> pd.DataFrame:
        """Fetch tweets and return as DataFrame."""
        try:
            logger.info(f"🔍 Fetching tweets for query: {self.query}")
            
            response = self.client.search_recent_tweets(
                query=self.query,
                max_results=self.limit,
                tweet_fields=["created_at", "text", "lang"],
            )

            if not response.data:
                logger.warning("⚠️ No tweets found from Twitter API.")
                return pd.DataFrame(columns=["date", "content", "lang"])

            tweets = [
                {
                    "date": tweet.created_at,
                    "content": tweet.text,
                    "lang": tweet.lang,
                }
                for tweet in response.data
            ]

            df = pd.DataFrame(tweets)
            logger.info(f"✅ Collected {len(df)} tweets from Twitter API")
            return df

        except Exception as e:
            logger.error(f"❌ Tweepy scraping failed: {e}")
            return pd.DataFrame(columns=["date", "content", "lang"])
