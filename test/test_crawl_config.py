# coding: utf-8

"""
    InsightAppSec API

    <p>Welcome to the reference documentation for the public APIs available for InsightAppSec.</p><p>Here are a few resources to help you learn how to start using our APIs:</p><ul><li><a href='https://insight.help.rapid7.com/docs/api-overview'>Learn about basic concepts and capabilities</a></li><li><a href='https://insight.help.rapid7.com/docs/managing-platform-api-keys'>Get an Insight platform API key to set up authentication</a></li><li><a href='https://insight.help.rapid7.com/docs/product-apis'>See available Insight product APIs</a></li><li><a href='https://insightappsec.help.rapid7.com/docs'>Learn more about InsightAppSec</a></li></ul><p>After you've got the basics down, you can use this API guide to find examples of requests and responses.</p></p><h2>Permissions</h2><p>This API uses the platform role of a user's API key to inherit a set of permissions.</p><p><b>Notes</b>:<li>Platform Admins do not require explicit access to an App in order to see it, or anything associated with it</li><li>Organization keys will inherit Product Admin permissions.</li></p><table><thead><tr><th>Role</th><th>Permissions</th></tr></thead><tbody><tr><td>Product Admin</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Manage Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Administer Vulnerability Comments</code></li><li><code>Manage Engines</code></li><li><code>Manage Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Global Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Write</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Manage Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Only</td><td><li><code>Read Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Read Scan Configs</code><li><code>Read Scans</code></li><li><code>Read Vulnerabilities</code></li><li><code>Read Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Read Schedules</code></li><li><code>Read Blackouts</code></li><li><code>Read Files</code></li><li><code>Read Tags</code></li><li><code>Read PDF Report</code></li></td></tr></tbody><table><a href=\"#pagination\"><h2 id=\"pagination\">Pagination Parameters</h2></a><p>The following query parameters can be used to control the order, offset and size of the returned data</p><table><thead><tr><th>Parameter</th><th>Description</th><th>Example</th></tr></thead><tbody><tr><td><code>index</code></td><td><p>The 0-based index of the page of data desired (default: 0)<p></td><td><code>?index=2</code></td></tr><tr><td><code>size</code></td><td><p>The size of the page of data desired (min: 1, max: 1000, default: 50)<p></td><td><code>?size=10</code></td></tr><tr><td><code>sort</code></td><td><p>The sort terms and (optional) directions for the desired ordering of data (default: specific to each resource)<p></td><td><code>?sort=scan.submit_time,DESC,scan.status</code></td></tr><tr><td><code>page-token</code></td><td><p>The page token, used as an alternative to <code>index</code> (default: Not provided)<p></td><td><code>?page-token=NDM0NTk0NTIyOjo6X1M6OjpiYW5hbmFz</code></td></tr></tbody></table><h3>Paging using a page token</h3><p>When intending to page beyond the 10,000th result, or as an alternative to using the <code>index</code> query parameter, the <code>page-token</code> option may be used instead. After retrieving the first page, the <code>page_token</code> will be present in the <code>metadata</code> section of the response.<br />For example, with <code>size=99</code>, <code>index=0</code> to <code>index=99</code> may be used. To load the next page, use the <code>page_token</code> value used in the response e.g. <code>?page-token=NDM0NTk0NTIyO</code> </p><h2>Creating resources</h2><p>As is generally the accepted practice with REST-ful APIs, creating a resource can be performed by sending an appropriately formatted POST request. Any ID provided for a new resource in a POST request <i>body</i> will simply be ignored (and a new one generated internally and returned as part of the resource in subsequent GET requests), and POST requests to URLs following a format similar to <code>.../resource/<ID></code> are unsupported and should respond with <code>415 Method Not Allowed</code>. All requests which successfully create a resource and respond with <code>201 Created</code> will contain a <code>Location</code> header the value of which is an absolute URI for the resource (the ID of which can be determined as the last section of the path in the given URI). For example:<br /><code>Location: https://us.api.insight.rapid7.com/ias/v1/scans/12345678-1234-5678-90AB-1234567890AB</code></p><h2>Date, Time and Timezone Support</h2><p>The value of date and date-time type properties are fixed to the common ISO-8601 format. Unless otherwise specified, all date or date-time data in response bodies are expressed in UTC, and it is also expected that data provided in request bodies are also expressed in UTC.</p><h3>Schedules and Blackouts</h3><p>The <code>first_start</code> and <code>first_end</code> properties of both Blackouts and Schedules, and the <code>last_start</code> property of Blackouts may be specified with a timezone. If the timezone is not specified, it is assumed to be UTC. For example:<br /><code>2019-08-12T14:00:00.000000Z[Asia/Tokyo]</code><br />It is also possible to specify the timezone as an offset of either <code>GMT</code> or <code>UTC</code>. For example:<br /><code>2019-09-04T15:00:00.000000Z[GMT+03:00]</code></p><table><thead><tr><th>Value</th><th>Format</th><th>Notes</th></tr></thead><tbody><tr><td>Date</td><td>YYYY-MM-DD</td><td>Defaults to 12 am UTC (if used for a date &amp; time)</td></tr><tr><td>Date &amp; time only</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]</td><td>Defaults to UTC</td></tr><tr><td>Date &amp; time in UTC</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z</td><td></td></tr><tr><td>Date &amp; time with specific timezone</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z[TimeZoneId]</td><td></td></tr></tbody></table><h2>Searching and Filtering</h2><p>One characteristic of a powerful API is support for complex search and filtering of resources using a flexible query language. It is entirely possible to provide basic search and filtering functionality on standard GET resource collection operations using HTTP query parameters, but this becomes restrictive when attempting to encode boolean logic. Other solutions are also possible but come with equally restrictive compromises. The most effective way to facilitate this complex search and filtering is to provide it as a top-level API with a robust Domain-Specific Language (DSL).</p><p>For simple data retrieval that supports paging and sorting functionality, use the traditional resource-specific GET collection operations; for more complex data retrieval that supports a user-crafted query DSL, use the global Search operation.</p><h2>Errors</h2><p>Any response from the API with an HTTP Status Code in the 4xx or 5xx range indicates an error. If in the 4xx range it indicates a client-side error, where in the 5xx range it indicates a server-side error. All responses indicating an error should be JSON formatted, and contain both a \"status\" and a \"message\" property indicating the cause of the error, a \"r7-correlation-id\" header should also always be returned in the format of a UUID, which uniquely identifies the HTTP exchange that took place and caused the error (this header is present on <i>every</i> request). On some occasions, an \"error_code\" property will be included in the response body, which can provide the support team further context into the cause of the error in cases where the message is not explicitly clear.</p><p>When contacting support about error responses received from the API, please attempt to include, at minimum:<ul><li>A description of the requests intent</li><li>The request URL</li><li>The request body</li><li>The error response body</li><li>The error response \"r7-correlation-id\" header</li></ul></p><h3>Validation Errors</h3><p>Specifically, when a response with an HTTP Status Code of 422 is returned, this indicates a validation error, almost always received in a response from a non-idempotent request (normally PUT, POST or DELETE). In this case, there should be an additional \"errors\" property included in the JSON response body that should describe the cause of the validation exception; this will almost always require a modification to the request body to resolve. </p>

    The version of the OpenAPI document: v1
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501


import unittest

from appsecapi.models.crawl_config import CrawlConfig

class TestCrawlConfig(unittest.TestCase):
    """CrawlConfig unit test stubs"""

    def setUp(self):
        pass

    def tearDown(self):
        pass

    def make_instance(self, include_optional) -> CrawlConfig:
        """Test CrawlConfig
            include_optional is a boolean, when False only required
            params are included, when True both required and
            optional params are included """
        # uncomment below to create an instance of `CrawlConfig`
        """
        model = CrawlConfig()
        if include_optional:
            return CrawlConfig(
                max_scan_time_in_minutes = 56,
                max_domain = 56,
                max_crawl_results = 56,
                max_per_web_site_crawl_results = 56,
                max_per_dir_crawl_results = 56,
                max_per_link_crawl_results = 56,
                max_per_normalized_link_crawl_result = 56,
                max_per_dir_child_nodes = 56,
                max_deny_list_ext_crawl_results = 56,
                max_attack_feedback_links_count = 56,
                max_per_file_name_crawl_results = 56,
                max_per_query_crawl_results = 56,
                recursion_depth = 56,
                max_dir_depth = 56,
                discovery_depth = 56,
                url_repetition_tolerance = 56,
                sequence_repetition_tolerance = 56,
                max_reported_images = 56,
                max_reported_links = 56,
                max_reported_comments = 56,
                max_reported_scripts = 56,
                max_reported_emails = 56,
                max_reported_forms = 56,
                extract_crawl_browser_storage = True,
                max_browser_page_wait_timeout = 56,
                max_browser_wait_till_request_timeout = 56,
                max_browser_dom_depth = 56,
                max_browser_events_per_link = 56,
                max_browser_events_per_crawl_result = 56,
                max_browser_events_per_dom = 56,
                max_browser_events_per_browse_dom = 56,
                max_browser_no_new_resource_dom_count = 56,
                not_inserted_link_count_threshold = 56,
                max_cookies_from_javascript = 56,
                max_cookies_same_name_from_javascript = 56,
                max_days_threshold_good_traffic = 56,
                crawl_prioritization = 'FIRST_IN_FIRST_OUT',
                file_not_found_regex = '',
                server_error_regex = '',
                invalid_url_regex_attack = '',
                invalid_url_regex_crawl = '',
                nonce_regex = '',
                priority_links_regex = '',
                lock_cookies = True,
                max_cookie_header_size = 56,
                case_sensitivity = 'AUTO_DETECT',
                stay_on_port = True,
                restrict_to_macro = True,
                restrict_to_manual_crawling = True,
                restrict_to_seed_list = True,
                restrict_to_web_service = True,
                restrict_to_selenium = True,
                restrict_to_swagger = True,
                restrict_to_agent_routes = True,
                import_cookies_from_traffic = True,
                page_equal_threshhold = 1.337,
                page_similar_threshhold = 1.337,
                experimental_crawling = 'DISABLED',
                flash = True,
                enable_advanced_parsers = True,
                search_for_urls = True,
                cookie_comma_separator = True,
                denylist_contact_forms = True,
                denylist_all_forms = True,
                enable_robotstxt_sitemap_crawling = True,
                log_dom_contents = True,
                use_browser_response_caching = True,
                use_browser_response_reference_caching = True,
                remove_content_security_policy = True,
                page_loaded = 'NO_NETWORK_CONNECTION_FOR_OVER_500_MS',
                page_delay_milliseconds = 56,
                page_timeout_milliseconds = 56,
                mock_images = True,
                mock_videos = True,
                screen_width = 56,
                screen_height = 56,
                screen_responsive = True,
                inject_initial_delay_milliseconds = 56,
                inject_combo_delay_milliseconds = 56,
                error_limit_percentage = 56,
                error_limit_lower_absolute = 56,
                events_full_selectors_only = True,
                events_add_iframe_events = True,
                dom_element_selector_type = 'X_PATH',
                disable_before_unload = True,
                seed_url_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                scope_constraint_list = [
                    appsecapi.models.scope_constraint.ScopeConstraint(
                        url = '', 
                        method = 'ALL', 
                        match_criteria = 'LITERAL', 
                        exclusion = 'INCLUDE', 
                        http_parameter_list = [
                            appsecapi.models.http_parameter.HttpParameter(
                                name = '', 
                                value = '', 
                                match_criteria = 'LITERAL', )
                            ], )
                    ],
                deny_list_extension_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                gray_list_extension_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                binary_extension_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                text_extension_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                binary_content_type_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                html_content_type_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                text_content_type_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                xml_content_type_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                dom_restrictions_list = [
                    appsecapi.models.dom_restrictions.DomRestrictions(
                        enabled = True, 
                        name = '', 
                        initial_state = 'INCLUDE', 
                        dom_element_restriction_list = [
                            appsecapi.models.dom_element_restriction.DomElementRestriction(
                                enabled = True, 
                                name = '', 
                                dom_element_path_type = 'XPATH', 
                                dom_element_path = '', 
                                cardinality_min = 56, 
                                cardinality_max = 56, 
                                exclusion = 'INCLUDE', 
                                recursive = True, )
                            ], 
                        scope_constraint_list = [
                            appsecapi.models.scope_constraint.ScopeConstraint(
                                url = '', 
                                method = 'ALL', 
                                match_criteria = 'LITERAL', 
                                exclusion = 'INCLUDE', 
                                http_parameter_list = [
                                    appsecapi.models.http_parameter.HttpParameter(
                                        name = '', 
                                        value = '', 
                                        match_criteria = 'LITERAL', )
                                    ], )
                            ], )
                    ],
                browser_download_allowlist_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                browser_do_not_download_extension_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                browser_do_not_download_content_type_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                locked_cookie_list = [
                    appsecapi.models.sequence_ignore_extension.SequenceIgnoreExtension(
                        value = '', )
                    ],
                frameworks_crawl_config = appsecapi.models.frameworks_crawl_config.FrameworksCrawlConfig(
                    enable_frameworks_crawling = True, 
                    react_js_detection_regex = '', 
                    framework_config_list = [
                        appsecapi.models.framework_config.FrameworkConfig(
                            name = '', 
                            default_config_version = '', 
                            enabled = True, 
                            head = True, 
                            detection_regex = '', 
                            healthcheck_string = '', 
                            file_name = '', 
                            get_all_events_script = '', 
                            get_all_events_delay = 56, 
                            get_version_string_script = '', )
                        ], ),
                crawler_initialization_config = appsecapi.models.crawler_initialization_config.CrawlerInitializationConfig(
                    secure = True, 
                    host = '', 
                    port = 56, 
                    version = '', 
                    browser_pool_size = 56, 
                    track_progress = True, 
                    return_request = 'NO', 
                    track_request = 'NONE', 
                    node_js_max_old_space_size = 56, 
                    browser_idle_timeout_seconds = 56, 
                    browser_close_after_request_count = 56, ),
                crawler_monitoring_config = appsecapi.models.crawler_monitoring_config.CrawlerMonitoringConfig(
                    client_poll_period_seconds = 56, 
                    client_inactivity_timeout_seconds = 56, 
                    service_poll_period_seconds = 56, 
                    service_termination_timeout_milliseconds = 56, 
                    service_consecutive_error_limit = 56, 
                    resources_poll_period_seconds = 56, 
                    service_recovery_attempt_limit = 56, )
            )
        else:
            return CrawlConfig(
        )
        """

    def testCrawlConfig(self):
        """Test CrawlConfig"""
        # inst_req_only = self.make_instance(include_optional=False)
        # inst_req_and_optional = self.make_instance(include_optional=True)

if __name__ == '__main__':
    unittest.main()
