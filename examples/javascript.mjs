import { TruthSocialClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TruthSocialClient({ apiKey });

  const accountLookup = await client.accountLookup({ acct: "realDonaldTrump" });
  console.log("accountLookup", accountLookup);
  const instance = await client.instance({  });
  console.log("instance", instance);
