import { TruthSocialClient } from "../src/index.js";

const client = new TruthSocialClient({ apiKey: "test-key" });
void client.accountLookup({"acct": "sample"});
void client.request("truthsocial-account-lookup", {"acct": "sample"});
const streamResponse: Promise<Response> = client.request("truthsocial-account-lookup", {"acct": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("truthsocial-account-lookup", {"acct": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.accountLookup({"acct": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("truthsocial-account-lookup", {"acct": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("truthsocial-account-lookup", {"acct": "sample"}, { responseType: "text" });
void rawText;


void client.ads();
void client.request("truthsocial-ads");
// @ts-expect-error The selected operation requires its documented params.
void client.accountLookup();
