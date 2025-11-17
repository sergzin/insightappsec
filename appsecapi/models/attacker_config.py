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

from pydantic import BaseModel, ConfigDict, StrictBool, StrictInt, StrictStr, field_validator
from typing import Any, ClassVar, Dict, List, Optional
from appsecapi.models.default_do_not_attack_param import DefaultDoNotAttackParam
from appsecapi.models.scope_constraint import ScopeConstraint
from appsecapi.models.user_do_not_attack_param import UserDoNotAttackParam
from typing import Optional, Set
from typing_extensions import Self

class AttackerConfig(BaseModel):
    """
    AttackerConfig
    """ # noqa: E501
    parameters_to_attack_before_limiting_attacks: Optional[StrictInt] = None
    links_to_attack_before_limiting_attacks: Optional[StrictInt] = None
    max_same_name_parameter_attack_points: Optional[StrictInt] = None
    max_same_cookie_parameter_attack_points: Optional[StrictInt] = None
    max_same_name_parameter_attack_points_per_link: Optional[StrictInt] = None
    max_parameter_attack_points_per_link: Optional[StrictInt] = None
    max_normalized_same_name_parameter_attack_points_per_link: Optional[StrictInt] = None
    apply_crawler_constraints: Optional[StrictBool] = None
    max_number_of_scheduled_passive_attacks: Optional[StrictInt] = None
    min_cookie_lifetime_for_attacks: Optional[StrictInt] = None
    max404_findings_per_module: Optional[StrictInt] = None
    exclude_low_confidence_findings: Optional[StrictBool] = None
    out_of_band_host: Optional[StrictStr] = None
    max_severity_for_traffic_reduction: Optional[StrictStr] = None
    min_response_size_for_traffic_reduction: Optional[StrictInt] = None
    scope_constraint_list: Optional[List[ScopeConstraint]] = None
    default_do_not_attack_param_list: Optional[List[DefaultDoNotAttackParam]] = None
    user_do_not_attack_param_list: Optional[List[UserDoNotAttackParam]] = None
    __properties: ClassVar[List[str]] = ["parameters_to_attack_before_limiting_attacks", "links_to_attack_before_limiting_attacks", "max_same_name_parameter_attack_points", "max_same_cookie_parameter_attack_points", "max_same_name_parameter_attack_points_per_link", "max_parameter_attack_points_per_link", "max_normalized_same_name_parameter_attack_points_per_link", "apply_crawler_constraints", "max_number_of_scheduled_passive_attacks", "min_cookie_lifetime_for_attacks", "max404_findings_per_module", "exclude_low_confidence_findings", "out_of_band_host", "max_severity_for_traffic_reduction", "min_response_size_for_traffic_reduction", "scope_constraint_list", "default_do_not_attack_param_list", "user_do_not_attack_param_list"]

    @field_validator('max_severity_for_traffic_reduction')
    def max_severity_for_traffic_reduction_validate_enum(cls, value):
        """Validates the enum"""
        if value is None:
            return value

        if value not in set(['SAFE', 'INFORMATIONAL', 'LOW', 'MEDIUM', 'HIGH']):
            raise ValueError("must be one of enum values ('SAFE', 'INFORMATIONAL', 'LOW', 'MEDIUM', 'HIGH')")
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
        """Create an instance of AttackerConfig from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in default_do_not_attack_param_list (list)
        _items = []
        if self.default_do_not_attack_param_list:
            for _item_default_do_not_attack_param_list in self.default_do_not_attack_param_list:
                if _item_default_do_not_attack_param_list:
                    _items.append(_item_default_do_not_attack_param_list.to_dict())
            _dict['default_do_not_attack_param_list'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in user_do_not_attack_param_list (list)
        _items = []
        if self.user_do_not_attack_param_list:
            for _item_user_do_not_attack_param_list in self.user_do_not_attack_param_list:
                if _item_user_do_not_attack_param_list:
                    _items.append(_item_user_do_not_attack_param_list.to_dict())
            _dict['user_do_not_attack_param_list'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of AttackerConfig from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "parameters_to_attack_before_limiting_attacks": obj.get("parameters_to_attack_before_limiting_attacks"),
            "links_to_attack_before_limiting_attacks": obj.get("links_to_attack_before_limiting_attacks"),
            "max_same_name_parameter_attack_points": obj.get("max_same_name_parameter_attack_points"),
            "max_same_cookie_parameter_attack_points": obj.get("max_same_cookie_parameter_attack_points"),
            "max_same_name_parameter_attack_points_per_link": obj.get("max_same_name_parameter_attack_points_per_link"),
            "max_parameter_attack_points_per_link": obj.get("max_parameter_attack_points_per_link"),
            "max_normalized_same_name_parameter_attack_points_per_link": obj.get("max_normalized_same_name_parameter_attack_points_per_link"),
            "apply_crawler_constraints": obj.get("apply_crawler_constraints"),
            "max_number_of_scheduled_passive_attacks": obj.get("max_number_of_scheduled_passive_attacks"),
            "min_cookie_lifetime_for_attacks": obj.get("min_cookie_lifetime_for_attacks"),
            "max404_findings_per_module": obj.get("max404_findings_per_module"),
            "exclude_low_confidence_findings": obj.get("exclude_low_confidence_findings"),
            "out_of_band_host": obj.get("out_of_band_host"),
            "max_severity_for_traffic_reduction": obj.get("max_severity_for_traffic_reduction"),
            "min_response_size_for_traffic_reduction": obj.get("min_response_size_for_traffic_reduction"),
            "scope_constraint_list": [ScopeConstraint.from_dict(_item) for _item in obj["scope_constraint_list"]] if obj.get("scope_constraint_list") is not None else None,
            "default_do_not_attack_param_list": [DefaultDoNotAttackParam.from_dict(_item) for _item in obj["default_do_not_attack_param_list"]] if obj.get("default_do_not_attack_param_list") is not None else None,
            "user_do_not_attack_param_list": [UserDoNotAttackParam.from_dict(_item) for _item in obj["user_do_not_attack_param_list"]] if obj.get("user_do_not_attack_param_list") is not None else None
        })
        return _obj


