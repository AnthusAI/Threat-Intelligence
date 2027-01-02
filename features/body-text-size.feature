Feature: Summaries on index pages are the size of an article's text
  Ryan, 2027-01-02: the body text on index pages must be the height it is on article pages, where it is correct. One pair of properties in web/css/site-theme.css holds the
  size and the line height, and Papyrus sizes every summary from it. tests/test_body_text_size.py checks that the stylesheet gives summaries no size of their own.

  Scenario: A reader moves from an index page to an article
    Given published articles of every star rating
    When I open "/", "/articles/" and an article at 390 and at 1280 pixels wide
    Then every summary on the index pages has the font size and the line height of the article's paragraphs
    And each story's headline is larger than its summary
