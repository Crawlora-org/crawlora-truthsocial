<?php

declare(strict_types=1);

namespace Crawlora\Truthsocial;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'truthsocial';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 13;
    public const OPERATION_IDS = ["truthsocial-account-lookup", "truthsocial-account-statuses", "truthsocial-ads", "truthsocial-group-lookup", "truthsocial-group-timeline", "truthsocial-instance", "truthsocial-landing-statuses", "truthsocial-oembed", "truthsocial-status", "truthsocial-subscription-plans", "truthsocial-tv-live-shows", "truthsocial-video", "truthsocial-video-statuses"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"truthsocial-account-lookup": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-account-lookup", "method": "GET", "params": [{"description": "Truth Social username, such as realDonaldTrump (a leading @ is ignored).", "in": "query", "name": "acct", "required": true, "type": "string"}], "path": "/truthsocial/account/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "acct", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-account-statuses": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-account-statuses", "method": "GET", "params": [{"description": "Numeric Truth Social account id (from truthsocial_account_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Leave out replies when true (the profile's Truths tab).", "in": "query", "name": "exclude_replies", "type": "boolean"}, {"description": "Only replies when true (the profile's Replies tab).", "in": "query", "name": "only_replies", "type": "boolean"}, {"description": "Only posts with media attachments when true (the profile's Media tab).", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Only the account's pinned posts when true.", "in": "query", "name": "pinned", "type": "boolean"}, {"description": "Sent as true by the profile page; it does not change the posts a signed-out reader sees.", "in": "query", "name": "with_muted", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}], "path": "/truthsocial/account/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "exclude_replies", "type": "boolean"}, {"in": "query", "name": "only_replies", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "pinned", "type": "boolean"}, {"in": "query", "name": "with_muted", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-ads": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-ads", "method": "GET", "params": [{"description": "Ad zone of a feed, from the ad_zone field of truthsocial_account_statuses; omit for the general set.", "in": "query", "maximum": 100000000, "minimum": 1, "name": "zone", "type": "integer"}], "path": "/truthsocial/ads", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "zone", "type": "integer"}], "security": ["ApiKeyAuth"]}, "truthsocial-group-lookup": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-group-lookup", "method": "GET", "params": [{"description": "Group slug from the group's URL, such as news.", "in": "query", "name": "slug", "required": true, "type": "string"}], "path": "/truthsocial/group/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-group-timeline": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-group-timeline", "method": "GET", "params": [{"description": "Numeric group id (the id field of truthsocial_group_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Only the group's pinned posts when true.", "in": "query", "name": "pinned", "type": "boolean"}, {"description": "Only posts with media attachments when true (the group's Media tab).", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Number of posts, 1 to 20 (upstream default 20).", "in": "query", "maximum": 20, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/truthsocial/group/timeline", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "pinned", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "truthsocial-instance": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-instance", "method": "GET", "params": [], "path": "/truthsocial/instance", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "truthsocial-landing-statuses": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-landing-statuses", "method": "GET", "params": [], "path": "/truthsocial/landing/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "truthsocial-oembed": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-oembed", "method": "GET", "params": [{"description": "Public URL of a post in the form https://truthsocial.com/@user/<post id>, such as https://truthsocial.com/@realDonaldTrump/117743183635170489.", "in": "query", "name": "url", "required": true, "type": "string"}, {"description": "Maximum embed width in pixels (upstream default 600).", "in": "query", "maximum": 4000, "minimum": 1, "name": "maxwidth", "type": "integer"}, {"description": "Maximum embed height in pixels.", "in": "query", "maximum": 4000, "minimum": 1, "name": "maxheight", "type": "integer"}], "path": "/truthsocial/oembed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}, {"in": "query", "name": "maxwidth", "type": "integer"}, {"in": "query", "name": "maxheight", "type": "integer"}], "security": ["ApiKeyAuth"]}, "truthsocial-status": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-status", "method": "GET", "params": [{"description": "Numeric Truth Social post id (from an account's posts or the landing feed).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/truthsocial/status", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-subscription-plans": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-subscription-plans", "method": "GET", "params": [], "path": "/truthsocial/subscription/plans", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "truthsocial-tv-live-shows": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-tv-live-shows", "method": "GET", "params": [], "path": "/truthsocial/tv/live-shows", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "truthsocial-video": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-video", "method": "GET", "params": [{"description": "external_video_id of a video media attachment (from truthsocial_status, truthsocial_account_statuses or truthsocial_video_statuses), such as v7hblnm.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/truthsocial/video", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "truthsocial-video-statuses": {"bodyParam": null, "bodyRequired": false, "id": "truthsocial-video-statuses", "method": "GET", "params": [{"description": "Feed to read: global (the site-wide video feed, the default), account:<account id> (one account's videos) or group:<group id> (one group's videos).", "in": "query", "name": "source", "type": "string"}, {"description": "Return the video after this post id; pass the id of the previous result.", "in": "query", "name": "max_id", "type": "string"}], "path": "/truthsocial/video/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "source", "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-truthsocial-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function account_lookup(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-account-lookup", $params, $responseType);
    }
    public function account_statuses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-account-statuses", $params, $responseType);
    }
    public function ads(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-ads", $params, $responseType);
    }
    public function group_lookup(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-group-lookup", $params, $responseType);
    }
    public function group_timeline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-group-timeline", $params, $responseType);
    }
    public function instance(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-instance", $params, $responseType);
    }
    public function landing_statuses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-landing-statuses", $params, $responseType);
    }
    public function oembed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-oembed", $params, $responseType);
    }
    public function status(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-status", $params, $responseType);
    }
    public function subscription_plans(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-subscription-plans", $params, $responseType);
    }
    public function tv_live_shows(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-tv-live-shows", $params, $responseType);
    }
    public function video(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-video", $params, $responseType);
    }
    public function video_statuses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("truthsocial-video-statuses", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
