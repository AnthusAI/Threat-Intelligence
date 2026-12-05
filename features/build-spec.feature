Feature: The Amplify build runs the same steps as every Papyrus site
  Right after the backend deploys, the Amplify build registers the procedures (`papyrus procedures seed-required`), applies the agent
  definitions (`papyrus agents apply`) and reconciles the schedule group (`papyrus agents schedules --site <brand id>`). Papyrus generates
  that backend phase (`npx papyrus-infra print-buildspec --site infra/site.json --app cms-production`); this site keeps its owning-app guard
  first and regenerates the phase at every Papyrus bump.

  Scenario: The build registers procedures, applies agents and reconciles schedules, in that order, after the backend deploys
    Then "amplify.yml" runs these commands in order
      | command                                            |
      | npx papyrus-infra backend-deploy                   |
      | papyrus procedures seed-required                   |
      | papyrus agents apply                               |
      | papyrus agents schedules --site threat-intelligence |

  Scenario: The build installs the Papyrus CLI at the version the site pins
    Then the CLI version in "amplify.yml" equals "papyrusVersion" in "infra/site.json"
