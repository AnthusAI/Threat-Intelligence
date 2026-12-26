import { defineSite } from "@anthusai/papyrus/define-site";
import { threatIntelligenceBrand } from "./publication/brand";

const legacyCognitoDomainPrefix = "papyrus-threat-intelligence";
const legacyRedirectUrls = [
  "https://main.dzefa11i80jyq.amplifyapp.com/newsroom",
  "https://main.dzefa11i80jyq.amplifyapp.com/",
  "http://localhost:3001/",
  "https://threat-intelligence.anth.us/",
  "https://threat-intelligence-staging.anth.us/",
];

function readNonEmptyEnvironmentValue(name: string): string | undefined {
  const value = process.env[name]?.trim();
  return value ? value : undefined;
}

const cognitoDomainPrefixFromEnvironment = readNonEmptyEnvironmentValue("PAPYRUS_COGNITO_DOMAIN_PREFIX");
const applyCognitoDomainPrefixFromEnvironment = readNonEmptyEnvironmentValue("PAPYRUS_APPLY_COGNITO_DOMAIN_PREFIX");
const redirectUrlsFromEnvironment = readNonEmptyEnvironmentValue("PAPYRUS_OAUTH_REDIRECT_URLS");

export const resolvedAuthConfiguration = {
  cognitoDomainPrefix: cognitoDomainPrefixFromEnvironment ?? legacyCognitoDomainPrefix,
  applyCognitoDomainPrefix:
    applyCognitoDomainPrefixFromEnvironment === undefined
      ? true
      : applyCognitoDomainPrefixFromEnvironment === "true",
  redirectUrls: redirectUrlsFromEnvironment
    ? redirectUrlsFromEnvironment.split(",").map((url) => url.trim()).filter((url) => url.length > 0)
    : legacyRedirectUrls,
};

const revalidateSecretParameterIsConfigured = (process.env.PAPYRUS_REVALIDATE_SECRET_PARAMETER ?? "").trim().startsWith("/");

export default defineSite({
  brands: [threatIntelligenceBrand],
  defaultBrand: "threat-intelligence",
  backend: {
    revalidateBaseUrl: revalidateSecretParameterIsConfigured ? "https://threat-intelligence.anth.us" : undefined,
    brandId: "threat-intelligence",
    auth: resolvedAuthConfiguration,
    agents: {
      // The NAME of the SSM parameter holding the model key; the same name its hn publication carries. A name is not a secret.
      openAiKeyParameter: "/amplify/shared/d12wnrx15qbcc2/OPENAI_API_KEY",
    },
    publication: {
      kind: "s3-projection",
      staticDir: "web",
      reprojectOnDeploy: true,
      edgeDistributionArn: "arn:aws:cloudfront::712236451410:distribution/E20NJAIXZ1WKWD",
    },
    features: {
      consoleResponder: false,
      inboundEmail: false,
      slack: false,
      storageBackups: false,
    },
  },
});
