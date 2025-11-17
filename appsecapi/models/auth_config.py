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
from appsecapi.models.browser_form_login_config import BrowserFormLoginConfig
from appsecapi.models.hmac_config import HmacConfig
from appsecapi.models.http_auth_ext import HttpAuthExt
from appsecapi.models.macro_file import MacroFile
from appsecapi.models.msal_config import MsalConfig
from appsecapi.models.oauth_config import OauthConfig
from appsecapi.models.one_time_password_config import OneTimePasswordConfig
from appsecapi.models.scope_constraint import ScopeConstraint
from appsecapi.models.selenium_file import SeleniumFile
from appsecapi.models.token_replacement import TokenReplacement
from appsecapi.models.traffic_file import TrafficFile
from appsecapi.models.web_service_auth_config import WebServiceAuthConfig
from typing import Optional, Set
from typing_extensions import Self

class AuthConfig(BaseModel):
    """
    AuthConfig
    """ # noqa: E501
    type: Optional[StrictStr] = None
    http_auth: Optional[StrictBool] = None
    relogin_after_session_loss: Optional[StrictBool] = None
    logout_detection: Optional[StrictBool] = None
    assume_successful_login: Optional[StrictBool] = None
    verify_not_loggedin: Optional[StrictBool] = None
    postpone_login_action: Optional[StrictBool] = None
    warning_only_on_login_fail: Optional[StrictBool] = None
    create_non_authenticated_session: Optional[StrictBool] = None
    treat_failed_relogin_as_error: Optional[StrictBool] = None
    restart_proxy_before_relogin: Optional[StrictBool] = None
    template_login_macro: Optional[StrictBool] = None
    denylist_single_password_forms: Optional[StrictBool] = None
    denylist_multi_password_forms: Optional[StrictBool] = None
    reset_cookies: Optional[StrictBool] = None
    do_not_update_cookies_from_requests: Optional[StrictBool] = None
    username_form: Optional[StrictStr] = None
    password_form: Optional[StrictStr] = None
    username_http: Optional[StrictStr] = None
    password_http: Optional[StrictStr] = None
    auto_logon_security: Optional[StrictStr] = None
    login_link_regex: Optional[StrictStr] = None
    logged_in_regex: Optional[StrictStr] = None
    logged_in_header_regex: Optional[StrictStr] = None
    session_loss_regex: Optional[StrictStr] = None
    session_loss_header_regex: Optional[StrictStr] = None
    logout_link_regex: Optional[StrictStr] = None
    logout_post_body_regex: Optional[StrictStr] = None
    canary_page: Optional[StrictStr] = None
    session_loss_on_canary_page_regex: Optional[StrictStr] = None
    session_loss_on_canary_page_header_regex: Optional[StrictStr] = None
    session_cookie_regex: Optional[StrictStr] = None
    session_cookie_lifespan: Optional[Union[StrictFloat, StrictInt]] = None
    url_session_token_regex: Optional[StrictStr] = None
    post_session_token_regex: Optional[StrictStr] = None
    response_body_token_regex: Optional[StrictStr] = None
    second_response_body_token_regex: Optional[StrictStr] = None
    http_header_with_token_replacement: Optional[StrictStr] = None
    second_http_header_with_token_replacement: Optional[StrictStr] = None
    logout_detection_frequency: Optional[StrictInt] = None
    discovery_max_links: Optional[StrictInt] = None
    login_max_links: Optional[StrictInt] = None
    discovery_depth: Optional[StrictInt] = None
    login_depth: Optional[StrictInt] = None
    max_macro_relogin_attempts: Optional[StrictInt] = None
    discovery_prioritization: Optional[StrictStr] = None
    login_prioritization: Optional[StrictStr] = None
    remote_bootstrap_timeout_minutes: Optional[StrictInt] = None
    seed_link: Optional[StrictStr] = None
    discover_login_form: Optional[StrictBool] = None
    use_browser_form_login: Optional[StrictBool] = None
    use_single_browser: Optional[StrictBool] = None
    ping_frequency: Optional[StrictInt] = None
    ping_url: Optional[StrictStr] = None
    redact_log_files: Optional[StrictBool] = None
    scope_constraint_list: Optional[List[ScopeConstraint]] = None
    http_auth_ext_list: Optional[List[HttpAuthExt]] = None
    token_replacement_list: Optional[List[TokenReplacement]] = None
    hmac_config: Optional[HmacConfig] = None
    oauth_config: Optional[OauthConfig] = None
    msal_config: Optional[MsalConfig] = None
    macro_file: Optional[MacroFile] = None
    web_service_auth_config: Optional[WebServiceAuthConfig] = None
    selenium_file: Optional[SeleniumFile] = None
    traffic_file: Optional[TrafficFile] = None
    browser_form_login_config: Optional[BrowserFormLoginConfig] = None
    one_time_password_config: Optional[OneTimePasswordConfig] = None
    oauth: Optional[StrictBool] = None
    __properties: ClassVar[List[str]] = ["type", "http_auth", "relogin_after_session_loss", "logout_detection", "assume_successful_login", "verify_not_loggedin", "postpone_login_action", "warning_only_on_login_fail", "create_non_authenticated_session", "treat_failed_relogin_as_error", "restart_proxy_before_relogin", "template_login_macro", "denylist_single_password_forms", "denylist_multi_password_forms", "reset_cookies", "do_not_update_cookies_from_requests", "username_form", "password_form", "username_http", "password_http", "auto_logon_security", "login_link_regex", "logged_in_regex", "logged_in_header_regex", "session_loss_regex", "session_loss_header_regex", "logout_link_regex", "logout_post_body_regex", "canary_page", "session_loss_on_canary_page_regex", "session_loss_on_canary_page_header_regex", "session_cookie_regex", "session_cookie_lifespan", "url_session_token_regex", "post_session_token_regex", "response_body_token_regex", "second_response_body_token_regex", "http_header_with_token_replacement", "second_http_header_with_token_replacement", "logout_detection_frequency", "discovery_max_links", "login_max_links", "discovery_depth", "login_depth", "max_macro_relogin_attempts", "discovery_prioritization", "login_prioritization", "remote_bootstrap_timeout_minutes", "seed_link", "discover_login_form", "use_browser_form_login", "use_single_browser", "ping_frequency", "ping_url", "redact_log_files", "scope_constraint_list", "http_auth_ext_list", "token_replacement_list", "hmac_config", "oauth_config", "msal_config", "macro_file", "web_service_auth_config", "selenium_file", "traffic_file", "browser_form_login_config", "one_time_password_config", "oauth"]

    @field_validator('type')
    def type_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['NONE', 'FORM', 'MACRO', 'SESSION_TAKEOVER', 'SELENIUM', 'TRAFFIC', 'REMOTE_BOOTSTRAP']):
            raise ValueError("must be one of enum values ('NONE', 'FORM', 'MACRO', 'SESSION_TAKEOVER', 'SELENIUM', 'TRAFFIC', 'REMOTE_BOOTSTRAP')")
        return value

    @field_validator('auto_logon_security')
    def auto_logon_security_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['LOW', 'MEDIUM', 'HIGH']):
            raise ValueError("must be one of enum values ('LOW', 'MEDIUM', 'HIGH')")
        return value

    @field_validator('discovery_prioritization')
    def discovery_prioritization_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['FIRST_IN_FIRST_OUT', 'SMART', 'DIRECTORY_BREADTH_FIRST', 'FOUND_BREADTH_FIRST', 'FOUND_DEPTH_FIRST', 'JUICY', 'LOGIN_FORM_DISCOVERY', 'LOGIN']):
            raise ValueError("must be one of enum values ('FIRST_IN_FIRST_OUT', 'SMART', 'DIRECTORY_BREADTH_FIRST', 'FOUND_BREADTH_FIRST', 'FOUND_DEPTH_FIRST', 'JUICY', 'LOGIN_FORM_DISCOVERY', 'LOGIN')")
        return value

    @field_validator('login_prioritization')
    def login_prioritization_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['FIRST_IN_FIRST_OUT', 'SMART', 'DIRECTORY_BREADTH_FIRST', 'FOUND_BREADTH_FIRST', 'FOUND_DEPTH_FIRST', 'JUICY', 'LOGIN_FORM_DISCOVERY', 'LOGIN']):
            raise ValueError("must be one of enum values ('FIRST_IN_FIRST_OUT', 'SMART', 'DIRECTORY_BREADTH_FIRST', 'FOUND_BREADTH_FIRST', 'FOUND_DEPTH_FIRST', 'JUICY', 'LOGIN_FORM_DISCOVERY', 'LOGIN')")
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
        """Create an instance of AuthConfig from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in scope_constraint_list (list)
        _items = []
        if self.scope_constraint_list:
            for _item_scope_constraint_list in self.scope_constraint_list:
                if _item_scope_constraint_list:
                    _items.append(_item_scope_constraint_list.to_dict())
            _dict['scope_constraint_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in http_auth_ext_list (list)
        _items = []
        if self.http_auth_ext_list:
            for _item_http_auth_ext_list in self.http_auth_ext_list:
                if _item_http_auth_ext_list:
                    _items.append(_item_http_auth_ext_list.to_dict())
            _dict['http_auth_ext_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in token_replacement_list (list)
        _items = []
        if self.token_replacement_list:
            for _item_token_replacement_list in self.token_replacement_list:
                if _item_token_replacement_list:
                    _items.append(_item_token_replacement_list.to_dict())
            _dict['token_replacement_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of hmac_config
        if self.hmac_config:
            _dict['hmac_config'] = self.hmac_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of oauth_config
        if self.oauth_config:
            _dict['oauth_config'] = self.oauth_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of msal_config
        if self.msal_config:
            _dict['msal_config'] = self.msal_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of macro_file
        if self.macro_file:
            _dict['macro_file'] = self.macro_file.to_dict()
        # override the default output from pydantic by calling `to_dict()` of web_service_auth_config
        if self.web_service_auth_config:
            _dict['web_service_auth_config'] = self.web_service_auth_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of selenium_file
        if self.selenium_file:
            _dict['selenium_file'] = self.selenium_file.to_dict()
        # override the default output from pydantic by calling `to_dict()` of traffic_file
        if self.traffic_file:
            _dict['traffic_file'] = self.traffic_file.to_dict()
        # override the default output from pydantic by calling `to_dict()` of browser_form_login_config
        if self.browser_form_login_config:
            _dict['browser_form_login_config'] = self.browser_form_login_config.to_dict()
        # override the default output from pydantic by calling `to_dict()` of one_time_password_config
        if self.one_time_password_config:
            _dict['one_time_password_config'] = self.one_time_password_config.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of AuthConfig from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "type": obj.get("type"),
            "http_auth": obj.get("http_auth"),
            "relogin_after_session_loss": obj.get("relogin_after_session_loss"),
            "logout_detection": obj.get("logout_detection"),
            "assume_successful_login": obj.get("assume_successful_login"),
            "verify_not_loggedin": obj.get("verify_not_loggedin"),
            "postpone_login_action": obj.get("postpone_login_action"),
            "warning_only_on_login_fail": obj.get("warning_only_on_login_fail"),
            "create_non_authenticated_session": obj.get("create_non_authenticated_session"),
            "treat_failed_relogin_as_error": obj.get("treat_failed_relogin_as_error"),
            "restart_proxy_before_relogin": obj.get("restart_proxy_before_relogin"),
            "template_login_macro": obj.get("template_login_macro"),
            "denylist_single_password_forms": obj.get("denylist_single_password_forms"),
            "denylist_multi_password_forms": obj.get("denylist_multi_password_forms"),
            "reset_cookies": obj.get("reset_cookies"),
            "do_not_update_cookies_from_requests": obj.get("do_not_update_cookies_from_requests"),
            "username_form": obj.get("username_form"),
            "password_form": obj.get("password_form"),
            "username_http": obj.get("username_http"),
            "password_http": obj.get("password_http"),
            "auto_logon_security": obj.get("auto_logon_security"),
            "login_link_regex": obj.get("login_link_regex"),
            "logged_in_regex": obj.get("logged_in_regex"),
            "logged_in_header_regex": obj.get("logged_in_header_regex"),
            "session_loss_regex": obj.get("session_loss_regex"),
            "session_loss_header_regex": obj.get("session_loss_header_regex"),
            "logout_link_regex": obj.get("logout_link_regex"),
            "logout_post_body_regex": obj.get("logout_post_body_regex"),
            "canary_page": obj.get("canary_page"),
            "session_loss_on_canary_page_regex": obj.get("session_loss_on_canary_page_regex"),
            "session_loss_on_canary_page_header_regex": obj.get("session_loss_on_canary_page_header_regex"),
            "session_cookie_regex": obj.get("session_cookie_regex"),
            "session_cookie_lifespan": obj.get("session_cookie_lifespan"),
            "url_session_token_regex": obj.get("url_session_token_regex"),
            "post_session_token_regex": obj.get("post_session_token_regex"),
            "response_body_token_regex": obj.get("response_body_token_regex"),
            "second_response_body_token_regex": obj.get("second_response_body_token_regex"),
            "http_header_with_token_replacement": obj.get("http_header_with_token_replacement"),
            "second_http_header_with_token_replacement": obj.get("second_http_header_with_token_replacement"),
            "logout_detection_frequency": obj.get("logout_detection_frequency"),
            "discovery_max_links": obj.get("discovery_max_links"),
            "login_max_links": obj.get("login_max_links"),
            "discovery_depth": obj.get("discovery_depth"),
            "login_depth": obj.get("login_depth"),
            "max_macro_relogin_attempts": obj.get("max_macro_relogin_attempts"),
            "discovery_prioritization": obj.get("discovery_prioritization"),
            "login_prioritization": obj.get("login_prioritization"),
            "remote_bootstrap_timeout_minutes": obj.get("remote_bootstrap_timeout_minutes"),
            "seed_link": obj.get("seed_link"),
            "discover_login_form": obj.get("discover_login_form"),
            "use_browser_form_login": obj.get("use_browser_form_login"),
            "use_single_browser": obj.get("use_single_browser"),
            "ping_frequency": obj.get("ping_frequency"),
            "ping_url": obj.get("ping_url"),
            "redact_log_files": obj.get("redact_log_files"),
            "scope_constraint_list": [ScopeConstraint.from_dict(_item) for _item in obj["scope_constraint_list"]] if obj.get("scope_constraint_list") is not None else None,
            "http_auth_ext_list": [HttpAuthExt.from_dict(_item) for _item in obj["http_auth_ext_list"]] if obj.get("http_auth_ext_list") is not None else None,
            "token_replacement_list": [TokenReplacement.from_dict(_item) for _item in obj["token_replacement_list"]] if obj.get("token_replacement_list") is not None else None,
            "hmac_config": HmacConfig.from_dict(obj["hmac_config"]) if obj.get("hmac_config") is not None else None,
            "oauth_config": OauthConfig.from_dict(obj["oauth_config"]) if obj.get("oauth_config") is not None else None,
            "msal_config": MsalConfig.from_dict(obj["msal_config"]) if obj.get("msal_config") is not None else None,
            "macro_file": MacroFile.from_dict(obj["macro_file"]) if obj.get("macro_file") is not None else None,
            "web_service_auth_config": WebServiceAuthConfig.from_dict(obj["web_service_auth_config"]) if obj.get("web_service_auth_config") is not None else None,
            "selenium_file": SeleniumFile.from_dict(obj["selenium_file"]) if obj.get("selenium_file") is not None else None,
            "traffic_file": TrafficFile.from_dict(obj["traffic_file"]) if obj.get("traffic_file") is not None else None,
            "browser_form_login_config": BrowserFormLoginConfig.from_dict(obj["browser_form_login_config"]) if obj.get("browser_form_login_config") is not None else None,
            "one_time_password_config": OneTimePasswordConfig.from_dict(obj["one_time_password_config"]) if obj.get("one_time_password_config") is not None else None,
            "oauth": obj.get("oauth")
        })
        return _obj


