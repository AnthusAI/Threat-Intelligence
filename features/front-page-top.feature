Feature: The web touches the top of the front page
  The masthead's network drawing sits at the top-right edge of the viewport, as it did before Papyrus's standard page elements arrived (Ryan, 2026-12-21).
  Nothing is stacked above it: the skip link shows only on keyboard focus, the header floats over the masthead's empty top-left, and the page actions sit under the masthead.
  Pages without a masthead keep the header bar in the flow. These are specifications; this repository has no runner for them.

  Scenario: The web reaches the top and right edges of the viewport
    When I open "/" in a browser 1440 pixels wide
    Then the masthead web's top edge is at the top of the viewport
    And the page has no margin around it

  Scenario: The skip link is hidden until it has keyboard focus
    When I open "/" and have not pressed a key
    Then the skip link is not visible
    When I press Tab
    Then the skip link is visible and links to "#main"

  Scenario: There is no header bar; the brand, Posts, Log in and the theme switch are in the footer
    When I open "/" or an article page
    Then no header bar is above the page
    And the footer holds the brand link to "/", Posts, Log in and the system, light and dark theme switch

  Scenario: Nothing overlaps the web in the top-right corner at any width
    When I open "/" at 375, 768, 1024 and 1440 pixels wide
    Then no text or control overlaps the web, and below 820 pixels the title starts under the web's octagon

  Scenario: The page actions follow the masthead
    When I open "/"
    Then Copy Markdown and More are the first thing after the masthead, and nothing sits above the masthead

  Scenario: An article names its type and keeps a way home
    When I open an article page
    Then its kicker says "Article", and "Back to the feed" and the footer brand link lead home

  Scenario: The front page features by age and quality, and orders its sections by their best Story
    Given a five-star Story and four-star Stories inside their display windows
    When I open "/"
    Then the section holding the five-star Story is first and shows it as the lead
    And four-star Stories are features and every other Story is a brief
    And no star rating or "accepted automatically" label appears on the page
