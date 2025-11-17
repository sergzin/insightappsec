# coding: utf-8

"""
    InsightAppSec API

    <p>Welcome to the reference documentation for the public APIs available for InsightAppSec.</p><p>Here are a few resources to help you learn how to start using our APIs:</p><ul><li><a href='https://insight.help.rapid7.com/docs/api-overview'>Learn about basic concepts and capabilities</a></li><li><a href='https://insight.help.rapid7.com/docs/managing-platform-api-keys'>Get an Insight platform API key to set up authentication</a></li><li><a href='https://insight.help.rapid7.com/docs/product-apis'>See available Insight product APIs</a></li><li><a href='https://insightappsec.help.rapid7.com/docs'>Learn more about InsightAppSec</a></li></ul><p>After you've got the basics down, you can use this API guide to find examples of requests and responses.</p></p><h2>Permissions</h2><p>This API uses the platform role of a user's API key to inherit a set of permissions.</p><p><b>Notes</b>:<li>Platform Admins do not require explicit access to an App in order to see it, or anything associated with it</li><li>Organization keys will inherit Product Admin permissions.</li></p><table><thead><tr><th>Role</th><th>Permissions</th></tr></thead><tbody><tr><td>Product Admin</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Manage Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Administer Vulnerability Comments</code></li><li><code>Manage Engines</code></li><li><code>Manage Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Global Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Write</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Manage Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Only</td><td><li><code>Read Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Read Scan Configs</code><li><code>Read Scans</code></li><li><code>Read Vulnerabilities</code></li><li><code>Read Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Read Schedules</code></li><li><code>Read Blackouts</code></li><li><code>Read Files</code></li><li><code>Read Tags</code></li><li><code>Read PDF Report</code></li></td></tr></tbody><table><a href=\"#pagination\"><h2 id=\"pagination\">Pagination Parameters</h2></a><p>The following query parameters can be used to control the order, offset and size of the returned data</p><table><thead><tr><th>Parameter</th><th>Description</th><th>Example</th></tr></thead><tbody><tr><td><code>index</code></td><td><p>The 0-based index of the page of data desired (default: 0)<p></td><td><code>?index=2</code></td></tr><tr><td><code>size</code></td><td><p>The size of the page of data desired (min: 1, max: 1000, default: 50)<p></td><td><code>?size=10</code></td></tr><tr><td><code>sort</code></td><td><p>The sort terms and (optional) directions for the desired ordering of data (default: specific to each resource)<p></td><td><code>?sort=scan.submit_time,DESC,scan.status</code></td></tr><tr><td><code>page-token</code></td><td><p>The page token, used as an alternative to <code>index</code> (default: Not provided)<p></td><td><code>?page-token=NDM0NTk0NTIyOjo6X1M6OjpiYW5hbmFz</code></td></tr></tbody></table><h3>Paging using a page token</h3><p>When intending to page beyond the 10,000th result, or as an alternative to using the <code>index</code> query parameter, the <code>page-token</code> option may be used instead. After retrieving the first page, the <code>page_token</code> will be present in the <code>metadata</code> section of the response.<br />For example, with <code>size=99</code>, <code>index=0</code> to <code>index=99</code> may be used. To load the next page, use the <code>page_token</code> value used in the response e.g. <code>?page-token=NDM0NTk0NTIyO</code> </p><h2>Creating resources</h2><p>As is generally the accepted practice with REST-ful APIs, creating a resource can be performed by sending an appropriately formatted POST request. Any ID provided for a new resource in a POST request <i>body</i> will simply be ignored (and a new one generated internally and returned as part of the resource in subsequent GET requests), and POST requests to URLs following a format similar to <code>.../resource/<ID></code> are unsupported and should respond with <code>415 Method Not Allowed</code>. All requests which successfully create a resource and respond with <code>201 Created</code> will contain a <code>Location</code> header the value of which is an absolute URI for the resource (the ID of which can be determined as the last section of the path in the given URI). For example:<br /><code>Location: https://us.api.insight.rapid7.com/ias/v1/scans/12345678-1234-5678-90AB-1234567890AB</code></p><h2>Date, Time and Timezone Support</h2><p>The value of date and date-time type properties are fixed to the common ISO-8601 format. Unless otherwise specified, all date or date-time data in response bodies are expressed in UTC, and it is also expected that data provided in request bodies are also expressed in UTC.</p><h3>Schedules and Blackouts</h3><p>The <code>first_start</code> and <code>first_end</code> properties of both Blackouts and Schedules, and the <code>last_start</code> property of Blackouts may be specified with a timezone. If the timezone is not specified, it is assumed to be UTC. For example:<br /><code>2019-08-12T14:00:00.000000Z[Asia/Tokyo]</code><br />It is also possible to specify the timezone as an offset of either <code>GMT</code> or <code>UTC</code>. For example:<br /><code>2019-09-04T15:00:00.000000Z[GMT+03:00]</code></p><table><thead><tr><th>Value</th><th>Format</th><th>Notes</th></tr></thead><tbody><tr><td>Date</td><td>YYYY-MM-DD</td><td>Defaults to 12 am UTC (if used for a date &amp; time)</td></tr><tr><td>Date &amp; time only</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]</td><td>Defaults to UTC</td></tr><tr><td>Date &amp; time in UTC</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z</td><td></td></tr><tr><td>Date &amp; time with specific timezone</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z[TimeZoneId]</td><td></td></tr></tbody></table><h2>Searching and Filtering</h2><p>One characteristic of a powerful API is support for complex search and filtering of resources using a flexible query language. It is entirely possible to provide basic search and filtering functionality on standard GET resource collection operations using HTTP query parameters, but this becomes restrictive when attempting to encode boolean logic. Other solutions are also possible but come with equally restrictive compromises. The most effective way to facilitate this complex search and filtering is to provide it as a top-level API with a robust Domain-Specific Language (DSL).</p><p>For simple data retrieval that supports paging and sorting functionality, use the traditional resource-specific GET collection operations; for more complex data retrieval that supports a user-crafted query DSL, use the global Search operation.</p><h2>Errors</h2><p>Any response from the API with an HTTP Status Code in the 4xx or 5xx range indicates an error. If in the 4xx range it indicates a client-side error, where in the 5xx range it indicates a server-side error. All responses indicating an error should be JSON formatted, and contain both a \"status\" and a \"message\" property indicating the cause of the error, a \"r7-correlation-id\" header should also always be returned in the format of a UUID, which uniquely identifies the HTTP exchange that took place and caused the error (this header is present on <i>every</i> request). On some occasions, an \"error_code\" property will be included in the response body, which can provide the support team further context into the cause of the error in cases where the message is not explicitly clear.</p><p>When contacting support about error responses received from the API, please attempt to include, at minimum:<ul><li>A description of the requests intent</li><li>The request URL</li><li>The request body</li><li>The error response body</li><li>The error response \"r7-correlation-id\" header</li></ul></p><h3>Validation Errors</h3><p>Specifically, when a response with an HTTP Status Code of 422 is returned, this indicates a validation error, almost always received in a response from a non-idempotent request (normally PUT, POST or DELETE). In this case, there should be an additional \"errors\" property included in the JSON response body that should describe the cause of the validation exception; this will almost always require a modification to the request body to resolve. </p>

    The version of the OpenAPI document: v1
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, StrictBool, StrictStr, field_validator
from typing import Any, ClassVar, Dict, List, Optional
from appsecapi.models.attacker_config import AttackerConfig
from appsecapi.models.auth_config import AuthConfig
from appsecapi.models.auto_sequence_config import AutoSequenceConfig
from appsecapi.models.chatbot_config import ChatbotConfig
from appsecapi.models.chrome_host_config import ChromeHostConfig
from appsecapi.models.crawl_config import CrawlConfig
from appsecapi.models.http_headers_config import HttpHeadersConfig
from appsecapi.models.macro_config import MacroConfig
from appsecapi.models.manual_crawling_config import ManualCrawlingConfig
from appsecapi.models.network_settings_config import NetworkSettingsConfig
from appsecapi.models.one_time_token_config import OneTimeTokenConfig
from appsecapi.models.parameter_parser_config import ParameterParserConfig
from appsecapi.models.parameter_training_config import ParameterTrainingConfig
from appsecapi.models.parameter_value_config import ParameterValueConfig
from appsecapi.models.performance_config import PerformanceConfig
from appsecapi.models.proxy_config import ProxyConfig
from appsecapi.models.scan_module_parameter_files import ScanModuleParameterFiles
from appsecapi.models.selenium_config import SeleniumConfig
from appsecapi.models.ssl_cert_config import SslCertConfig
from appsecapi.models.token_replacement_config import TokenReplacementConfig
from appsecapi.models.web_service_config import WebServiceConfig
from typing import Optional, Set
from typing_extensions import Self

class ScanConfigOptions(BaseModel):
    """
    ScanConfigOptions
    """ # noqa: E501
    detailed_logging: Optional[StrictBool] = None
    display_imminent_license_expiry_message: Optional[StrictBool] = None
    java_script_engine: Optional[StrictStr] = None
    scan_module_parameter_files_list: Optional[List[ScanModuleParameterFiles]] = None
    crawl_config: Optional[CrawlConfig] = None
    attacker_config: Optional[AttackerConfig] = None
    auth_config: Optional[AuthConfig] = None
    proxy_config: Optional[ProxyConfig] = None
    ssl_cert_config: Optional[SslCertConfig] = None
    network_settings_config: Optional[NetworkSettingsConfig] = None
    performance_config: Optional[PerformanceConfig] = None
    http_headers_config: Optional[HttpHeadersConfig] = None
    manual_crawling_config: Optional[ManualCrawlingConfig] = None
    parameter_training_config: Optional[ParameterTrainingConfig] = None
    auto_sequence_config: Optional[AutoSequenceConfig] = None
    macro_config: Optional[MacroConfig] = None
    selenium_config: Optional[SeleniumConfig] = None
    web_service_config: Optional[WebServiceConfig] = None
    one_time_token_config: Optional[OneTimeTokenConfig] = None
    parameter_parser_config: Optional[ParameterParserConfig] = None
    parameter_value_config: Optional[ParameterValueConfig] = None
    chrome_host_config: Optional[ChromeHostConfig] = None
    token_replacement_config: Optional[TokenReplacementConfig] = None
    chatbot_config: Optional[ChatbotConfig] = None
    __properties: ClassVar[List[str]] = ["detailed_logging", "display_imminent_license_expiry_message", "java_script_engine", "scan_module_parameter_files_list", "crawl_config", "attacker_config", "auth_config", "proxy_config", "ssl_cert_config", "network_settings_config", "performance_config", "http_headers_config", "manual_crawling_config", "parameter_training_config", "auto_sequence_config", "macro_config", "selenium_config", "web_service_config", "one_time_token_config", "parameter_parser_config", "parameter_value_config", "chrome_host_config", "token_replacement_config", "chatbot_config"]

    @field_validator('java_script_engine')
    def java_script_engine_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['DEFAULT', 'INTERNET_EXPLORER', 'CHROME', 'CHROMIUM']):
            raise ValueError("must be one of enum values ('DEFAULT', 'INTERNET_EXPLORER', 'CHROME', 'CHROMIUM')")
        return value

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


    def to_str(self) -> str:
        """Returns the string representation of the model using alias"""
        return pprint.pformat(self.model_dump(by_alias=True))

    def to_json(self) -> str:
        """Returns the JSON representation of the model using alias"""
        # TODO: pydantic v2: use .model_dump_json(by_alias=True, exclude_unset=True) instead
        return json.dumps(self.to_dict())

    @classmethod
    def from_json(cls, json_str: str) -> Optional[Self]:
        """Create an instance of ScanConfigOptions from a JSON string"""
        return cls.from_dict(json.loads(json_str))

    def to_dict(self) -> Dict[str, Any]:
        """Return the dictionary representation of the model using alias.

        This has the following differences from calling pydantic's
        `self.model_dump(by_alias=True)`:

        * `None` is only added to the output dict for nullable fields that
          were set at model initialization. Other fields with value `None`
          are ignored.
        """
        excluded_fields: Set[str] = set([
        ])

        _dict = self.model_dump(
            by_alias=True,
            exclude=excluded_fields,
            exclude_none=True,
        )
        # override the default output from pydantic by calling `to_dict()` of each item in scan_module_parameter_files_list (list)
        _items = []
        if self.scan_module_parameter_files_list:
            for _item_scan_module_parameter_files_list in self.scan_module_parameter_files_list:
                if _item_scan_module_parameter_files_list:
                    _items.append(_item_scan_module_parameter_files_list.to_dict())
            _dict['scan_module_parameter_files_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of crawl_config
        if self.crawl_config:
            _dict['crawl_config'] = self.crawl_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of attacker_config
        if self.attacker_config:
            _dict['attacker_config'] = self.attacker_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of auth_config
        if self.auth_config:
            _dict['auth_config'] = self.auth_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of proxy_config
        if self.proxy_config:
            _dict['proxy_config'] = self.proxy_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of ssl_cert_config
        if self.ssl_cert_config:
            _dict['ssl_cert_config'] = self.ssl_cert_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of network_settings_config
        if self.network_settings_config:
            _dict['network_settings_config'] = self.network_settings_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of performance_config
        if self.performance_config:
            _dict['performance_config'] = self.performance_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of http_headers_config
        if self.http_headers_config:
            _dict['http_headers_config'] = self.http_headers_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of manual_crawling_config
        if self.manual_crawling_config:
            _dict['manual_crawling_config'] = self.manual_crawling_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of parameter_training_config
        if self.parameter_training_config:
            _dict['parameter_training_config'] = self.parameter_training_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of auto_sequence_config
        if self.auto_sequence_config:
            _dict['auto_sequence_config'] = self.auto_sequence_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of macro_config
        if self.macro_config:
            _dict['macro_config'] = self.macro_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of selenium_config
        if self.selenium_config:
            _dict['selenium_config'] = self.selenium_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of web_service_config
        if self.web_service_config:
            _dict['web_service_config'] = self.web_service_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of one_time_token_config
        if self.one_time_token_config:
            _dict['one_time_token_config'] = self.one_time_token_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of parameter_parser_config
        if self.parameter_parser_config:
            _dict['parameter_parser_config'] = self.parameter_parser_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of parameter_value_config
        if self.parameter_value_config:
            _dict['parameter_value_config'] = self.parameter_value_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of chrome_host_config
        if self.chrome_host_config:
            _dict['chrome_host_config'] = self.chrome_host_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of token_replacement_config
        if self.token_replacement_config:
            _dict['token_replacement_config'] = self.token_replacement_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of chatbot_config
        if self.chatbot_config:
            _dict['chatbot_config'] = self.chatbot_config.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ScanConfigOptions from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "detailed_logging": obj.get("detailed_logging"),
            "display_imminent_license_expiry_message": obj.get("display_imminent_license_expiry_message"),
            "java_script_engine": obj.get("java_script_engine"),
            "scan_module_parameter_files_list": [ScanModuleParameterFiles.from_dict(_item) for _item in obj["scan_module_parameter_files_list"]] if obj.get("scan_module_parameter_files_list") is not None else None,
            "crawl_config": CrawlConfig.from_dict(obj["crawl_config"]) if obj.get("crawl_config") is not None else None,
            "attacker_config": AttackerConfig.from_dict(obj["attacker_config"]) if obj.get("attacker_config") is not None else None,
            "auth_config": AuthConfig.from_dict(obj["auth_config"]) if obj.get("auth_config") is not None else None,
            "proxy_config": ProxyConfig.from_dict(obj["proxy_config"]) if obj.get("proxy_config") is not None else None,
            "ssl_cert_config": SslCertConfig.from_dict(obj["ssl_cert_config"]) if obj.get("ssl_cert_config") is not None else None,
            "network_settings_config": NetworkSettingsConfig.from_dict(obj["network_settings_config"]) if obj.get("network_settings_config") is not None else None,
            "performance_config": PerformanceConfig.from_dict(obj["performance_config"]) if obj.get("performance_config") is not None else None,
            "http_headers_config": HttpHeadersConfig.from_dict(obj["http_headers_config"]) if obj.get("http_headers_config") is not None else None,
            "manual_crawling_config": ManualCrawlingConfig.from_dict(obj["manual_crawling_config"]) if obj.get("manual_crawling_config") is not None else None,
            "parameter_training_config": ParameterTrainingConfig.from_dict(obj["parameter_training_config"]) if obj.get("parameter_training_config") is not None else None,
            "auto_sequence_config": AutoSequenceConfig.from_dict(obj["auto_sequence_config"]) if obj.get("auto_sequence_config") is not None else None,
            "macro_config": MacroConfig.from_dict(obj["macro_config"]) if obj.get("macro_config") is not None else None,
            "selenium_config": SeleniumConfig.from_dict(obj["selenium_config"]) if obj.get("selenium_config") is not None else None,
            "web_service_config": WebServiceConfig.from_dict(obj["web_service_config"]) if obj.get("web_service_config") is not None else None,
            "one_time_token_config": OneTimeTokenConfig.from_dict(obj["one_time_token_config"]) if obj.get("one_time_token_config") is not None else None,
            "parameter_parser_config": ParameterParserConfig.from_dict(obj["parameter_parser_config"]) if obj.get("parameter_parser_config") is not None else None,
            "parameter_value_config": ParameterValueConfig.from_dict(obj["parameter_value_config"]) if obj.get("parameter_value_config") is not None else None,
            "chrome_host_config": ChromeHostConfig.from_dict(obj["chrome_host_config"]) if obj.get("chrome_host_config") is not None else None,
            "token_replacement_config": TokenReplacementConfig.from_dict(obj["token_replacement_config"]) if obj.get("token_replacement_config") is not None else None,
            "chatbot_config": ChatbotConfig.from_dict(obj["chatbot_config"]) if obj.get("chatbot_config") is not None else None
        })
        return _obj


