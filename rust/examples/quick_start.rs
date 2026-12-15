use crawlora_truthsocial::{Client, ModelTruthsocialResponseDoc, TruthsocialAccountLookupParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .truthsocial
        .account_lookup(TruthsocialAccountLookupParams {
            acct: Some("realDonaldTrump".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelTruthsocialResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
