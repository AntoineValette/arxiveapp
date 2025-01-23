from ArXivExtract import getFeed, feedToArticles, printFeed

def test_printFeed(capfd):
    feed = getFeed(3)
    articles=feedToArticles(feed)

    s=""
    for article in articles:
        s=s+str(article)+"\n"

    printFeed(feed)

    # Capture the output printed to stdout.
    out, err = capfd.readouterr()
    assert out == s

def test_printFeed_empty(capfd):
    feed=[]
    printFeed(feed)

    # Capture the output printed to stdout.
    out, err = capfd.readouterr()
    assert out == ""