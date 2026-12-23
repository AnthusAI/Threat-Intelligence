Feature: The front page and the index pages have Machines on Machines' layout in Threat Intelligence's look
  Ryan, 2026-12-21: "use the index page layouts from Machines on Machines on both Threat Intelligence and Shipped". Papyrus's standard front layout composes the pages
  (web/pages/home.md, articles.md, posts.md); this site supplies its story plates, its labels, its side column and its theme. The editors' star ratings set how large a
  Story is drawn and for how long. These are specifications; this repository has no runner for them.

  Scenario: The front page opens with one large Story and its picture
    When I open "/"
    Then "Top articles" shows the best article: its picture, its section, its headline, its date and its summary
    And beside it are the brand card, the site's purpose and Check now (features/red-front-page.feature)
    And the lead shows even when every article is months old

  Scenario: The latest posts have a panel of their own, when there are posts
    When I open "/"
    Then the panel "Latest posts" lists the newest posts with small pictures and links to "/posts/"
    But with no posts published there is no panel, no heading and no gap

  Scenario: Every section is a front, the one with the best recent article first
    When I open "/"
    Then a section with a five-star article inside its display window draws it large, with four-star ones beside their pictures and the rest as briefs in a side column
    And a section whose articles are all outside their windows has its first article large and the rest as briefs, each with its picture
    And no article appears twice
    And no section heading has a bullet

  Scenario: The Articles and Posts pages have the same layout
    When I open "/articles/" or "/posts/"
    Then the page's name stands at the top as a headline
    And the sections follow as fronts

  Scenario: The site draws no front of its own
    Then web/hooks.py has no card hook, no front-drawing code and no script that fills a side column
    And no text is set below 14px
