# Solution to Find Preposition

quote = """Success is no accident. It is hard work, perseverance, learning, studying, sacrifice and most of all, love of what you are doing or learning to do."""
prep = {"as", "but", "by", "for", "in", "of", "on", "to", "with"}


def find_prep(p_quote):
    words = p_quote.split()
    # a list has no intersection() method, so call it on the set:
    # words.intersection(prep)  -> AttributeError
    preps_used = prep.intersection(words)
    return preps_used


print(find_prep(quote))
