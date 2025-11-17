# coding: utf-8

# flake8: noqa

"""
    InsightAppSec API

    <p>Welcome to the reference documentation for the public APIs available for InsightAppSec.</p><p>Here are a few resources to help you learn how to start using our APIs:</p><ul><li><a href='https://insight.help.rapid7.com/docs/api-overview'>Learn about basic concepts and capabilities</a></li><li><a href='https://insight.help.rapid7.com/docs/managing-platform-api-keys'>Get an Insight platform API key to set up authentication</a></li><li><a href='https://insight.help.rapid7.com/docs/product-apis'>See available Insight product APIs</a></li><li><a href='https://insightappsec.help.rapid7.com/docs'>Learn more about InsightAppSec</a></li></ul><p>After you've got the basics down, you can use this API guide to find examples of requests and responses.</p></p><h2>Permissions</h2><p>This API uses the platform role of a user's API key to inherit a set of permissions.</p><p><b>Notes</b>:<li>Platform Admins do not require explicit access to an App in order to see it, or anything associated with it</li><li>Organization keys will inherit Product Admin permissions.</li></p><table><thead><tr><th>Role</th><th>Permissions</th></tr></thead><tbody><tr><td>Product Admin</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Manage Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Administer Vulnerability Comments</code></li><li><code>Manage Engines</code></li><li><code>Manage Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Global Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Write</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Manage Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Only</td><td><li><code>Read Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Read Scan Configs</code><li><code>Read Scans</code></li><li><code>Read Vulnerabilities</code></li><li><code>Read Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Read Schedules</code></li><li><code>Read Blackouts</code></li><li><code>Read Files</code></li><li><code>Read Tags</code></li><li><code>Read PDF Report</code></li></td></tr></tbody><table><a href=\"#pagination\"><h2 id=\"pagination\">Pagination Parameters</h2></a><p>The following query parameters can be used to control the order, offset and size of the returned data</p><table><thead><tr><th>Parameter</th><th>Description</th><th>Example</th></tr></thead><tbody><tr><td><code>index</code></td><td><p>The 0-based index of the page of data desired (default: 0)<p></td><td><code>?index=2</code></td></tr><tr><td><code>size</code></td><td><p>The size of the page of data desired (min: 1, max: 1000, default: 50)<p></td><td><code>?size=10</code></td></tr><tr><td><code>sort</code></td><td><p>The sort terms and (optional) directions for the desired ordering of data (default: specific to each resource)<p></td><td><code>?sort=scan.submit_time,DESC,scan.status</code></td></tr><tr><td><code>page-token</code></td><td><p>The page token, used as an alternative to <code>index</code> (default: Not provided)<p></td><td><code>?page-token=NDM0NTk0NTIyOjo6X1M6OjpiYW5hbmFz</code></td></tr></tbody></table><h3>Paging using a page token</h3><p>When intending to page beyond the 10,000th result, or as an alternative to using the <code>index</code> query parameter, the <code>page-token</code> option may be used instead. After retrieving the first page, the <code>page_token</code> will be present in the <code>metadata</code> section of the response.<br />For example, with <code>size=99</code>, <code>index=0</code> to <code>index=99</code> may be used. To load the next page, use the <code>page_token</code> value used in the response e.g. <code>?page-token=NDM0NTk0NTIyO</code> </p><h2>Creating resources</h2><p>As is generally the accepted practice with REST-ful APIs, creating a resource can be performed by sending an appropriately formatted POST request. Any ID provided for a new resource in a POST request <i>body</i> will simply be ignored (and a new one generated internally and returned as part of the resource in subsequent GET requests), and POST requests to URLs following a format similar to <code>.../resource/<ID></code> are unsupported and should respond with <code>415 Method Not Allowed</code>. All requests which successfully create a resource and respond with <code>201 Created</code> will contain a <code>Location</code> header the value of which is an absolute URI for the resource (the ID of which can be determined as the last section of the path in the given URI). For example:<br /><code>Location: https://us.api.insight.rapid7.com/ias/v1/scans/12345678-1234-5678-90AB-1234567890AB</code></p><h2>Date, Time and Timezone Support</h2><p>The value of date and date-time type properties are fixed to the common ISO-8601 format. Unless otherwise specified, all date or date-time data in response bodies are expressed in UTC, and it is also expected that data provided in request bodies are also expressed in UTC.</p><h3>Schedules and Blackouts</h3><p>The <code>first_start</code> and <code>first_end</code> properties of both Blackouts and Schedules, and the <code>last_start</code> property of Blackouts may be specified with a timezone. If the timezone is not specified, it is assumed to be UTC. For example:<br /><code>2019-08-12T14:00:00.000000Z[Asia/Tokyo]</code><br />It is also possible to specify the timezone as an offset of either <code>GMT</code> or <code>UTC</code>. For example:<br /><code>2019-09-04T15:00:00.000000Z[GMT+03:00]</code></p><table><thead><tr><th>Value</th><th>Format</th><th>Notes</th></tr></thead><tbody><tr><td>Date</td><td>YYYY-MM-DD</td><td>Defaults to 12 am UTC (if used for a date &amp; time)</td></tr><tr><td>Date &amp; time only</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]</td><td>Defaults to UTC</td></tr><tr><td>Date &amp; time in UTC</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z</td><td></td></tr><tr><td>Date &amp; time with specific timezone</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z[TimeZoneId]</td><td></td></tr></tbody></table><h2>Searching and Filtering</h2><p>One characteristic of a powerful API is support for complex search and filtering of resources using a flexible query language. It is entirely possible to provide basic search and filtering functionality on standard GET resource collection operations using HTTP query parameters, but this becomes restrictive when attempting to encode boolean logic. Other solutions are also possible but come with equally restrictive compromises. The most effective way to facilitate this complex search and filtering is to provide it as a top-level API with a robust Domain-Specific Language (DSL).</p><p>For simple data retrieval that supports paging and sorting functionality, use the traditional resource-specific GET collection operations; for more complex data retrieval that supports a user-crafted query DSL, use the global Search operation.</p><h2>Errors</h2><p>Any response from the API with an HTTP Status Code in the 4xx or 5xx range indicates an error. If in the 4xx range it indicates a client-side error, where in the 5xx range it indicates a server-side error. All responses indicating an error should be JSON formatted, and contain both a \"status\" and a \"message\" property indicating the cause of the error, a \"r7-correlation-id\" header should also always be returned in the format of a UUID, which uniquely identifies the HTTP exchange that took place and caused the error (this header is present on <i>every</i> request). On some occasions, an \"error_code\" property will be included in the response body, which can provide the support team further context into the cause of the error in cases where the message is not explicitly clear.</p><p>When contacting support about error responses received from the API, please attempt to include, at minimum:<ul><li>A description of the requests intent</li><li>The request URL</li><li>The request body</li><li>The error response body</li><li>The error response \"r7-correlation-id\" header</li></ul></p><h3>Validation Errors</h3><p>Specifically, when a response with an HTTP Status Code of 422 is returned, this indicates a validation error, almost always received in a response from a non-idempotent request (normally PUT, POST or DELETE). In this case, there should be an additional \"errors\" property included in the JSON response body that should describe the cause of the validation exception; this will almost always require a modification to the request body to resolve. </p>

    The version of the OpenAPI document: v1
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501


__version__ = "1.0.0"

# Define package exports
__all__ = [
    "AppsApi",
    "AttackTemplatesApi",
    "BlackoutsApi",
    "EngineGroupsApi",
    "EnginesApi",
    "FilesApi",
    "ReportsApi",
    "ScanConfigsApi",
    "ScansApi",
    "SchedulesApi",
    "SearchApi",
    "TagsApi",
    "TargetsApi",
    "VariancesDocumentationApi",
    "VulnerabilitiesApi",
    "VulnerabilityCommentsApi",
    "VulnerabilityHistoryApi",
    "ApiResponse",
    "ApiClient",
    "Configuration",
    "OpenApiException",
    "ApiTypeError",
    "ApiValueError",
    "ApiKeyError",
    "ApiAttributeError",
    "ApiException",
    "AlfDataFile",
    "App",
    "AttackDocumentation",
    "AttackMetadata",
    "AttackModule",
    "AttackTemplate",
    "AttackerConfig",
    "AuthConfig",
    "AutoSequenceConfig",
    "BinaryContentType",
    "BinaryExtension",
    "Blackout",
    "BrowserDoNotDownloadContentType",
    "BrowserDoNotDownloadExtension",
    "BrowserDownloadAllowlist",
    "BrowserFormLoginConfig",
    "ChatbotConfig",
    "ChromeHostConfig",
    "CrawlConfig",
    "CrawlerInitializationConfig",
    "CrawlerMonitoringConfig",
    "CredentialResource",
    "CustomHeaders",
    "CustomParameterFile",
    "DefaultDoNotAttackParam",
    "DenyListExtension",
    "DomElementRestriction",
    "DomRestrictions",
    "Engine",
    "EngineAssignment",
    "EngineGroup",
    "EntityModelApp",
    "EntityModelAttackTemplate",
    "EntityModelBlackout",
    "EntityModelEngine",
    "EntityModelEngineGroup",
    "EntityModelFile",
    "EntityModelReport",
    "EntityModelScan",
    "EntityModelScanConfig",
    "EntityModelSchedule",
    "EntityModelTag",
    "EntityModelTarget",
    "EntityModelVulnerability",
    "EntityModelVulnerabilityComment",
    "EntityModelVulnerabilityDiscovery",
    "Error",
    "Exchange",
    "File",
    "FrameworkConfig",
    "FrameworksCrawlConfig",
    "Frequency",
    "GlobalTokenReplacement",
    "GraphQlConfigObject",
    "GrayListExtension",
    "HmacConfig",
    "HtmlContentType",
    "HttpAuthExt",
    "HttpHeadersConfig",
    "HttpParameter",
    "IdResource",
    "Link",
    "LockedCookie",
    "LogEvent",
    "LuxorPageable",
    "MacroConfig",
    "MacroFile",
    "MacroFile1",
    "ManualCrawlingConfig",
    "ManualSequenceConfig",
    "ModuleConfig",
    "ModuleMetadata",
    "MsalConfig",
    "MsalConfigTokenRefreshPeriod",
    "MsalConfigTokenRefreshPeriodUnitsInner",
    "MultiRegexUrlParserConfig",
    "NetworkSettingsConfig",
    "OAuthCustomField",
    "OauthConfig",
    "OneTimePasswordConfig",
    "OneTimeTokenConfig",
    "PageApp",
    "PageAttackTemplate",
    "PageBlackout",
    "PageEngine",
    "PageEngineGroup",
    "PageFile",
    "PageMetadata",
    "PageObject",
    "PageReport",
    "PageScan",
    "PageScanConfig",
    "PageSchedule",
    "PageTag",
    "PageTarget",
    "PageVulnerability",
    "PageVulnerabilityComment",
    "PageVulnerabilityDiscovery",
    "ParameterParserConfig",
    "ParameterTrainingConfig",
    "ParameterValue",
    "ParameterValueConfig",
    "PerformanceConfig",
    "ProxyConfig",
    "ProxyExclusions",
    "ReadOnlyIdResource",
    "ReferenceResource",
    "Report",
    "ReportGeneration",
    "RequiredIdResource",
    "RootCause",
    "Scan",
    "ScanConfig",
    "ScanConfigOptions",
    "ScanExecutionDetails",
    "ScanModuleParameterFiles",
    "ScanStateActionResource",
    "ScanSubmitter",
    "ScanVerificationResource",
    "Schedule",
    "ScopeConstraint",
    "SearchRequest",
    "SeedUrl",
    "SeleniumConfig",
    "SeleniumFile",
    "SequenceConfig",
    "SequenceIgnoreContentType",
    "SequenceIgnoreExtension",
    "SequenceRequest",
    "Sort",
    "SpecializedScanParamsResource",
    "SslCertConfig",
    "StandardUrlParserConfig",
    "StringReferenceResource",
    "SwaggerFile",
    "Tag",
    "Target",
    "TextContentType",
    "TextExtension",
    "TokenReplacement",
    "TokenReplacementConfig",
    "TrafficFile",
    "TrafficHeader",
    "TrainingParameter",
    "UserDoNotAttackParam",
    "ValidationError",
    "ValidationErrors",
    "Variance",
    "VarianceDocumentation",
    "VarianceFilterRequest",
    "Vulnerability",
    "VulnerabilityChange",
    "VulnerabilityComment",
    "VulnerabilityDiscovery",
    "VulnerabilityUpdate",
    "VulnerabilityUpdateSource",
    "WebDriverConfig",
    "WebServiceAuthConfig",
    "WebServiceConfig",
    "WebServiceParameter",
    "Wsdl",
    "XmlContentType",
]

# import apis into sdk package
from appsecapi.api.apps_api import AppsApi as AppsApi
from appsecapi.api.attack_templates_api import AttackTemplatesApi as AttackTemplatesApi
from appsecapi.api.blackouts_api import BlackoutsApi as BlackoutsApi
from appsecapi.api.engine_groups_api import EngineGroupsApi as EngineGroupsApi
from appsecapi.api.engines_api import EnginesApi as EnginesApi
from appsecapi.api.files_api import FilesApi as FilesApi
from appsecapi.api.reports_api import ReportsApi as ReportsApi
from appsecapi.api.scan_configs_api import ScanConfigsApi as ScanConfigsApi
from appsecapi.api.scans_api import ScansApi as ScansApi
from appsecapi.api.schedules_api import SchedulesApi as SchedulesApi
from appsecapi.api.search_api import SearchApi as SearchApi
from appsecapi.api.tags_api import TagsApi as TagsApi
from appsecapi.api.targets_api import TargetsApi as TargetsApi
from appsecapi.api.variances_documentation_api import VariancesDocumentationApi as VariancesDocumentationApi
from appsecapi.api.vulnerabilities_api import VulnerabilitiesApi as VulnerabilitiesApi
from appsecapi.api.vulnerability_comments_api import VulnerabilityCommentsApi as VulnerabilityCommentsApi
from appsecapi.api.vulnerability_history_api import VulnerabilityHistoryApi as VulnerabilityHistoryApi

# import ApiClient
from appsecapi.api_response import ApiResponse as ApiResponse
from appsecapi.api_client import ApiClient as ApiClient
from appsecapi.configuration import Configuration as Configuration
from appsecapi.exceptions import OpenApiException as OpenApiException
from appsecapi.exceptions import ApiTypeError as ApiTypeError
from appsecapi.exceptions import ApiValueError as ApiValueError
from appsecapi.exceptions import ApiKeyError as ApiKeyError
from appsecapi.exceptions import ApiAttributeError as ApiAttributeError
from appsecapi.exceptions import ApiException as ApiException

# import models into sdk package
from appsecapi.models.alf_data_file import AlfDataFile as AlfDataFile
from appsecapi.models.app import App as App
from appsecapi.models.attack_documentation import AttackDocumentation as AttackDocumentation
from appsecapi.models.attack_metadata import AttackMetadata as AttackMetadata
from appsecapi.models.attack_module import AttackModule as AttackModule
from appsecapi.models.attack_template import AttackTemplate as AttackTemplate
from appsecapi.models.attacker_config import AttackerConfig as AttackerConfig
from appsecapi.models.auth_config import AuthConfig as AuthConfig
from appsecapi.models.auto_sequence_config import AutoSequenceConfig as AutoSequenceConfig
from appsecapi.models.binary_content_type import BinaryContentType as BinaryContentType
from appsecapi.models.binary_extension import BinaryExtension as BinaryExtension
from appsecapi.models.blackout import Blackout as Blackout
from appsecapi.models.browser_do_not_download_content_type import BrowserDoNotDownloadContentType as BrowserDoNotDownloadContentType
from appsecapi.models.browser_do_not_download_extension import BrowserDoNotDownloadExtension as BrowserDoNotDownloadExtension
from appsecapi.models.browser_download_allowlist import BrowserDownloadAllowlist as BrowserDownloadAllowlist
from appsecapi.models.browser_form_login_config import BrowserFormLoginConfig as BrowserFormLoginConfig
from appsecapi.models.chatbot_config import ChatbotConfig as ChatbotConfig
from appsecapi.models.chrome_host_config import ChromeHostConfig as ChromeHostConfig
from appsecapi.models.crawl_config import CrawlConfig as CrawlConfig
from appsecapi.models.crawler_initialization_config import CrawlerInitializationConfig as CrawlerInitializationConfig
from appsecapi.models.crawler_monitoring_config import CrawlerMonitoringConfig as CrawlerMonitoringConfig
from appsecapi.models.credential_resource import CredentialResource as CredentialResource
from appsecapi.models.custom_headers import CustomHeaders as CustomHeaders
from appsecapi.models.custom_parameter_file import CustomParameterFile as CustomParameterFile
from appsecapi.models.default_do_not_attack_param import DefaultDoNotAttackParam as DefaultDoNotAttackParam
from appsecapi.models.deny_list_extension import DenyListExtension as DenyListExtension
from appsecapi.models.dom_element_restriction import DomElementRestriction as DomElementRestriction
from appsecapi.models.dom_restrictions import DomRestrictions as DomRestrictions
from appsecapi.models.engine import Engine as Engine
from appsecapi.models.engine_assignment import EngineAssignment as EngineAssignment
from appsecapi.models.engine_group import EngineGroup as EngineGroup
from appsecapi.models.entity_model_app import EntityModelApp as EntityModelApp
from appsecapi.models.entity_model_attack_template import EntityModelAttackTemplate as EntityModelAttackTemplate
from appsecapi.models.entity_model_blackout import EntityModelBlackout as EntityModelBlackout
from appsecapi.models.entity_model_engine import EntityModelEngine as EntityModelEngine
from appsecapi.models.entity_model_engine_group import EntityModelEngineGroup as EntityModelEngineGroup
from appsecapi.models.entity_model_file import EntityModelFile as EntityModelFile
from appsecapi.models.entity_model_report import EntityModelReport as EntityModelReport
from appsecapi.models.entity_model_scan import EntityModelScan as EntityModelScan
from appsecapi.models.entity_model_scan_config import EntityModelScanConfig as EntityModelScanConfig
from appsecapi.models.entity_model_schedule import EntityModelSchedule as EntityModelSchedule
from appsecapi.models.entity_model_tag import EntityModelTag as EntityModelTag
from appsecapi.models.entity_model_target import EntityModelTarget as EntityModelTarget
from appsecapi.models.entity_model_vulnerability import EntityModelVulnerability as EntityModelVulnerability
from appsecapi.models.entity_model_vulnerability_comment import EntityModelVulnerabilityComment as EntityModelVulnerabilityComment
from appsecapi.models.entity_model_vulnerability_discovery import EntityModelVulnerabilityDiscovery as EntityModelVulnerabilityDiscovery
from appsecapi.models.error import Error as Error
from appsecapi.models.exchange import Exchange as Exchange
from appsecapi.models.file import File as File
from appsecapi.models.framework_config import FrameworkConfig as FrameworkConfig
from appsecapi.models.frameworks_crawl_config import FrameworksCrawlConfig as FrameworksCrawlConfig
from appsecapi.models.frequency import Frequency as Frequency
from appsecapi.models.global_token_replacement import GlobalTokenReplacement as GlobalTokenReplacement
from appsecapi.models.graph_ql_config_object import GraphQlConfigObject as GraphQlConfigObject
from appsecapi.models.gray_list_extension import GrayListExtension as GrayListExtension
from appsecapi.models.hmac_config import HmacConfig as HmacConfig
from appsecapi.models.html_content_type import HtmlContentType as HtmlContentType
from appsecapi.models.http_auth_ext import HttpAuthExt as HttpAuthExt
from appsecapi.models.http_headers_config import HttpHeadersConfig as HttpHeadersConfig
from appsecapi.models.http_parameter import HttpParameter as HttpParameter
from appsecapi.models.id_resource import IdResource as IdResource
from appsecapi.models.link import Link as Link
from appsecapi.models.locked_cookie import LockedCookie as LockedCookie
from appsecapi.models.log_event import LogEvent as LogEvent
from appsecapi.models.luxor_pageable import LuxorPageable as LuxorPageable
from appsecapi.models.macro_config import MacroConfig as MacroConfig
from appsecapi.models.macro_file import MacroFile as MacroFile
from appsecapi.models.macro_file1 import MacroFile1 as MacroFile1
from appsecapi.models.manual_crawling_config import ManualCrawlingConfig as ManualCrawlingConfig
from appsecapi.models.manual_sequence_config import ManualSequenceConfig as ManualSequenceConfig
from appsecapi.models.module_config import ModuleConfig as ModuleConfig
from appsecapi.models.module_metadata import ModuleMetadata as ModuleMetadata
from appsecapi.models.msal_config import MsalConfig as MsalConfig
from appsecapi.models.msal_config_token_refresh_period import MsalConfigTokenRefreshPeriod as MsalConfigTokenRefreshPeriod
from appsecapi.models.msal_config_token_refresh_period_units_inner import MsalConfigTokenRefreshPeriodUnitsInner as MsalConfigTokenRefreshPeriodUnitsInner
from appsecapi.models.multi_regex_url_parser_config import MultiRegexUrlParserConfig as MultiRegexUrlParserConfig
from appsecapi.models.network_settings_config import NetworkSettingsConfig as NetworkSettingsConfig
from appsecapi.models.o_auth_custom_field import OAuthCustomField as OAuthCustomField
from appsecapi.models.oauth_config import OauthConfig as OauthConfig
from appsecapi.models.one_time_password_config import OneTimePasswordConfig as OneTimePasswordConfig
from appsecapi.models.one_time_token_config import OneTimeTokenConfig as OneTimeTokenConfig
from appsecapi.models.page_app import PageApp as PageApp
from appsecapi.models.page_attack_template import PageAttackTemplate as PageAttackTemplate
from appsecapi.models.page_blackout import PageBlackout as PageBlackout
from appsecapi.models.page_engine import PageEngine as PageEngine
from appsecapi.models.page_engine_group import PageEngineGroup as PageEngineGroup
from appsecapi.models.page_file import PageFile as PageFile
from appsecapi.models.page_metadata import PageMetadata as PageMetadata
from appsecapi.models.page_object import PageObject as PageObject
from appsecapi.models.page_report import PageReport as PageReport
from appsecapi.models.page_scan import PageScan as PageScan
from appsecapi.models.page_scan_config import PageScanConfig as PageScanConfig
from appsecapi.models.page_schedule import PageSchedule as PageSchedule
from appsecapi.models.page_tag import PageTag as PageTag
from appsecapi.models.page_target import PageTarget as PageTarget
from appsecapi.models.page_vulnerability import PageVulnerability as PageVulnerability
from appsecapi.models.page_vulnerability_comment import PageVulnerabilityComment as PageVulnerabilityComment
from appsecapi.models.page_vulnerability_discovery import PageVulnerabilityDiscovery as PageVulnerabilityDiscovery
from appsecapi.models.parameter_parser_config import ParameterParserConfig as ParameterParserConfig
from appsecapi.models.parameter_training_config import ParameterTrainingConfig as ParameterTrainingConfig
from appsecapi.models.parameter_value import ParameterValue as ParameterValue
from appsecapi.models.parameter_value_config import ParameterValueConfig as ParameterValueConfig
from appsecapi.models.performance_config import PerformanceConfig as PerformanceConfig
from appsecapi.models.proxy_config import ProxyConfig as ProxyConfig
from appsecapi.models.proxy_exclusions import ProxyExclusions as ProxyExclusions
from appsecapi.models.read_only_id_resource import ReadOnlyIdResource as ReadOnlyIdResource
from appsecapi.models.reference_resource import ReferenceResource as ReferenceResource
from appsecapi.models.report import Report as Report
from appsecapi.models.report_generation import ReportGeneration as ReportGeneration
from appsecapi.models.required_id_resource import RequiredIdResource as RequiredIdResource
from appsecapi.models.root_cause import RootCause as RootCause
from appsecapi.models.scan import Scan as Scan
from appsecapi.models.scan_config import ScanConfig as ScanConfig
from appsecapi.models.scan_config_options import ScanConfigOptions as ScanConfigOptions
from appsecapi.models.scan_execution_details import ScanExecutionDetails as ScanExecutionDetails
from appsecapi.models.scan_module_parameter_files import ScanModuleParameterFiles as ScanModuleParameterFiles
from appsecapi.models.scan_state_action_resource import ScanStateActionResource as ScanStateActionResource
from appsecapi.models.scan_submitter import ScanSubmitter as ScanSubmitter
from appsecapi.models.scan_verification_resource import ScanVerificationResource as ScanVerificationResource
from appsecapi.models.schedule import Schedule as Schedule
from appsecapi.models.scope_constraint import ScopeConstraint as ScopeConstraint
from appsecapi.models.search_request import SearchRequest as SearchRequest
from appsecapi.models.seed_url import SeedUrl as SeedUrl
from appsecapi.models.selenium_config import SeleniumConfig as SeleniumConfig
from appsecapi.models.selenium_file import SeleniumFile as SeleniumFile
from appsecapi.models.sequence_config import SequenceConfig as SequenceConfig
from appsecapi.models.sequence_ignore_content_type import SequenceIgnoreContentType as SequenceIgnoreContentType
from appsecapi.models.sequence_ignore_extension import SequenceIgnoreExtension as SequenceIgnoreExtension
from appsecapi.models.sequence_request import SequenceRequest as SequenceRequest
from appsecapi.models.sort import Sort as Sort
from appsecapi.models.specialized_scan_params_resource import SpecializedScanParamsResource as SpecializedScanParamsResource
from appsecapi.models.ssl_cert_config import SslCertConfig as SslCertConfig
from appsecapi.models.standard_url_parser_config import StandardUrlParserConfig as StandardUrlParserConfig
from appsecapi.models.string_reference_resource import StringReferenceResource as StringReferenceResource
from appsecapi.models.swagger_file import SwaggerFile as SwaggerFile
from appsecapi.models.tag import Tag as Tag
from appsecapi.models.target import Target as Target
from appsecapi.models.text_content_type import TextContentType as TextContentType
from appsecapi.models.text_extension import TextExtension as TextExtension
from appsecapi.models.token_replacement import TokenReplacement as TokenReplacement
from appsecapi.models.token_replacement_config import TokenReplacementConfig as TokenReplacementConfig
from appsecapi.models.traffic_file import TrafficFile as TrafficFile
from appsecapi.models.traffic_header import TrafficHeader as TrafficHeader
from appsecapi.models.training_parameter import TrainingParameter as TrainingParameter
from appsecapi.models.user_do_not_attack_param import UserDoNotAttackParam as UserDoNotAttackParam
from appsecapi.models.validation_error import ValidationError as ValidationError
from appsecapi.models.validation_errors import ValidationErrors as ValidationErrors
from appsecapi.models.variance import Variance as Variance
from appsecapi.models.variance_documentation import VarianceDocumentation as VarianceDocumentation
from appsecapi.models.variance_filter_request import VarianceFilterRequest as VarianceFilterRequest
from appsecapi.models.vulnerability import Vulnerability as Vulnerability
from appsecapi.models.vulnerability_change import VulnerabilityChange as VulnerabilityChange
from appsecapi.models.vulnerability_comment import VulnerabilityComment as VulnerabilityComment
from appsecapi.models.vulnerability_discovery import VulnerabilityDiscovery as VulnerabilityDiscovery
from appsecapi.models.vulnerability_update import VulnerabilityUpdate as VulnerabilityUpdate
from appsecapi.models.vulnerability_update_source import VulnerabilityUpdateSource as VulnerabilityUpdateSource
from appsecapi.models.web_driver_config import WebDriverConfig as WebDriverConfig
from appsecapi.models.web_service_auth_config import WebServiceAuthConfig as WebServiceAuthConfig
from appsecapi.models.web_service_config import WebServiceConfig as WebServiceConfig
from appsecapi.models.web_service_parameter import WebServiceParameter as WebServiceParameter
from appsecapi.models.wsdl import Wsdl as Wsdl
from appsecapi.models.xml_content_type import XmlContentType as XmlContentType

