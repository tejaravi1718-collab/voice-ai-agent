URGENT = ["burning", "smoke", "spark", "electric shock", "gas leak",
          "jalne", "dhuan", "जलने", "धुआं"]
DO_NOT_CALL = ["do not call", "don't call", "stop calling",
               "call mat", "phone mat", "कॉल मत", "फोन मत"]

def _has(text, words):
    text = text.lower().replace("’", "'")
    return any(w in text for w in words)

def is_urgent(text):
    return _has(text, URGENT)

def is_do_not_call(text):
    return _has(text, DO_NOT_CALL)

VAGUE = ["maybe", "sometime", "not sure", "shayad", "शायद"]

def is_vague(text):
    return _has(text, VAGUE)

def asks_repair_cost(text):
    return (_has(text, ["repair", "theek", "ठीक", "मरम्मत"]) and
            _has(text, ["cost", "price", "charge", "how much", "kitna", "कितना", "खर्च"]))