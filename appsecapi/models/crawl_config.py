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

from pydantic import BaseModel, ConfigDict, StrictBool, StrictFloat, StrictInt, StrictStr, field_validator
from typing import Any, ClassVar, Dict, List, Optional, Union
from appsecapi.models.binary_content_type import BinaryContentType
from appsecapi.models.binary_extension import BinaryExtension
from appsecapi.models.browser_do_not_download_content_type import BrowserDoNotDownloadContentType
from appsecapi.models.browser_do_not_download_extension import BrowserDoNotDownloadExtension
from appsecapi.models.browser_download_allowlist import BrowserDownloadAllowlist
from appsecapi.models.crawler_initialization_config import CrawlerInitializationConfig
from appsecapi.models.crawler_monitoring_config import CrawlerMonitoringConfig
from appsecapi.models.deny_list_extension import DenyListExtension
from appsecapi.models.dom_restrictions import DomRestrictions
from appsecapi.models.frameworks_crawl_config import FrameworksCrawlConfig
from appsecapi.models.gray_list_extension import GrayListExtension
from appsecapi.models.html_content_type import HtmlContentType
from appsecapi.models.locked_cookie import LockedCookie
from appsecapi.models.scope_constraint import ScopeConstraint
from appsecapi.models.seed_url import SeedUrl
from appsecapi.models.text_content_type import TextContentType
from appsecapi.models.text_extension import TextExtension
from appsecapi.models.xml_content_type import XmlContentType
from typing import Optional, Set
from typing_extensions import Self

