import { PokeDataClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PokeDataClient({ apiKey });

  const search = await client.search({ q: "Charizard", limit: 3 });
  console.log("search", search);
  const tcgs = await client.tcgs({  });
  console.log("tcgs", tcgs);
