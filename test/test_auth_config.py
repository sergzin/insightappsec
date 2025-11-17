# coding: utf-8

"""
    InsightAppSec API

    <p>Welcome to the reference documentation for the public APIs available for InsightAppSec.</p><p>Here are a few resources to help you learn how to start using our APIs:</p><ul><li><a href='https://insight.help.rapid7.com/docs/api-overview'>Learn about basic concepts and capabilities</a></li><li><a href='https://insight.help.rapid7.com/docs/managing-platform-api-keys'>Get an Insight platform API key to set up authentication</a></li><li><a href='https://insight.help.rapid7.com/docs/product-apis'>See available Insight product APIs</a></li><li><a href='https://insightappsec.help.rapid7.com/docs'>Learn more about InsightAppSec</a></li></ul><p>After you've got the basics down, you can use this API guide to find examples of requests and responses.</p></p><h2>Permissions</h2><p>This API uses the platform role of a user's API key to inherit a set of permissions.</p><p><b>Notes</b>:<li>Platform Admins do not require explicit access to an App in order to see it, or anything associated with it</li><li>Organization keys will inherit Product Admin permissions.</li></p><table><thead><tr><th>Role</th><th>Permissions</th></tr></thead><tbody><tr><td>Product Admin</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Manage Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Administer Vulnerability Comments</code></li><li><code>Manage Engines</code></li><li><code>Manage Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Global Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Write</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Manage Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Only</td><td><li><code>Read Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Read Scan Configs</code><li><code>Read Scans</code></li><li><code>Read Vulnerabilities</code></li><li><code>Read Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Read Schedules</code></li><li><code>Read Blackouts</code></li><li><code>Read Files</code></li><li><code>Read Tags</code></li><li><code>Read PDF Report</code></li></td></tr></tbody><table><a href=\"#pagination\"><h2 id=\"pagination\">Pagination Parameters</h2></a><p>The following query parameters can be used to control the order, offset and size of the returned data</p><table><thead><tr><th>Parameter</th><th>Description</th><th>Example</th></tr></thead><tbody><tr><td><code>index</code></td><td><p>The 0-based index of the page of data desired (default: 0)<p></td><td><code>?index=2</code></td></tr><tr><td><code>size</code></td><td><p>The size of the page of data desired (min: 1, max: 1000, default: 50)<p></td><td><code>?size=10</code></td></tr><tr><td><code>sort</code></td><td><p>The sort terms and (optional) directions for the desired ordering of data (default: specific to each resource)<p></td><td><code>?sort=scan.submit_time,DESC,scan.status</code></td></tr><tr><td><code>page-token</code></td><td><p>The page token, used as an alternative to <code>index</code> (default: Not provided)<p></td><td><code>?page-token=NDM0NTk0NTIyOjo6X1M6OjpiYW5hbmFz</code></td></tr></tbody></table><h3>Paging using a page token</h3><p>When intending to page beyond the 10,000th result, or as an alternative to using the <code>index</code> query parameter, the <code>page-token</code> option may be used instead. After retrieving the first page, the <code>page_token</code> will be present in the <code>metadata</code> section of the response.<br />For example, with <code>size=99</code>, <code>index=0</code> to <code>index=99</code> may be used. To load the next page, use the <code>page_token</code> value used in the response e.g. <code>?page-token=NDM0NTk0NTIyO</code> </p><h2>Creating resources</h2><p>As is generally the accepted practice with REST-ful APIs, creating a resource can be performed by sending an appropriately formatted POST request. Any ID provided for a new resource in a POST request <i>body</i> will simply be ignored (and a new one generated internally and returned as part of the resource in subsequent GET requests), and POST requests to URLs following a format similar to <code>.../resource/<ID></code> are unsupported and should respond with <code>415 Method Not Allowed</code>. All requests which successfully create a resource and respond with <code>201 Created</code> will contain a <code>Location</code> header the value of which is an absolute URI for the resource (the ID of which can be determined as the last section of the path in the given URI). For example:<br /><code>Location: https://us.api.insight.rapid7.com/ias/v1/scans/12345678-1234-5678-90AB-1234567890AB</code></p><h2>Date, Time and Timezone Support</h2><p>The value of date and date-time type properties are fixed to the common ISO-8601 format. Unless otherwise specified, all date or date-time data in response bodies are expressed in UTC, and it is also expected that data provided in request bodies are also expressed in UTC.</p><h3>Schedules and Blackouts</h3><p>The <code>first_start</code> and <code>first_end</code> properties of both Blackouts and Schedules, and the <code>last_start</code> property of Blackouts may be specified with a timezone. If the timezone is not specified, it is assumed to be UTC. For example:<br /><code>2019-08-12T14:00:00.000000Z[Asia/Tokyo]</code><br />It is also possible to specify the timezone as an offset of either <code>GMT</code> or <code>UTC</code>. For example:<br /><code>2019-09-04T15:00:00.000000Z[GMT+03:00]</code></p><table><thead><tr><th>Value</th><th>Format</th><th>Notes</th></tr></thead><tbody><tr><td>Date</td><td>YYYY-MM-DD</td><td>Defaults to 12 am UTC (if used for a date &amp; time)</td></tr><tr><td>Date &amp; time only</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]</td><td>Defaults to UTC</td></tr><tr><td>Date &amp; time in UTC</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z</td><td></td></tr><tr><td>Date &amp; time with specific timezone</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z[TimeZoneId]</td><td></td></tr></tbody></table><h2>Searching and Filtering</h2><p>One characteristic of a powerful API is support for complex search and filtering of resources using a flexible query language. It is entirely possible to provide basic search and filtering functionality on standard GET resource collection operations using HTTP query parameters, but this becomes restrictive when attempting to encode boolean logic. Other solutions are also possible but come with equally restrictive compromises. The most effective way to facilitate this complex search and filtering is to provide it as a top-level API with a robust Domain-Specific Language (DSL).</p><p>For simple data retrieval that supports paging and sorting functionality, use the traditional resource-specific GET collection operations; for more complex data retrieval that supports a user-crafted query DSL, use the global Search operation.</p><h2>Errors</h2><p>Any response from the API with an HTTP Status Code in the 4xx or 5xx range indicates an error. If in the 4xx range it indicates a client-side error, where in the 5xx range it indicates a server-side error. All responses indicating an error should be JSON formatted, and contain both a \"status\" and a \"message\" property indicating the cause of the error, a \"r7-correlation-id\" header should also always be returned in the format of a UUID, which uniquely identifies the HTTP exchange that took place and caused the error (this header is present on <i>every</i> request). On some occasions, an \"error_code\" property will be included in the response body, which can provide the support team further context into the cause of the error in cases where the message is not explicitly clear.</p><p>When contacting support about error responses received from the API, please attempt to include, at minimum:<ul><li>A description of the requests intent</li><li>The request URL</li><li>The request body</li><li>The error response body</li><li>The error response \"r7-correlation-id\" header</li></ul></p><h3>Validation Errors</h3><p>Specifically, when a response with an HTTP Status Code of 422 is returned, this indicates a validation error, almost always received in a response from a non-idempotent request (normally PUT, POST or DELETE). In this case, there should be an additional \"errors\" property included in the JSON response body that should describe the cause of the validation exception; this will almost always require a modification to the request body to resolve. </p>

    The version of the OpenAPI document: v1
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501


import unittest

from appsecapi.models.auth_config import AuthConfig

class TestAuthConfig(unittest.TestCase):
    """AuthConfig unit test stubs"""

    def setUp(self):
        pass

    def tearDown(self):
        pass

    def make_instance(self, include_optional) -> AuthConfig:
        """Test AuthConfig
            include_optional is a boolean, when False only required
            params are included, when True both required and
            optional params are included """
        # uncomment below to create an instance of `AuthConfig`
        """
        model = AuthConfig()
        if include_optional:
            return AuthConfig(
                type = 'NONE',
                http_auth = True,
                relogin_after_session_loss = True,
                logout_detection = True,
                assume_successful_login = True,
                verify_not_loggedin = True,
                postpone_login_action = True,
                warning_only_on_login_fail = True,
                create_non_authenticated_session = True,
                treat_failed_relogin_as_error = True,
                restart_proxy_before_relogin = True,
                template_login_macro = True,
                denylist_single_password_forms = True,
                denylist_multi_password_forms = True,
                reset_cookies = True,
                do_not_update_cookies_from_requests = True,
                username_form = '',
                password_form = '',
                username_http = '',
                password_http = '',
                auto_logon_security = 'LOW',
                login_link_regex = '',
                logged_in_regex = '',
                logged_in_header_regex = '',
                session_loss_regex = '',
                session_loss_header_regex = '',
                logout_link_regex = '',
                logout_post_body_regex = '',
                canary_page = '',
                session_loss_on_canary_page_regex = '',
                session_loss_on_canary_page_header_regex = '',
                session_cookie_regex = '',
                session_cookie_lifespan = 1.337,
                url_session_token_regex = '',
                post_session_token_regex = '',
                response_body_token_regex = '',
                second_response_body_token_regex = '',
                http_header_with_token_replacement = '',
                second_http_header_with_token_replacement = '',
                logout_detection_frequency = 56,
                discovery_max_links = 56,
                login_max_links = 56,
                discovery_depth = 56,
                login_depth = 56,
                max_macro_relogin_attempts = 56,
                discovery_prioritization = 'FIRST_IN_FIRST_OUT',
                login_prioritization = 'FIRST_IN_FIRST_OUT',
                remote_bootstrap_timeout_minutes = 56,
                seed_link = '',
                discover_login_form = True,
                use_browser_form_login = True,
                use_single_browser = True,
                ping_frequency = 56,
                ping_url = '',
                redact_log_files = True,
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
                http_auth_ext_list = [
                    appsecapi.models.http_auth_ext.HttpAuthExt(
                        host_name = '', 
                        username = '', 
                        password = '', )
                    ],
                token_replacement_list = [
                    appsecapi.models.token_replacement.TokenReplacement(
                        extraction_token_location = 'REQUEST_URL', 
                        extraction_token_regex = '', 
                        injection_token_location = 'REQUEST_URL', 
                        injection_token_regex = '', )
                    ],
                hmac_config = appsecapi.models.hmac_config.HmacConfig(
                    hmac_header_generator_dll_filename = '', 
                    hmac_username = '', 
                    hmac_api_key = '', 
                    hmac_hash_algorithm = 56, ),
                oauth_config = appsecapi.models.oauth_config.OauthConfig(
                    resource_owner_url = '', 
                    resource_server_url = '', 
                    authorization_server_url = '', 
                    client_id = '', 
                    client_scope = '', 
                    client_state = '', 
                    client_secret = '', 
                    redirect_uri = '', 
                    username = '', 
                    password = '', 
                    username_form = '', 
                    password_form = '', 
                    extension_grant = '', 
                    authorization_grant_type = 'NULL', 
                    never_do_basic_auth = True, 
                    json_post_bodies = True, 
                    oauth_custom_field_list = [
                        appsecapi.models.o_auth_custom_field.OAuthCustomField(
                            name = '', 
                            value = '', )
                        ], ),
                msal_config = appsecapi.models.msal_config.MsalConfig(
                    x509_cert_filename = '', 
                    x509_cert_password = '', 
                    x509_cert_store_key = '', 
                    tenant_id = '', 
                    client_id = '', 
                    client_secret = '', 
                    scope = '', 
                    token_refresh_period = appsecapi.models.msal_config_token_refresh_period.MsalConfig_token_refresh_period(
                        seconds = 56, 
                        zero = True, 
                        nano = 56, 
                        negative = True, 
                        positive = True, 
                        units = [
                            appsecapi.models.msal_config_token_refresh_period_units_inner.MsalConfig_token_refresh_period_units_inner(
                                duration_estimated = True, 
                                time_based = True, 
                                date_based = True, )
                            ], ), 
                    authority_url = '', ),
                macro_file = appsecapi.models.macro_file.MacroFile(
                    macro_file_name = '', 
                    java_script_engine = 'DEFAULT', 
                    replay_speed = 1.337, 
                    extra_delay_after_macro = 56, 
                    attack_as_sequence = True, 
                    sequence_config = appsecapi.models.sequence_config.SequenceConfig(
                        reset_session = True, 
                        auto_sequence_config = True, 
                        manual_sequence_config = appsecapi.models.manual_sequence_config.ManualSequenceConfig(
                            sequence_request_list = [
                                appsecapi.models.sequence_request.SequenceRequest(
                                    sequence_request_type = 'READ_FROM_CACHE', 
                                    url = '', )
                                ], ), ), ),
                web_service_auth_config = appsecapi.models.web_service_auth_config.WebServiceAuthConfig(
                    enabled = True, 
                    auth_wsdl = '', 
                    auth_web_method = '', 
                    get_auth_token_xpath = '', 
                    put_auth_token_xpath = '', 
                    extract_auth_token = True, 
                    web_service_parameter_list = [
                        appsecapi.models.web_service_parameter.WebServiceParameter(
                            value = '', 
                            getx_path = '', )
                        ], ),
                selenium_file = appsecapi.models.selenium_file.SeleniumFile(
                    selenium_file_name = '', ),
                traffic_file = appsecapi.models.traffic_file.TrafficFile(
                    traffic_file_name = '', 
                    traffic_file_password = '', 
                    attack_as_sequence = True, 
                    begin_attack_request = 56, 
                    end_attack_request = 56, ),
                browser_form_login_config = appsecapi.models.browser_form_login_config.BrowserFormLoginConfig(
                    use_alf = True, 
                    enable_alf_debug = True, 
                    enable_fallback = True, 
                    delay_before_alf_milliseconds = 56, 
                    delay_after_alf_milliseconds = 56, 
                    initial_navigate_event_duration = 56, 
                    final_delay_event_duration = 56, 
                    alf_data_file_list = [
                        appsecapi.models.alf_data_file.AlfDataFile(
                            type = '', 
                            dataset = '', 
                            content_file = '', 
                            content = '', )
                        ], ),
                one_time_password_config = appsecapi.models.one_time_password_config.OneTimePasswordConfig(
                    type = 'NONE', 
                    algorithm = 'SHA_1', 
                    counter = 56, 
                    period = 56, 
                    secret = '', ),
                oauth = True
            )
        else:
            return AuthConfig(
        )
        """

    def testAuthConfig(self):
        """Test AuthConfig"""
        # inst_req_only = self.make_instance(include_optional=False)
        # inst_req_and_optional = self.make_instance(include_optional=True)

if __name__ == '__main__':
    unittest.main()
