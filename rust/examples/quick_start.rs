use crawlora_pokedata::{Client, ModelPokedataSearchResponseDoc, PokedataSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .pokedata
        .search(PokedataSearchParams {
            q: Some("Charizard".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelPokedataSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