class CrawlConfig(BaseModel):
    """
    CrawlConfig
    """ # noqa: E501
    max_scan_time_in_minutes: Optional[StrictInt] = None
    max_domain: Optional[StrictInt] = None
    max_crawl_results: Optional[StrictInt] = None
    max_per_web_site_crawl_results: Optional[StrictInt] = None
    max_per_dir_crawl_results: Optional[StrictInt] = None
    max_per_link_crawl_results: Optional[StrictInt] = None
    max_per_normalized_link_crawl_result: Optional[StrictInt] = None
    max_per_dir_child_nodes: Optional[StrictInt] = None
    max_deny_list_ext_crawl_results: Optional[StrictInt] = None
    max_attack_feedback_links_count: Optional[StrictInt] = None
    max_per_file_name_crawl_results: Optional[StrictInt] = None
    max_per_query_crawl_results: Optional[StrictInt] = None
    recursion_depth: Optional[StrictInt] = None
    max_dir_depth: Optional[StrictInt] = None
    discovery_depth: Optional[StrictInt] = None
    url_repetition_tolerance: Optional[StrictInt] = None
    sequence_repetition_tolerance: Optional[StrictInt] = None
    max_reported_images: Optional[StrictInt] = None
    max_reported_links: Optional[StrictInt] = None
    max_reported_comments: Optional[StrictInt] = None
    max_reported_scripts: Optional[StrictInt] = None
    max_reported_emails: Optional[StrictInt] = None
    max_reported_forms: Optional[StrictInt] = None
    extract_crawl_browser_storage: Optional[StrictBool] = None
    max_browser_page_wait_timeout: Optional[StrictInt] = None
    max_browser_wait_till_request_timeout: Optional[StrictInt] = None
    max_browser_dom_depth: Optional[StrictInt] = None
    max_browser_events_per_link: Optional[StrictInt] = None
    max_browser_events_per_crawl_result: Optional[StrictInt] = None
    max_browser_events_per_dom: Optional[StrictInt] = None
    max_browser_events_per_browse_dom: Optional[StrictInt] = None
    max_browser_no_new_resource_dom_count: Optional[StrictInt] = None
    not_inserted_link_count_threshold: Optional[StrictInt] = None
    max_cookies_from_javascript: Optional[StrictInt] = None
    max_cookies_same_name_from_javascript: Optional[StrictInt] = None
    max_days_threshold_good_traffic: Optional[StrictInt] = None
    crawl_prioritization: Optional[StrictStr] = None
    file_not_found_regex: Optional[StrictStr] = None
    server_error_regex: Optional[StrictStr] = None
    invalid_url_regex_attack: Optional[StrictStr] = None
    invalid_url_regex_crawl: Optional[StrictStr] = None
    nonce_regex: Optional[StrictStr] = None
    priority_links_regex: Optional[StrictStr] = None
    lock_cookies: Optional[StrictBool] = None
    max_cookie_header_size: Optional[StrictInt] = None
    case_sensitivity: Optional[StrictStr] = None
    stay_on_port: Optional[StrictBool] = None
    restrict_to_macro: Optional[StrictBool] = None
    restrict_to_manual_crawling: Optional[StrictBool] = None
    restrict_to_seed_list: Optional[StrictBool] = None
    restrict_to_web_service: Optional[StrictBool] = None
    restrict_to_selenium: Optional[StrictBool] = None
    restrict_to_swagger: Optional[StrictBool] = None
    restrict_to_agent_routes: Optional[StrictBool] = None
    import_cookies_from_traffic: Optional[StrictBool] = None
    page_equal_threshhold: Optional[Union[StrictFloat, StrictInt]] = None
    page_similar_threshhold: Optional[Union[StrictFloat, StrictInt]] = None
    experimental_crawling: Optional[StrictStr] = None
    flash: Optional[StrictBool] = None
    enable_advanced_parsers: Optional[StrictBool] = None
    search_for_urls: Optional[StrictBool] = None
    cookie_comma_separator: Optional[StrictBool] = None
    denylist_contact_forms: Optional[StrictBool] = None
    denylist_all_forms: Optional[StrictBool] = None
    enable_robotstxt_sitemap_crawling: Optional[StrictBool] = None
    log_dom_contents: Optional[StrictBool] = None
    use_browser_response_caching: Optional[StrictBool] = None
    use_browser_response_reference_caching: Optional[StrictBool] = None
    remove_content_security_policy: Optional[StrictBool] = None
    page_loaded: Optional[StrictStr] = None
    page_delay_milliseconds: Optional[StrictInt] = None
    page_timeout_milliseconds: Optional[StrictInt] = None
    mock_images: Optional[StrictBool] = None
    mock_videos: Optional[StrictBool] = None
    screen_width: Optional[StrictInt] = None
    screen_height: Optional[StrictInt] = None
    screen_responsive: Optional[StrictBool] = None
    inject_initial_delay_milliseconds: Optional[StrictInt] = None
    inject_combo_delay_milliseconds: Optional[StrictInt] = None
    error_limit_percentage: Optional[StrictInt] = None
    error_limit_lower_absolute: Optional[StrictInt] = None
    events_full_selectors_only: Optional[StrictBool] = None
    events_add_iframe_events: Optional[StrictBool] = None
    dom_element_selector_type: Optional[StrictStr] = None
    disable_before_unload: Optional[StrictBool] = None
    seed_url_list: Optional[List[SeedUrl]] = None
    scope_constraint_list: Optional[List[ScopeConstraint]] = None
    deny_list_extension_list: Optional[List[DenyListExtension]] = None
    gray_list_extension_list: Optional[List[GrayListExtension]] = None
    binary_extension_list: Optional[List[BinaryExtension]] = None
    text_extension_list: Optional[List[TextExtension]] = None
    binary_content_type_list: Optional[List[BinaryContentType]] = None
    html_content_type_list: Optional[List[HtmlContentType]] = None
    text_content_type_list: Optional[List[TextContentType]] = None
    xml_content_type_list: Optional[List[XmlContentType]] = None
    dom_restrictions_list: Optional[List[DomRestrictions]] = None
    browser_download_allowlist_list: Optional[List[BrowserDownloadAllowlist]] = None
    browser_do_not_download_extension_list: Optional[List[BrowserDoNotDownloadExtension]] = None
    browser_do_not_download_content_type_list: Optional[List[BrowserDoNotDownloadContentType]] = None
    locked_cookie_list: Optional[List[LockedCookie]] = None
    frameworks_crawl_config: Optional[FrameworksCrawlConfig] = None
    crawler_initialization_config: Optional[CrawlerInitializationConfig] = None
    crawler_monitoring_config: Optional[CrawlerMonitoringConfig] = None
    __properties: ClassVar[List[str]] = ["max_scan_time_in_minutes", "max_domain", "max_crawl_results", "max_per_web_site_crawl_results", "max_per_dir_crawl_results", "max_per_link_crawl_results", "max_per_normalized_link_crawl_result", "max_per_dir_child_nodes", "max_deny_list_ext_crawl_results", "max_attack_feedback_links_count", "max_per_file_name_crawl_results", "max_per_query_crawl_results", "recursion_depth", "max_dir_depth", "discovery_depth", "url_repetition_tolerance", "sequence_repetition_tolerance", "max_reported_images", "max_reported_links", "max_reported_comments", "max_reported_scripts", "max_reported_emails", "max_reported_forms", "extract_crawl_browser_storage", "max_browser_page_wait_timeout", "max_browser_wait_till_request_timeout", "max_browser_dom_depth", "max_browser_events_per_link", "max_browser_events_per_crawl_result", "max_browser_events_per_dom", "max_browser_events_per_browse_dom", "max_browser_no_new_resource_dom_count", "not_inserted_link_count_threshold", "max_cookies_from_javascript", "max_cookies_same_name_from_javascript", "max_days_threshold_good_traffic", "crawl_prioritization", "file_not_found_regex", "server_error_regex", "invalid_url_regex_attack", "invalid_url_regex_crawl", "nonce_regex", "priority_links_regex", "lock_cookies", "max_cookie_header_size", "case_sensitivity", "stay_on_port", "restrict_to_macro", "restrict_to_manual_crawling", "restrict_to_seed_list", "restrict_to_web_service", "restrict_to_selenium", "restrict_to_swagger", "restrict_to_agent_routes", "import_cookies_from_traffic", "page_equal_threshhold", "page_similar_threshhold", "experimental_crawling", "flash", "enable_advanced_parsers", "search_for_urls", "cookie_comma_separator", "denylist_contact_forms", "denylist_all_forms", "enable_robotstxt_sitemap_crawling", "log_dom_contents", "use_browser_response_caching", "use_browser_response_reference_caching", "remove_content_security_policy", "page_loaded", "page_delay_milliseconds", "page_timeout_milliseconds", "mock_images", "mock_videos", "screen_width", "screen_height", "screen_responsive", "inject_initial_delay_milliseconds", "inject_combo_delay_milliseconds", "error_limit_percentage", "error_limit_lower_absolute", "events_full_selectors_only", "events_add_iframe_events", "dom_element_selector_type", "disable_before_unload", "seed_url_list", "scope_constraint_list", "deny_list_extension_list", "gray_list_extension_list", "binary_extension_list", "text_extension_list", "binary_content_type_list", "html_content_type_list", "text_content_type_list", "xml_content_type_list", "dom_restrictions_list", "browser_download_allowlist_list", "browser_do_not_download_extension_list", "browser_do_not_download_content_type_list", "locked_cookie_list", "frameworks_crawl_config", "crawler_initialization_config", "crawler_monitoring_config"]

    @field_validator('crawl_prioritization')
    def crawl_prioritization_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['FIRST_IN_FIRST_OUT', 'SMART', 'DIRECTORY_BREADTH_FIRST', 'FOUND_BREADTH_FIRST', 'FOUND_DEPTH_FIRST', 'JUICY', 'LOGIN_FORM_DISCOVERY', 'LOGIN']):
            raise ValueError("must be one of enum values ('FIRST_IN_FIRST_OUT', 'SMART', 'DIRECTORY_BREADTH_FIRST', 'FOUND_BREADTH_FIRST', 'FOUND_DEPTH_FIRST', 'JUICY', 'LOGIN_FORM_DISCOVERY', 'LOGIN')")
        return value

    @field_validator('case_sensitivity')
    def case_sensitivity_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['AUTO_DETECT', 'CASE_SENSITIVE', 'CASE_INSENSITIVE']):
            raise ValueError("must be one of enum values ('AUTO_DETECT', 'CASE_SENSITIVE', 'CASE_INSENSITIVE')")
        return value

    @field_validator('experimental_crawling')
    def experimental_crawling_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['DISABLED', 'ENABLED', 'FRAMEWORK_MATCH']):
            raise ValueError("must be one of enum values ('DISABLED', 'ENABLED', 'FRAMEWORK_MATCH')")
        return value

    @field_validator('page_loaded')
    def page_loaded_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['NO_NETWORK_CONNECTION_FOR_OVER_500_MS', 'DOM_CONTENT_LOADED_EVENT_FIRED', 'LOAD_EVENT_FIRED', 'DOCUMENT_STARTS_LOADING']):
            raise ValueError("must be one of enum values ('NO_NETWORK_CONNECTION_FOR_OVER_500_MS', 'DOM_CONTENT_LOADED_EVENT_FIRED', 'LOAD_EVENT_FIRED', 'DOCUMENT_STARTS_LOADING')")
        return value

    @field_validator('dom_element_selector_type')
    def dom_element_selector_type_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['X_PATH', 'CSS', 'TEXT']):
            raise ValueError("must be one of enum values ('X_PATH', 'CSS', 'TEXT')")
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
        """Create an instance of CrawlConfig from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in seed_url_list (list)
        _items = []
        if self.seed_url_list:
            for _item_seed_url_list in self.seed_url_list:
                if _item_seed_url_list:
                    _items.append(_item_seed_url_list.to_dict())
            _dict['seed_url_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in scope_constraint_list (list)
        _items = []
        if self.scope_constraint_list:
            for _item_scope_constraint_list in self.scope_constraint_list:
                if _item_scope_constraint_list:
                    _items.append(_item_scope_constraint_list.to_dict())
            _dict['scope_constraint_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in deny_list_extension_list (list)
        _items = []
        if self.deny_list_extension_list:
            for _item_deny_list_extension_list in self.deny_list_extension_list:
                if _item_deny_list_extension_list:
                    _items.append(_item_deny_list_extension_list.to_dict())
            _dict['deny_list_extension_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in gray_list_extension_list (list)
        _items = []
        if self.gray_list_extension_list:
            for _item_gray_list_extension_list in self.gray_list_extension_list:
                if _item_gray_list_extension_list:
                    _items.append(_item_gray_list_extension_list.to_dict())
            _dict['gray_list_extension_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in binary_extension_list (list)
        _items = []
        if self.binary_extension_list:
            for _item_binary_extension_list in self.binary_extension_list:
                if _item_binary_extension_list:
                    _items.append(_item_binary_extension_list.to_dict())
            _dict['binary_extension_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in text_extension_list (list)
        _items = []
        if self.text_extension_list:
            for _item_text_extension_list in self.text_extension_list:
                if _item_text_extension_list:
                    _items.append(_item_text_extension_list.to_dict())
            _dict['text_extension_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in binary_content_type_list (list)
        _items = []
        if self.binary_content_type_list:
            for _item_binary_content_type_list in self.binary_content_type_list:
                if _item_binary_content_type_list:
                    _items.append(_item_binary_content_type_list.to_dict())
            _dict['binary_content_type_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in html_content_type_list (list)
        _items = []
        if self.html_content_type_list:
            for _item_html_content_type_list in self.html_content_type_list:
                if _item_html_content_type_list:
                    _items.append(_item_html_content_type_list.to_dict())
            _dict['html_content_type_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in text_content_type_list (list)
        _items = []
        if self.text_content_type_list:
            for _item_text_content_type_list in self.text_content_type_list:
                if _item_text_content_type_list:
                    _items.append(_item_text_content_type_list.to_dict())
            _dict['text_content_type_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in xml_content_type_list (list)
        _items = []
        if self.xml_content_type_list:
            for _item_xml_content_type_list in self.xml_content_type_list:
                if _item_xml_content_type_list:
                    _items.append(_item_xml_content_type_list.to_dict())
            _dict['xml_content_type_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in dom_restrictions_list (list)
        _items = []
        if self.dom_restrictions_list:
            for _item_dom_restrictions_list in self.dom_restrictions_list:
                if _item_dom_restrictions_list:
                    _items.append(_item_dom_restrictions_list.to_dict())
            _dict['dom_restrictions_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in browser_download_allowlist_list (list)
        _items = []
        if self.browser_download_allowlist_list:
            for _item_browser_download_allowlist_list in self.browser_download_allowlist_list:
                if _item_browser_download_allowlist_list:
                    _items.append(_item_browser_download_allowlist_list.to_dict())
            _dict['browser_download_allowlist_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in browser_do_not_download_extension_list (list)
        _items = []
        if self.browser_do_not_download_extension_list:
            for _item_browser_do_not_download_extension_list in self.browser_do_not_download_extension_list:
                if _item_browser_do_not_download_extension_list:
                    _items.append(_item_browser_do_not_download_extension_list.to_dict())
            _dict['browser_do_not_download_extension_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in browser_do_not_download_content_type_list (list)
        _items = []
        if self.browser_do_not_download_content_type_list:
            for _item_browser_do_not_download_content_type_list in self.browser_do_not_download_content_type_list:
                if _item_browser_do_not_download_content_type_list:
                    _items.append(_item_browser_do_not_download_content_type_list.to_dict())
            _dict['browser_do_not_download_content_type_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in locked_cookie_list (list)
        _items = []
        if self.locked_cookie_list:
            for _item_locked_cookie_list in self.locked_cookie_list:
                if _item_locked_cookie_list:
                    _items.append(_item_locked_cookie_list.to_dict())
            _dict['locked_cookie_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of frameworks_crawl_config
        if self.frameworks_crawl_config:
            _dict['frameworks_crawl_config'] = self.frameworks_crawl_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of crawler_initialization_config
        if self.crawler_initialization_config:
            _dict['crawler_initialization_config'] = self.crawler_initialization_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of crawler_monitoring_config
        if self.crawler_monitoring_config:
            _dict['crawler_monitoring_config'] = self.crawler_monitoring_config.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of CrawlConfig from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "max_scan_time_in_minutes": obj.get("max_scan_time_in_minutes"),
            "max_domain": obj.get("max_domain"),
            "max_crawl_results": obj.get("max_crawl_results"),
            "max_per_web_site_crawl_results": obj.get("max_per_web_site_crawl_results"),
            "max_per_dir_crawl_results": obj.get("max_per_dir_crawl_results"),
            "max_per_link_crawl_results": obj.get("max_per_link_crawl_results"),
            "max_per_normalized_link_crawl_result": obj.get("max_per_normalized_link_crawl_result"),
            "max_per_dir_child_nodes": obj.get("max_per_dir_child_nodes"),
            "max_deny_list_ext_crawl_results": obj.get("max_deny_list_ext_crawl_results"),
            "max_attack_feedback_links_count": obj.get("max_attack_feedback_links_count"),
            "max_per_file_name_crawl_results": obj.get("max_per_file_name_crawl_results"),
            "max_per_query_crawl_results": obj.get("max_per_query_crawl_results"),
            "recursion_depth": obj.get("recursion_depth"),
            "max_dir_depth": obj.get("max_dir_depth"),
            "discovery_depth": obj.get("discovery_depth"),
            "url_repetition_tolerance": obj.get("url_repetition_tolerance"),
            "sequence_repetition_tolerance": obj.get("sequence_repetition_tolerance"),
            "max_reported_images": obj.get("max_reported_images"),
            "max_reported_links": obj.get("max_reported_links"),
            "max_reported_comments": obj.get("max_reported_comments"),
            "max_reported_scripts": obj.get("max_reported_scripts"),
            "max_reported_emails": obj.get("max_reported_emails"),
            "max_reported_forms": obj.get("max_reported_forms"),
            "extract_crawl_browser_storage": obj.get("extract_crawl_browser_storage"),
            "max_browser_page_wait_timeout": obj.get("max_browser_page_wait_timeout"),
            "max_browser_wait_till_request_timeout": obj.get("max_browser_wait_till_request_timeout"),
            "max_browser_dom_depth": obj.get("max_browser_dom_depth"),
            "max_browser_events_per_link": obj.get("max_browser_events_per_link"),
            "max_browser_events_per_crawl_result": obj.get("max_browser_events_per_crawl_result"),
            "max_browser_events_per_dom": obj.get("max_browser_events_per_dom"),
            "max_browser_events_per_browse_dom": obj.get("max_browser_events_per_browse_dom"),
            "max_browser_no_new_resource_dom_count": obj.get("max_browser_no_new_resource_dom_count"),
            "not_inserted_link_count_threshold": obj.get("not_inserted_link_count_threshold"),
            "max_cookies_from_javascript": obj.get("max_cookies_from_javascript"),
            "max_cookies_same_name_from_javascript": obj.get("max_cookies_same_name_from_javascript"),
            "max_days_threshold_good_traffic": obj.get("max_days_threshold_good_traffic"),
            "crawl_prioritization": obj.get("crawl_prioritization"),
            "file_not_found_regex": obj.get("file_not_found_regex"),
            "server_error_regex": obj.get("server_error_regex"),
            "invalid_url_regex_attack": obj.get("invalid_url_regex_attack"),
            "invalid_url_regex_crawl": obj.get("invalid_url_regex_crawl"),
            "nonce_regex": obj.get("nonce_regex"),
            "priority_links_regex": obj.get("priority_links_regex"),
            "lock_cookies": obj.get("lock_cookies"),
            "max_cookie_header_size": obj.get("max_cookie_header_size"),
            "case_sensitivity": obj.get("case_sensitivity"),
            "stay_on_port": obj.get("stay_on_port"),
            "restrict_to_macro": obj.get("restrict_to_macro"),
            "restrict_to_manual_crawling": obj.get("restrict_to_manual_crawling"),
            "restrict_to_seed_list": obj.get("restrict_to_seed_list"),
            "restrict_to_web_service": obj.get("restrict_to_web_service"),
            "restrict_to_selenium": obj.get("restrict_to_selenium"),
            "restrict_to_swagger": obj.get("restrict_to_swagger"),
            "restrict_to_agent_routes": obj.get("restrict_to_agent_routes"),
            "import_cookies_from_traffic": obj.get("import_cookies_from_traffic"),
            "page_equal_threshhold": obj.get("page_equal_threshhold"),
            "page_similar_threshhold": obj.get("page_similar_threshhold"),
            "experimental_crawling": obj.get("experimental_crawling"),
            "flash": obj.get("flash"),
            "enable_advanced_parsers": obj.get("enable_advanced_parsers"),
            "search_for_urls": obj.get("search_for_urls"),
            "cookie_comma_separator": obj.get("cookie_comma_separator"),
            "denylist_contact_forms": obj.get("denylist_contact_forms"),
            "denylist_all_forms": obj.get("denylist_all_forms"),
            "enable_robotstxt_sitemap_crawling": obj.get("enable_robotstxt_sitemap_crawling"),
            "log_dom_contents": obj.get("log_dom_contents"),
            "use_browser_response_caching": obj.get("use_browser_response_caching"),
            "use_browser_response_reference_caching": obj.get("use_browser_response_reference_caching"),
            "remove_content_security_policy": obj.get("remove_content_security_policy"),
            "page_loaded": obj.get("page_loaded"),
            "page_delay_milliseconds": obj.get("page_delay_milliseconds"),
            "page_timeout_milliseconds": obj.get("page_timeout_milliseconds"),
            "mock_images": obj.get("mock_images"),
            "mock_videos": obj.get("mock_videos"),
            "screen_width": obj.get("screen_width"),
            "screen_height": obj.get("screen_height"),
            "screen_responsive": obj.get("screen_responsive"),
            "inject_initial_delay_milliseconds": obj.get("inject_initial_delay_milliseconds"),
            "inject_combo_delay_milliseconds": obj.get("inject_combo_delay_milliseconds"),
            "error_limit_percentage": obj.get("error_limit_percentage"),
            "error_limit_lower_absolute": obj.get("error_limit_lower_absolute"),
            "events_full_selectors_only": obj.get("events_full_selectors_only"),
            "events_add_iframe_events": obj.get("events_add_iframe_events"),
            "dom_element_selector_type": obj.get("dom_element_selector_type"),
            "disable_before_unload": obj.get("disable_before_unload"),
            "seed_url_list": [SeedUrl.from_dict(_item) for _item in obj["seed_url_list"]] if obj.get("seed_url_list") is not None else None,
            "scope_constraint_list": [ScopeConstraint.from_dict(_item) for _item in obj["scope_constraint_list"]] if obj.get("scope_constraint_list") is not None else None,
            "deny_list_extension_list": [DenyListExtension.from_dict(_item) for _item in obj["deny_list_extension_list"]] if obj.get("deny_list_extension_list") is not None else None,
            "gray_list_extension_list": [GrayListExtension.from_dict(_item) for _item in obj["gray_list_extension_list"]] if obj.get("gray_list_extension_list") is not None else None,
            "binary_extension_list": [BinaryExtension.from_dict(_item) for _item in obj["binary_extension_list"]] if obj.get("binary_extension_list") is not None else None,
            "text_extension_list": [TextExtension.from_dict(_item) for _item in obj["text_extension_list"]] if obj.get("text_extension_list") is not None else None,
            "binary_content_type_list": [BinaryContentType.from_dict(_item) for _item in obj["binary_content_type_list"]] if obj.get("binary_content_type_list") is not None else None,
            "html_content_type_list": [HtmlContentType.from_dict(_item) for _item in obj["html_content_type_list"]] if obj.get("html_content_type_list") is not None else None,
            "text_content_type_list": [TextContentType.from_dict(_item) for _item in obj["text_content_type_list"]] if obj.get("text_content_type_list") is not None else None,
            "xml_content_type_list": [XmlContentType.from_dict(_item) for _item in obj["xml_content_type_list"]] if obj.get("xml_content_type_list") is not None else None,
            "dom_restrictions_list": [DomRestrictions.from_dict(_item) for _item in obj["dom_restrictions_list"]] if obj.get("dom_restrictions_list") is not None else None,
            "browser_download_allowlist_list": [BrowserDownloadAllowlist.from_dict(_item) for _item in obj["browser_download_allowlist_list"]] if obj.get("browser_download_allowlist_list") is not None else None,
            "browser_do_not_download_extension_list": [BrowserDoNotDownloadExtension.from_dict(_item) for _item in obj["browser_do_not_download_extension_list"]] if obj.get("browser_do_not_download_extension_list") is not None else None,
            "browser_do_not_download_content_type_list": [BrowserDoNotDownloadContentType.from_dict(_item) for _item in obj["browser_do_not_download_content_type_list"]] if obj.get("browser_do_not_download_content_type_list") is not None else None,
            "locked_cookie_list": [LockedCookie.from_dict(_item) for _item in obj["locked_cookie_list"]] if obj.get("locked_cookie_list") is not None else None,
            "frameworks_crawl_config": FrameworksCrawlConfig.from_dict(obj["frameworks_crawl_config"]) if obj.get("frameworks_crawl_config") is not None else None,
            "crawler_initialization_config": CrawlerInitializationConfig.from_dict(obj["crawler_initialization_config"]) if obj.get("crawler_initialization_config") is not None else None,
            "crawler_monitoring_config": CrawlerMonitoringConfig.from_dict(obj["crawler_monitoring_config"]) if obj.get("crawler_monitoring_config") is not None else None
        })
        return _obj


