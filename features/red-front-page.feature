Feature: Threat Intelligence looks like a front page on a day when something has happened
  Ryan, 2026-12-22: keep the heavy condensed headline face and the red, white and black; share the page layout with Machines on Machines. The design system is the artifact
  "Threat Intelligence design system". Anton sets headlines, IBM Plex Sans everything else, corners are square and red fields are flat. These are specifications; the rules
  that are plain functions of the text are also checked by tests/test_reader_hooks.py.

  Scenario: The name stands down the left edge of every page
    When I open "/", "/articles/" or an article at 1280 pixels wide
    Then "Threat" on red joined to "Intelligence" stands in a fixed column at the left edge, with the site icon above it as the link home
    And the section links run across the top
    When I open the same pages at 390 pixels wide
    Then the column is gone and the logo sits above the section links

  Scenario: The brand card fills the top right corner of the front page
    When I open "/" at 1280 pixels wide
    Then the stacked logo is flush with the top and right edges of the window, over the section links
    And under it come one sentence on what the site is for and then Check now
    And no other page has the brand card
    When I open "/" at 390 pixels wide
    Then the card is not shown and the page still has one first-level heading that names the publication

  Scenario: A section link leads to that section's place on the front page
    Given published articles in AI and AWS
    When I choose "AWS" on any page
    Then the front page opens at its AWS section
    And a section with no article of its own on the front page has no link

  Scenario: A section the newsroom adds has a readable name everywhere
    Given published articles in a new section stored as "threat-models"
    When I open "/", "/articles/" or one of those articles
    Then the section link, the section heading and the label on its stories all say "Threat Models", with no hyphen

  Scenario: The sections follow what the publication covers
    Ryan, 2026-12-23: one floating About Us section, and attacks on AI that sees, hears or moves are not Agents. The list follows a topic analysis of the accepted References.
    Then stories are filed under Agents, Physical AI, Models & Data, Incidents & Research, Cloud & Access, Gaming or About Us
    And each is written that way in the section links, the section headings and the labels on stories
    And About Us holds what were the Mission and Newsroom stories

  Scenario: A section with nothing featured still has one large story
    Given a section of three articles outside their display windows
    When I open "/"
    Then its first article is drawn large over two columns and the other two are small cards in the third
    And sections alternate between a picture over its words and a picture beside its words

  Scenario: Every picture is 16:9 and shown whole
    Then a lead, a card, a thumbnail, a story opening and a related story show the whole picture at every width
    And an article with a stored cover shows the cover
    And a cover with a day and a night version shows only the one for the theme in use
    And so does a picture inside a story, its opening picture included, when the theme follows the device as well as when the reader chose it
    And an article with none shows its flat plate from web/plates.py
    And an article with neither shows the publication's own plate

  Scenario: A story opens with its headline beside its picture
    Given an article with a plate
    When I open it at 1280 pixels wide
    Then the headline, summary, author and date stand on black in one column and the whole picture takes the other two
    And neither sets the height of the other
    When I open it at 390 pixels wide
    Then the headline comes first and the picture follows at full width

  Scenario: The picture a story starts with moves into the opening
    Given an article whose text starts with a picture
    When I open it
    Then that picture and its caption are in the opening and not repeated in the text

  Scenario: What to check now moves into the Check now box
    Given an article with paragraphs that start with "What to check now:"
    When I open it
    Then each of those paragraphs is one item in the red Check now box, in order, without the words "What to check now:"
    And the paragraphs are not repeated in the text
    And the Markdown copy of the article keeps them where the author wrote them
    When I open it at 390 pixels wide
    Then Check now follows the text of the story

  Scenario: A closing list of checks also moves into the box
    Given an article that ends with a heading "Checks to run this week" and a list
    When I open it
    Then each entry of the list is one item in the Check now box and the heading is not repeated in the text

  Scenario: A story with no checks has no box
    Given an article with neither
    When I open it
    Then there is no Check now box and no gap where it would be

  Scenario: The front page shows three checks from one story
    Given published articles, one of which has "checks" in its front matter
    When I open "/"
    Then Check now lists up to three of them, from the first such article in the front page's order, with a link to that article
    But when no article has "checks", the box shows the three kept in web/hooks.py while the story they come from is published
    And with neither there is no box

  Scenario: The theme is black on white by day and white on black by night
    Then System, Light and Dark in the footer work as before
    And red fields are the same red in both, and red words are a lighter red by night
    And by day the frame around the page is black and the top of a story is light grey with black words
    And by night the section links, the name column, the lower half of the brand card, the top of a story and the footer are dark grey, never white
    And no text is set below 14 pixels

  Scenario: The web icon is the publication's T and I everywhere
    When I open any public page or the newsroom
    Then the browser tab shows a white T on red beside a white I on black
    And saving the page to an iPhone or iPad home screen uses the same mark, at 180 pixels with no transparent corners
    And every icon address the pages name exists on the public site
