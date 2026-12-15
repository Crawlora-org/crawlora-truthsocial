require "json"
require "net/http"
require "uri"

module Crawlora
  module Truthsocial
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"truthsocial-account-lookup": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-account-lookup", "method": "GET", "params": [{"description": "Truth Social username, such as realDonaldTrump (a leading @ is ignored).", "in": "query", "name": "acct", "required": true, "type": "string"}], "path": "/truthsocial/account/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "acct", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-account-statuses": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-account-statuses", "method": "GET", "params": [{"description": "Numeric Truth Social account id (from truthsocial_account_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Leave out replies when true (the profile's Truths tab).", "in": "query", "name": "exclude_replies", "type": "boolean"}, {"description": "Only replies when true (the profile's Replies tab).", "in": "query", "name": "only_replies", "type": "boolean"}, {"description": "Only posts with media attachments when true (the profile's Media tab).", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Only the account's pinned posts when true.", "in": "query", "name": "pinned", "type": "boolean"}, {"description": "Sent as true by the profile page; it does not change the posts a signed-out reader sees.", "in": "query", "name": "with_muted", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}], "path": "/truthsocial/account/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "exclude_replies", "type": "boolean"}, {"in": "query", "name": "only_replies", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "pinned", "type": "boolean"}, {"in": "query", "name": "with_muted", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-ads": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-ads", "method": "GET", "params": [{"description": "Ad zone of a feed, from the ad_zone field of truthsocial_account_statuses; omit for the general set.", "in": "query", "maximum": 100000000, "minimum": 1, "name": "zone", "type": "integer"}], "path": "/truthsocial/ads", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "zone", "type": "integer"}], "security": ["ApiKeyAuth"]}, "truthsocial-group-lookup": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-group-lookup", "method": "GET", "params": [{"description": "Group slug from the group's URL, such as news.", "in": "query", "name": "slug", "required": true, "type": "string"}], "path": "/truthsocial/group/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-group-timeline": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-group-timeline", "method": "GET", "params": [{"description": "Numeric group id (the id field of truthsocial_group_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Only the group's pinned posts when true.", "in": "query", "name": "pinned", "type": "boolean"}, {"description": "Only posts with media attachments when true (the group's Media tab).", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Number of posts, 1 to 20 (upstream default 20).", "in": "query", "maximum": 20, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/truthsocial/group/timeline", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "pinned", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "truthsocial-instance": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-instance", "method": "GET", "params": [], "path": "/truthsocial/instance", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "truthsocial-landing-statuses": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-landing-statuses", "method": "GET", "params": [], "path": "/truthsocial/landing/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "truthsocial-oembed": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-oembed", "method": "GET", "params": [{"description": "Public URL of a post in the form https://truthsocial.com/@user/<post id>, such as https://truthsocial.com/@realDonaldTrump/117743183635170489.", "in": "query", "name": "url", "required": true, "type": "string"}, {"description": "Maximum embed width in pixels (upstream default 600).", "in": "query", "maximum": 4000, "minimum": 1, "name": "maxwidth", "type": "integer"}, {"description": "Maximum embed height in pixels.", "in": "query", "maximum": 4000, "minimum": 1, "name": "maxheight", "type": "integer"}], "path": "/truthsocial/oembed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "maxwidth", "type": "integer"}, {"in": "query", "name": "maxheight", "type": "integer"}], "security": ["ApiKeyAuth"]}, "truthsocial-status": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-status", "method": "GET", "params": [{"description": "Numeric Truth Social post id (from an account's posts or the landing feed).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/truthsocial/status", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-subscription-plans": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-subscription-plans", "method": "GET", "params": [], "path": "/truthsocial/subscription/plans", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "truthsocial-tv-live-shows": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-tv-live-shows", "method": "GET", "params": [], "path": "/truthsocial/tv/live-shows", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "truthsocial-video": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-video", "method": "GET", "params": [{"description": "external_video_id of a video media attachment (from truthsocial_status, truthsocial_account_statuses or truthsocial_video_statuses), such as v7hblnm.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/truthsocial/video", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-video-statuses": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-video-statuses", "method": "GET", "params": [{"description": "Feed to read: global (the site-wide video feed, the default), account:<account id> (one account's videos) or group:<group id> (one group's videos).", "in": "query", "name": "source", "type": "string"}, {"description": "Return the video after this post id; pass the id of the previous result.", "in": "query", "name": "max_id", "type": "string"}], "path": "/truthsocial/video/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "source", "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["truthsocial-account-lookup", "truthsocial-account-statuses", "truthsocial-ads", "truthsocial-group-lookup", "truthsocial-group-timeline", "truthsocial-instance", "truthsocial-landing-statuses", "truthsocial-oembed", "truthsocial-status", "truthsocial-subscription-plans", "truthsocial-tv-live-shows", "truthsocial-video", "truthsocial-video-statuses"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-truthsocial-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('account_lookup') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-account-lookup', params, response_type: response_type)
      end
      define_method('account_statuses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-account-statuses', params, response_type: response_type)
      end
      define_method('ads') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-ads', params, response_type: response_type)
      end
      define_method('group_lookup') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-group-lookup', params, response_type: response_type)
      end
      define_method('group_timeline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-group-timeline', params, response_type: response_type)
      end
      define_method('instance') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-instance', params, response_type: response_type)
      end
      define_method('landing_statuses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-landing-statuses', params, response_type: response_type)
      end
      define_method('oembed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-oembed', params, response_type: response_type)
      end
      define_method('status') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-status', params, response_type: response_type)
      end
      define_method('subscription_plans') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-subscription-plans', params, response_type: response_type)
      end
      define_method('tv_live_shows') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-tv-live-shows', params, response_type: response_type)
      end
      define_method('video') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-video', params, response_type: response_type)
      end
      define_method('video_statuses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('truthsocial-video-statuses', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
