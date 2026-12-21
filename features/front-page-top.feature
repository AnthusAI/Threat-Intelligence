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

  Scenario: The header floats over the masthead and leaves the top-right corner clear
    When I open "/" in a browser 1440 pixels wide
    Then the brand, Posts, Log in and the theme switch are in one row at the top left
    And none of them overlaps the web's top-right corner

  Scenario: On a phone the header keeps the brand, the theme switch and the menu
    When I open "/" in a browser 390 pixels wide
    Then the brand, the theme switch and the Menu button are shown over the masthead
    And the wordmark is not covered by them

  Scenario: The page actions follow the masthead
    When I open "/"
    Then Copy Markdown and More are the first thing after the masthead, and nothing sits above the masthead

  Scenario: Article pages keep the header bar and the page actions in the flow
    When I open an article page
    Then the header bar is above the article, followed by the page actions

  Scenario: The front page features by age and quality, and orders its sections by their best Story
    Given a five-star Story and four-star Stories inside their display windows
    When I open "/"
    Then the section holding the five-star Story is first and shows it as the lead
    And four-star Stories are features and every other Story is a brief
    And no star rating or "accepted automatically" label appears on the page
