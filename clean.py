#helper functions for cleaning data 
from bs4 import BeautifulSoup

def to_bool(text):   #converts text to boolean
    if text== "true":
        return True 
    if text == "false":
        return False
    return None

def to_float(text):   #converts text to float value
    try:
        return float(text)
    except ValueError:
        return None

def strip_html(text): 
    data = BeautifulSoup(text, "html.parser").get_text(" ")   #removes html tags and returns text
    info = " ".join(data.split()) #removes extra spaces 
    return info

if __name__ == "__main__":
    print(to_bool("true"), to_bool("false"), to_bool(""))
    print(to_float("38.593098"), to_float(""))
    print(strip_html("<p>A 1.6-mile circuit.</p>\n<p>Easy</p>"))
    print(repr(strip_html("")))