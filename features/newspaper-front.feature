Feature: The front page and the index pages have Machines on Machines' layout in Threat Intelligence's look
  Ryan, 2026-12-21: "use the index page layouts from Machines on Machines on both Threat Intelligence and Shipped". Papyrus's standard front layout composes the pages
  (web/pages/home.md, articles.md, posts.md); this site supplies its line drawings, its labels, its side column and its theme. The editors' star ratings set how large a
  Story is drawn and for how long. These are specifications; this repository has no runner for them.

  Scenario: The front page opens with one large Story and its picture
    When I open "/"
    Then under the masthead "Top articles" shows the best article: its drawing on the dot grid, its section, its headline, its date and its summary
    And beside it is the list of sections, each with its number of articles and a link to its place on the page, with the publication's web under it
    And the lead shows even when every article is months old

  Scenario: The latest posts have a panel of their own, when there are posts
    When I open "/"
    Then the panel "Latest posts" lists the newest posts with small pictures and links to "/posts/"
    But with no posts published there is no panel, no heading and no gap

  Scenario: Every section is a front, the one with the best recent article first
    When I open "/"
    Then a section with a five-star article inside its display window draws it large, with four-star ones beside their pictures and the rest as briefs in a side column
    And a section whose articles are all outside their windows is a row of briefs, each with its drawing
    And no article appears twice
    And no section heading has a bullet

  Scenario: Every article has a picture
    Then an article with a stored cover shows the cover
    And an article with none shows its line drawing from web/pictograms.py
    And an article with neither shows the publication's web on the dot grid

  Scenario: The Articles and Posts pages have the same layout
    When I open "/articles/" or "/posts/"
    Then the page's name stands in the masthead beside the web, with nothing above it
    And the sections follow as fronts

  Scenario: The site draws no front of its own
    Then web/hooks.py has no card hook, no front-drawing code and no script that fills a side column
    And no text is set below 14px
