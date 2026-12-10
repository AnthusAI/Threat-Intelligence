Feature: Sections are reader jobs; threat types are Concepts
  The newsroom files each piece under a reader-job section. The threat taxonomy is carried by Concepts, so a threat type is never also a section.

  Scenario: The five sections
    Given projection.json lists the sections threat-models, risk-assessment, intelligence, trends and newsroom
    And corpora/papyrus-newsroom-sections.yml describes the same five sections
    Then the retired sections ai, aws, azure, gaming and mission have no listing pages
    And no redirect rule sends their old addresses anywhere

  Scenario: The newsroom section keeps its address
    Then the newsroom section is served under /inside-the-newsroom/
