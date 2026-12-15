require_relative "lib/crawlora/truthsocial/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-truthsocial"
  spec.version = Crawlora::Truthsocial::VERSION
  spec.summary = "Truth Social API client for Crawlora (13 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Truth Social API. Access public accounts, posts, group timelines, video, and live-show discovery. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-truthsocial", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
