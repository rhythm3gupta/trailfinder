import json
from clean import to_bool, to_float, strip_html, clean_hike, clean_all

with open("tests/fixtures/sample_things.json", "r") as file:
    sample = json.load(file)

def test_false_text_becomes_false():
    assert to_bool("false") is False

def test_empty_text_becomes_none():
    assert to_float("") is None

def test_strip_html_removes_tags():
    assert strip_html("<p>A 1.6-mile circuit.</p>\n<p>Easy</p>") == "A 1.6-mile circuit. Easy"

def test_clean_hike_keeps_front_country():
    assert clean_hike(sample[2]) is not None #front country hike is kept 

def test_clean_all():
    assert len(clean_all(sample)) == 4 #4 out of 7 records were kept after cleaning

def test_no_coordinates_is_skipped():
    assert clean_hike(sample[5]) is None