import { PokeDataClient } from "../src/index.js";

const client = new PokeDataClient({ apiKey: "test-key" });
void client.cardSales({"card_id": 1});
void client.request("pokedata-card-sales", {"card_id": 1});
const streamResponse: Promise<Response> = client.request("pokedata-card-sales", {"card_id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("pokedata-card-sales", {"card_id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.cardSales({"card_id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("pokedata-card-sales", {"card_id": 1, "page": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("pokedata-card-sales", {"card_id": 1}, { responseType: "text" });
void rawText;


void client.portfolios();
void client.request("pokedata-portfolios");
// @ts-expect-error The selected operation requires its documented params.
void client.cardSales();
