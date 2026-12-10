Feature: Merge to main deploys once, after green CI
  Amplify builds only deploy. GitHub Actions runs the checks, and a green push to main starts the one Amplify job.

  Scenario: Merge to main deploys once, after green CI
    Given Amplify auto-build is off on the main branch of app d12wnrx15qbcc2
    When a commit is pushed to main and the CI job passes
    Then the deploy job assumes the threat-intelligence-github-deploy role through GitHub OIDC
    And it starts exactly one Amplify release job for that commit
    And a failing CI job starts no Amplify job

  Scenario: Develop is the integration branch and a release to main deploys
    Given the develop branch is where Papyrus bump pull requests and site changes land
    When the Release PR workflow opens a develop to main pull request after a Papyrus bump
    Then auto-merge waits for the ci check that the main ruleset requires and for the synth check on main
    And the merge dispatches the CI and deploy workflow on main, which deploys like a push
    And a pull request to develop runs CI only and deploys nothing

  Scenario: A Papyrus release reaches the site by a bump pull request
    Given a newer Papyrus release is on both PyPI and npm
    When the Bump Papyrus workflow runs
    Then it opens a chore: bump Papyrus pull request against develop with amplify.yml regenerated
    And a bump that would add more than one index to a table is a draft
