Feature: A reader can tell who wrote a story, can reach the publisher, and cannot list unpublished drafts
  Ryan, 2026-12-31, asked what would guarantee that Threat Intelligence fails. A security reader who learns late that AI wrote a story, who finds no way
  to report an error, or who can list every unfinished draft by adding "?drafts" to an address, stops trusting the publication. These are specifications;
  this repository has no runner for them.

  Scenario: Every story page says that AI wrote it
    When I open any article or post
    Then under the byline and dates I read "Researched and written by AI for Anthus AI Solutions."
    And the sentence is the same on every story, whoever the byline names

  Scenario: The footer of every page says the same and offers a way to reach the publisher
    When I open any page
    Then the footer says "Published by Anthus AI Solutions. Researched and written by AI for Anthus AI Solutions."
    And the footer has a link "Contact and corrections" to "https://anth.us/engage"

  Scenario: Unpublished drafts are not listed to visitors
    Given "urls.draftIndex" is false in web/projection.json
    When I open "/articles/?drafts" or "/papyrus-drafts.json"
    Then no draft is listed and the drafts file is not served
    But a draft still opens for a person who was sent its preview address
