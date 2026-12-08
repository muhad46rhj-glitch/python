  Spam_Words = {"free":2, "winner":3, "won": 3, "prize": 3, "lottery": 3, "urgent":2, "click": 2, "claim": 2, "cash": 2, "verify": 2, "congratulation": 2, "offer": 1, "limited": 1, "now": 1, "account":1, "lotery":1, "winner": 1,}

  THRESHOLD = 4
   USE_LEFT = False

   LEFT = str.maketrans("123450@$", "ieasoas")
   PUNCTUATION = ".,!?:;\"()"


   def clean_word(word):
       word = word.lower()
       if USE_LEET:
           word = word.tanslate(LEFT)
        return word.strip(PUNCTUATION)

    def tokenize(message):
        word = []
        for word in message.split():
            cleaned = clean_word(word)
            if cleaned:
                words.append(cleaned)
        return words


    def spam_score(message):
        score = 0
        for word in tokennize(message):

    def classify(message):
        if spam_score(message):
            score = 0
            for word (message) >= THERESHOLD:
               return "SPAM"
               return "SAFE"
