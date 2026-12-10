Feature: Index pages are newspaper fronts drawn by Papyrus core
  The editors' star ratings set how large a Story is drawn and for how long. Core draws the front (papyrus-front markup); Threat Intelligence supplies only its brand.

  Scenario: The home shows a front for each section
    Given the home page includes the sections listing with prominence "group"
    Then each section group shows its lead and features in a main column
    And its other Stories are briefs in a side column
    And no text is set below 14px

  Scenario: Section pages are fronts too
    Given listings.prominence is set in projection.json
    Then a section page draws its lead and features in the main column with briefs beside them
    And an unrated site draws exactly the page it drew before

  Scenario: The site draws no front of its own
    Then web/hooks.py has no front-drawing code and no script that fills a side column
