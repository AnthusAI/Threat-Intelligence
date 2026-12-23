Feature: Theme-aware posts feed home
  The public reader is a theme-aware posts feed whose native medium is
  flat story plates. Editions are off: the home page is the feed of
  published posts, and there are no edition date pages and no archive.

  Scenario: The reader chooses a theme once and keeps it
    Given a reader opens any public page for the first time
    Then the page follows the operating system light or dark setting
    When the reader picks Light, Dark or System in the footer
    Then the choice is stored under "anthus-threat-intelligence-theme"
    And every public page opens in that theme without a flash of the other one

  Scenario: The feed lists the publication's published articles
    Given the publication's published items are of type "article"
    When a reader opens the home page
    Then every published article appears in the feed
    And opening one shows its own page

  Scenario: A post has its own page
    When a reader opens a post from the feed
    Then the post uses the same name column, section links, footer and theme tokens as the feed
    And the name column links back to the home page

  Scenario: Editions are off
    When a reader requests an edition date page or the archive
    Then the site answers that the page does not exist
    And the header and footer offer no edition or archive link

  Scenario: Old addresses are not redirected
    Given the site declares no redirect rules in projection.json
    When a visitor opens /settings or /icon.png
    Then the page is not found
