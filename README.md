# appsecapi
<p>Welcome to the reference documentation for the public APIs available for InsightAppSec.</p><p>Here are a few resources to help you learn how to start using our APIs:</p><ul><li><a href='https://insight.help.rapid7.com/docs/api-overview'>Learn about basic concepts and capabilities</a></li><li><a href='https://insight.help.rapid7.com/docs/managing-platform-api-keys'>Get an Insight platform API key to set up authentication</a></li><li><a href='https://insight.help.rapid7.com/docs/product-apis'>See available Insight product APIs</a></li><li><a href='https://insightappsec.help.rapid7.com/docs'>Learn more about InsightAppSec</a></li></ul><p>After you've got the basics down, you can use this API guide to find examples of requests and responses.</p></p><h2>Permissions</h2><p>This API uses the platform role of a user's API key to inherit a set of permissions.</p><p><b>Notes</b>:<li>Platform Admins do not require explicit access to an App in order to see it, or anything associated with it</li><li>Organization keys will inherit Product Admin permissions.</li></p><table><thead><tr><th>Role</th><th>Permissions</th></tr></thead><tbody><tr><td>Product Admin</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Manage Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Administer Vulnerability Comments</code></li><li><code>Manage Engines</code></li><li><code>Manage Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Global Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Write</td><td><li><code>Manage Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Manage Scan Configs</code><li><code>Manage Scans</code></li><li><code>Manage Vulnerabilities</code></li><li><code>Manage Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Manage Schedules</code></li><li><code>Manage Blackouts</code></li><li><code>Manage Files</code></li><li><code>Manage Tags</code></li><li><code>Manage PDF Report</code></li></td></tr><tr><td>Read Only</td><td><li><code>Read Apps</code></li><li><code>Read Attack Templates</code></li><li><code>Read Targets</code><li><code>Read Scan Configs</code><li><code>Read Scans</code></li><li><code>Read Vulnerabilities</code></li><li><code>Read Vulnerability Comments</code></li><li><code>Read Engines</code></li><li><code>Read Engine Groups</code></li><li><code>Read Schedules</code></li><li><code>Read Blackouts</code></li><li><code>Read Files</code></li><li><code>Read Tags</code></li><li><code>Read PDF Report</code></li></td></tr></tbody><table><a href=\"#pagination\"><h2 id=\"pagination\">Pagination Parameters</h2></a><p>The following query parameters can be used to control the order, offset and size of the returned data</p><table><thead><tr><th>Parameter</th><th>Description</th><th>Example</th></tr></thead><tbody><tr><td><code>index</code></td><td><p>The 0-based index of the page of data desired (default: 0)<p></td><td><code>?index=2</code></td></tr><tr><td><code>size</code></td><td><p>The size of the page of data desired (min: 1, max: 1000, default: 50)<p></td><td><code>?size=10</code></td></tr><tr><td><code>sort</code></td><td><p>The sort terms and (optional) directions for the desired ordering of data (default: specific to each resource)<p></td><td><code>?sort=scan.submit_time,DESC,scan.status</code></td></tr><tr><td><code>page-token</code></td><td><p>The page token, used as an alternative to <code>index</code> (default: Not provided)<p></td><td><code>?page-token=NDM0NTk0NTIyOjo6X1M6OjpiYW5hbmFz</code></td></tr></tbody></table><h3>Paging using a page token</h3><p>When intending to page beyond the 10,000th result, or as an alternative to using the <code>index</code> query parameter, the <code>page-token</code> option may be used instead. After retrieving the first page, the <code>page_token</code> will be present in the <code>metadata</code> section of the response.<br />For example, with <code>size=99</code>, <code>index=0</code> to <code>index=99</code> may be used. To load the next page, use the <code>page_token</code> value used in the response e.g. <code>?page-token=NDM0NTk0NTIyO</code> </p><h2>Creating resources</h2><p>As is generally the accepted practice with REST-ful APIs, creating a resource can be performed by sending an appropriately formatted POST request. Any ID provided for a new resource in a POST request <i>body</i> will simply be ignored (and a new one generated internally and returned as part of the resource in subsequent GET requests), and POST requests to URLs following a format similar to <code>.../resource/<ID></code> are unsupported and should respond with <code>415 Method Not Allowed</code>. All requests which successfully create a resource and respond with <code>201 Created</code> will contain a <code>Location</code> header the value of which is an absolute URI for the resource (the ID of which can be determined as the last section of the path in the given URI). For example:<br /><code>Location: https://us.api.insight.rapid7.com/ias/v1/scans/12345678-1234-5678-90AB-1234567890AB</code></p><h2>Date, Time and Timezone Support</h2><p>The value of date and date-time type properties are fixed to the common ISO-8601 format. Unless otherwise specified, all date or date-time data in response bodies are expressed in UTC, and it is also expected that data provided in request bodies are also expressed in UTC.</p><h3>Schedules and Blackouts</h3><p>The <code>first_start</code> and <code>first_end</code> properties of both Blackouts and Schedules, and the <code>last_start</code> property of Blackouts may be specified with a timezone. If the timezone is not specified, it is assumed to be UTC. For example:<br /><code>2019-08-12T14:00:00.000000Z[Asia/Tokyo]</code><br />It is also possible to specify the timezone as an offset of either <code>GMT</code> or <code>UTC</code>. For example:<br /><code>2019-09-04T15:00:00.000000Z[GMT+03:00]</code></p><table><thead><tr><th>Value</th><th>Format</th><th>Notes</th></tr></thead><tbody><tr><td>Date</td><td>YYYY-MM-DD</td><td>Defaults to 12 am UTC (if used for a date &amp; time)</td></tr><tr><td>Date &amp; time only</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]</td><td>Defaults to UTC</td></tr><tr><td>Date &amp; time in UTC</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z</td><td></td></tr><tr><td>Date &amp; time with specific timezone</td><td>YYYY-MM-DD'T'hh:mm:ss[.nnn]Z[TimeZoneId]</td><td></td></tr></tbody></table><h2>Searching and Filtering</h2><p>One characteristic of a powerful API is support for complex search and filtering of resources using a flexible query language. It is entirely possible to provide basic search and filtering functionality on standard GET resource collection operations using HTTP query parameters, but this becomes restrictive when attempting to encode boolean logic. Other solutions are also possible but come with equally restrictive compromises. The most effective way to facilitate this complex search and filtering is to provide it as a top-level API with a robust Domain-Specific Language (DSL).</p><p>For simple data retrieval that supports paging and sorting functionality, use the traditional resource-specific GET collection operations; for more complex data retrieval that supports a user-crafted query DSL, use the global Search operation.</p><h2>Errors</h2><p>Any response from the API with an HTTP Status Code in the 4xx or 5xx range indicates an error. If in the 4xx range it indicates a client-side error, where in the 5xx range it indicates a server-side error. All responses indicating an error should be JSON formatted, and contain both a \"status\" and a \"message\" property indicating the cause of the error, a \"r7-correlation-id\" header should also always be returned in the format of a UUID, which uniquely identifies the HTTP exchange that took place and caused the error (this header is present on <i>every</i> request). On some occasions, an \"error_code\" property will be included in the response body, which can provide the support team further context into the cause of the error in cases where the message is not explicitly clear.</p><p>When contacting support about error responses received from the API, please attempt to include, at minimum:<ul><li>A description of the requests intent</li><li>The request URL</li><li>The request body</li><li>The error response body</li><li>The error response \"r7-correlation-id\" header</li></ul></p><h3>Validation Errors</h3><p>Specifically, when a response with an HTTP Status Code of 422 is returned, this indicates a validation error, almost always received in a response from a non-idempotent request (normally PUT, POST or DELETE). In this case, there should be an additional \"errors\" property included in the JSON response body that should describe the cause of the validation exception; this will almost always require a modification to the request body to resolve. </p>

This Python package is automatically generated by the [OpenAPI Generator](https://openapi-generator.tech) project:

- API version: v1
- Package version: 1.0.0
- Generator version: 7.18.0-SNAPSHOT
- Build package: org.openapitools.codegen.languages.PythonClientCodegen

## Requirements.

Python 3.9+

## Installation & Usage
### pip install

If the python package is hosted on a repository, you can install directly using:

```sh
pip install git+https://github.com/GIT_USER_ID/GIT_REPO_ID.git
```
(you may need to run `pip` with root permission: `sudo pip install git+https://github.com/GIT_USER_ID/GIT_REPO_ID.git`)

Then import the package:
```python
import appsecapi
```

### Setuptools

Install via [Setuptools](http://pypi.python.org/pypi/setuptools).

```sh
python setup.py install --user
```
(or `sudo python setup.py install` to install the package for all users)

Then import the package:
```python
import appsecapi
```

### Tests

Execute `pytest` to run the tests.

## Getting Started

Please follow the [installation procedure](#installation--usage) and then run the following:

```python

import appsecapi
from appsecapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = appsecapi.Configuration(
    host = "http://localhost"
)



# Enter a context with an instance of the API client
with appsecapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = appsecapi.AppsApi(api_client)
    app_id = 'app_id_example' # str | 
    reference_resource = appsecapi.ReferenceResource() # ReferenceResource | 

    try:
        # Add App Tag
        api_instance.add_app_tag(app_id, reference_resource)
    except ApiException as e:
        print("Exception when calling AppsApi->add_app_tag: %s\n" % e)

```

## Documentation for API Endpoints

All URIs are relative to *http://localhost*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*AppsApi* | [**add_app_tag**](docs/AppsApi.md#add_app_tag) | **POST** /apps/{app-id}/tags | Add App Tag
*AppsApi* | [**add_app_user**](docs/AppsApi.md#add_app_user) | **POST** /apps/{app-id}/users | Add App User
*AppsApi* | [**create_app**](docs/AppsApi.md#create_app) | **POST** /apps | Create App
*AppsApi* | [**delete_app**](docs/AppsApi.md#delete_app) | **DELETE** /apps/{app-id} | Delete App
*AppsApi* | [**get_app**](docs/AppsApi.md#get_app) | **GET** /apps/{app-id} | Get App
*AppsApi* | [**get_app_tags**](docs/AppsApi.md#get_app_tags) | **GET** /apps/{app-id}/tags | Get App Tags
*AppsApi* | [**get_app_users**](docs/AppsApi.md#get_app_users) | **GET** /apps/{app-id}/users | Get App Users
*AppsApi* | [**get_apps**](docs/AppsApi.md#get_apps) | **GET** /apps | Get Apps
*AppsApi* | [**remove_app_tag**](docs/AppsApi.md#remove_app_tag) | **DELETE** /apps/{app-id}/tags/{tag-id} | Remove App Tag
*AppsApi* | [**remove_app_user**](docs/AppsApi.md#remove_app_user) | **DELETE** /apps/{app-id}/users/{user-id} | Remove App User
*AppsApi* | [**update_app**](docs/AppsApi.md#update_app) | **PUT** /apps/{app-id} | Update App
*AttackTemplatesApi* | [**create_attack_module**](docs/AttackTemplatesApi.md#create_attack_module) | **POST** /attack-templates/{attack-template-id}/modules | Create Attack Module
*AttackTemplatesApi* | [**create_attack_template**](docs/AttackTemplatesApi.md#create_attack_template) | **POST** /attack-templates | Create Attack Template
*AttackTemplatesApi* | [**delete_attack_module**](docs/AttackTemplatesApi.md#delete_attack_module) | **DELETE** /attack-templates/{attack-template-id}/modules/{attack-module-id} | Delete Attack Module
*AttackTemplatesApi* | [**delete_attack_template**](docs/AttackTemplatesApi.md#delete_attack_template) | **DELETE** /attack-templates/{attack-template-id} | Delete Attack Template
*AttackTemplatesApi* | [**get_attack_modules**](docs/AttackTemplatesApi.md#get_attack_modules) | **GET** /attack-templates/{attack-template-id}/modules | Get Attack Modules
*AttackTemplatesApi* | [**get_attack_modules_configs**](docs/AttackTemplatesApi.md#get_attack_modules_configs) | **GET** /attack-templates/module-configs | Get Attack Modules Configs
*AttackTemplatesApi* | [**get_attack_template**](docs/AttackTemplatesApi.md#get_attack_template) | **GET** /attack-templates/{attack-template-id} | Get Attack Template
*AttackTemplatesApi* | [**get_attack_templates**](docs/AttackTemplatesApi.md#get_attack_templates) | **GET** /attack-templates | Get Attack Templates
*AttackTemplatesApi* | [**update_attack_module**](docs/AttackTemplatesApi.md#update_attack_module) | **PUT** /attack-templates/{attack-template-id}/modules/{attack-module-id} | Update Attack Module
*AttackTemplatesApi* | [**update_attack_template**](docs/AttackTemplatesApi.md#update_attack_template) | **PUT** /attack-templates/{attack-template-id} | Update Attack Template
*BlackoutsApi* | [**create_blackout**](docs/BlackoutsApi.md#create_blackout) | **POST** /blackouts | Create Blackout
*BlackoutsApi* | [**delete_blackout**](docs/BlackoutsApi.md#delete_blackout) | **DELETE** /blackouts/{blackout-id} | Delete Blackout
*BlackoutsApi* | [**get_blackout**](docs/BlackoutsApi.md#get_blackout) | **GET** /blackouts/{blackout-id} | Get Blackout
*BlackoutsApi* | [**get_blackouts**](docs/BlackoutsApi.md#get_blackouts) | **GET** /blackouts | Get Blackouts
*BlackoutsApi* | [**update_blackout**](docs/BlackoutsApi.md#update_blackout) | **PUT** /blackouts/{blackout-id} | Update Blackout
*EngineGroupsApi* | [**create_engine_group**](docs/EngineGroupsApi.md#create_engine_group) | **POST** /engine-groups | Create Engine Group
*EngineGroupsApi* | [**delete_engine_group**](docs/EngineGroupsApi.md#delete_engine_group) | **DELETE** /engine-groups/{engine-group-id} | Delete Engine Group
*EngineGroupsApi* | [**get_engine_group**](docs/EngineGroupsApi.md#get_engine_group) | **GET** /engine-groups/{engine-group-id} | Get Engine Group
*EngineGroupsApi* | [**get_engine_group_engines**](docs/EngineGroupsApi.md#get_engine_group_engines) | **GET** /engine-groups/{engine-group-id}/engines | Get Engine Group Engines
*EngineGroupsApi* | [**get_engine_groups**](docs/EngineGroupsApi.md#get_engine_groups) | **GET** /engine-groups | Get Engine Groups
*EngineGroupsApi* | [**update_engine_group**](docs/EngineGroupsApi.md#update_engine_group) | **PUT** /engine-groups/{engine-group-id} | Update Engine Group
*EnginesApi* | [**create_engine**](docs/EnginesApi.md#create_engine) | **POST** /engines | Create Engine
*EnginesApi* | [**delete_engine**](docs/EnginesApi.md#delete_engine) | **DELETE** /engines/{engine-id} | Delete Engine
*EnginesApi* | [**delete_engine_credential**](docs/EnginesApi.md#delete_engine_credential) | **DELETE** /engines/{engine-id}/credential | Delete Engine Credential
*EnginesApi* | [**get_engine**](docs/EnginesApi.md#get_engine) | **GET** /engines/{engine-id} | Get Engine
*EnginesApi* | [**get_engine_credential**](docs/EnginesApi.md#get_engine_credential) | **GET** /engines/{engine-id}/credential | Get Engine Credential
*EnginesApi* | [**get_engines**](docs/EnginesApi.md#get_engines) | **GET** /engines | Get Engines
*EnginesApi* | [**regenerate_engine_credential**](docs/EnginesApi.md#regenerate_engine_credential) | **PUT** /engines/{engine-id}/credential | Regenerate Engine Credential
*EnginesApi* | [**update_engine**](docs/EnginesApi.md#update_engine) | **PUT** /engines/{engine-id} | Update Engine
*EnginesApi* | [**upgrade_engine**](docs/EnginesApi.md#upgrade_engine) | **POST** /engines/{engine-id}/upgrade | Upgrade Engine
*FilesApi* | [**create_file**](docs/FilesApi.md#create_file) | **POST** /apps/{app-id}/files | Create File
*FilesApi* | [**delete_file**](docs/FilesApi.md#delete_file) | **DELETE** /apps/{app-id}/files/{file-id} | Delete File
*FilesApi* | [**get_file**](docs/FilesApi.md#get_file) | **GET** /apps/{app-id}/files/{file-id} | Get File
*FilesApi* | [**get_files**](docs/FilesApi.md#get_files) | **GET** /apps/{app-id}/files | Get Files
*FilesApi* | [**update_file**](docs/FilesApi.md#update_file) | **PUT** /apps/{app-id}/files/{file-id} | Update File
*FilesApi* | [**upload_file**](docs/FilesApi.md#upload_file) | **POST** /apps/{app-id}/files/{file-id} | Upload File Content
*ReportsApi* | [**delete_report**](docs/ReportsApi.md#delete_report) | **DELETE** /reports/{report-id} | Delete Report
*ReportsApi* | [**generate_report**](docs/ReportsApi.md#generate_report) | **POST** /reports | Generate Report
*ReportsApi* | [**get_report**](docs/ReportsApi.md#get_report) | **GET** /reports/{report-id} | Get Report
*ReportsApi* | [**get_reports**](docs/ReportsApi.md#get_reports) | **GET** /reports | Get Reports
*ScanConfigsApi* | [**create_scan_config**](docs/ScanConfigsApi.md#create_scan_config) | **POST** /scan-configs | Create Scan Config
*ScanConfigsApi* | [**delete_scan_config**](docs/ScanConfigsApi.md#delete_scan_config) | **DELETE** /scan-configs/{scan-config-id} | Delete Scan Config
*ScanConfigsApi* | [**get_scan_config**](docs/ScanConfigsApi.md#get_scan_config) | **GET** /scan-configs/{scan-config-id} | Get Scan Config
*ScanConfigsApi* | [**get_scan_config_options**](docs/ScanConfigsApi.md#get_scan_config_options) | **GET** /scan-configs/{scan-config-id}/options | Get Scan Config Options
*ScanConfigsApi* | [**get_scan_configs**](docs/ScanConfigsApi.md#get_scan_configs) | **GET** /scan-configs | Get Scan Configs
*ScanConfigsApi* | [**get_scan_configs_options_default**](docs/ScanConfigsApi.md#get_scan_configs_options_default) | **GET** /scan-configs/options/default | Get Scan Configs Options Default
*ScanConfigsApi* | [**update_scan_config**](docs/ScanConfigsApi.md#update_scan_config) | **PUT** /scan-configs/{scan-config-id} | Update Scan Config
*ScanConfigsApi* | [**update_scan_config_options**](docs/ScanConfigsApi.md#update_scan_config_options) | **PUT** /scan-configs/{scan-config-id}/options | Update Scan Config Options
*ScansApi* | [**delete_scan**](docs/ScansApi.md#delete_scan) | **DELETE** /scans/{scan-id} | Delete Scan
*ScansApi* | [**get_scan**](docs/ScansApi.md#get_scan) | **GET** /scans/{scan-id} | Get Scan
*ScansApi* | [**get_scan_action**](docs/ScansApi.md#get_scan_action) | **GET** /scans/{scan-id}/action | Get Scan Action
*ScansApi* | [**get_scan_engine_events**](docs/ScansApi.md#get_scan_engine_events) | **GET** /scans/{scan-id}/engine-events | Get Scan Engine Events
*ScansApi* | [**get_scan_execution_details**](docs/ScansApi.md#get_scan_execution_details) | **GET** /scans/{scan-id}/execution-details | Get Scan Execution Details
*ScansApi* | [**get_scan_platform_events**](docs/ScansApi.md#get_scan_platform_events) | **GET** /scans/{scan-id}/platform-events | Get Scan Platform Events
*ScansApi* | [**get_scans**](docs/ScansApi.md#get_scans) | **GET** /scans | Get Scans
*ScansApi* | [**submit_scan**](docs/ScansApi.md#submit_scan) | **POST** /scans | Submit Scan
*ScansApi* | [**submit_scan_action**](docs/ScansApi.md#submit_scan_action) | **PUT** /scans/{scan-id}/action | Submit Scan Action
*SchedulesApi* | [**create_schedule**](docs/SchedulesApi.md#create_schedule) | **POST** /schedules | Create Schedule
*SchedulesApi* | [**delete_schedule**](docs/SchedulesApi.md#delete_schedule) | **DELETE** /schedules/{schedule-id} | Delete Schedule
*SchedulesApi* | [**get_schedule**](docs/SchedulesApi.md#get_schedule) | **GET** /schedules/{schedule-id} | Get Schedule
*SchedulesApi* | [**get_schedules**](docs/SchedulesApi.md#get_schedules) | **GET** /schedules | Get Schedules
*SchedulesApi* | [**update_schedule**](docs/SchedulesApi.md#update_schedule) | **PUT** /schedules/{schedule-id} | Update Schedule
*SearchApi* | [**perform_search**](docs/SearchApi.md#perform_search) | **POST** /search | Perform Search
*TagsApi* | [**create_tag**](docs/TagsApi.md#create_tag) | **POST** /tags | Create Tag
*TagsApi* | [**delete_tag**](docs/TagsApi.md#delete_tag) | **DELETE** /tags/{tag-id} | Delete Tag
*TagsApi* | [**get_tag**](docs/TagsApi.md#get_tag) | **GET** /tags/{tag-id} | Get Tag
*TagsApi* | [**get_tags**](docs/TagsApi.md#get_tags) | **GET** /tags | Get Tags
*TagsApi* | [**update_tag**](docs/TagsApi.md#update_tag) | **PUT** /tags/{tag-id} | Update Tag
*TargetsApi* | [**create_target**](docs/TargetsApi.md#create_target) | **POST** /targets | Create Target
*TargetsApi* | [**delete_target**](docs/TargetsApi.md#delete_target) | **DELETE** /targets/{target-id} | Delete Target
*TargetsApi* | [**get_target**](docs/TargetsApi.md#get_target) | **GET** /targets/{target-id} | Get Target
*TargetsApi* | [**get_targets**](docs/TargetsApi.md#get_targets) | **GET** /targets | Get Targets
*TargetsApi* | [**update_target**](docs/TargetsApi.md#update_target) | **PUT** /targets/{target-id} | Update Target
*VariancesDocumentationApi* | [**get_documentation_by_variance**](docs/VariancesDocumentationApi.md#get_documentation_by_variance) | **GET** /vulnerabilities/{vuln-id}/variances/{variance-id}/documentation | Get Vulnerability Variance Documentation
*VariancesDocumentationApi* | [**get_documentation_by_variances**](docs/VariancesDocumentationApi.md#get_documentation_by_variances) | **POST** /vulnerabilities/variances/documentation | Get Vulnerability Variances Documentation
*VulnerabilitiesApi* | [**get_attack**](docs/VulnerabilitiesApi.md#get_attack) | **GET** /modules/{module-id}/attacks/{attack-id} | Get Attack
*VulnerabilitiesApi* | [**get_attack_documentation**](docs/VulnerabilitiesApi.md#get_attack_documentation) | **GET** /modules/{module-id}/attacks/{attack-id}/documentation | Get Attack Documentation
*VulnerabilitiesApi* | [**get_module**](docs/VulnerabilitiesApi.md#get_module) | **GET** /modules/{module-id} | Get Module
*VulnerabilitiesApi* | [**get_modules**](docs/VulnerabilitiesApi.md#get_modules) | **GET** /modules | Get Modules
*VulnerabilitiesApi* | [**get_vulnerabilities**](docs/VulnerabilitiesApi.md#get_vulnerabilities) | **GET** /vulnerabilities | Get Vulnerabilities
*VulnerabilitiesApi* | [**get_vulnerability**](docs/VulnerabilitiesApi.md#get_vulnerability) | **GET** /vulnerabilities/{vuln-id} | Get Vulnerability
*VulnerabilitiesApi* | [**get_vulnerability_discoveries**](docs/VulnerabilitiesApi.md#get_vulnerability_discoveries) | **GET** /vulnerabilities/{vuln-id}/discoveries | Get Vulnerability Discoveries
*VulnerabilitiesApi* | [**get_vulnerability_discovery**](docs/VulnerabilitiesApi.md#get_vulnerability_discovery) | **GET** /vulnerabilities/{vuln-id}/discoveries/{vuln-discovery-id} | Get Vulnerability Discovery
*VulnerabilitiesApi* | [**update_vulnerability**](docs/VulnerabilitiesApi.md#update_vulnerability) | **PUT** /vulnerabilities/{vuln-id} | Update Vulnerability
*VulnerabilityCommentsApi* | [**create_vulnerability_comment**](docs/VulnerabilityCommentsApi.md#create_vulnerability_comment) | **POST** /vulnerabilities/{vuln-id}/comments | Create Vulnerability Comment
*VulnerabilityCommentsApi* | [**delete_vulnerability_comment**](docs/VulnerabilityCommentsApi.md#delete_vulnerability_comment) | **DELETE** /vulnerabilities/{vuln-id}/comments/{comment-id} | Delete Vulnerability Comment
*VulnerabilityCommentsApi* | [**get_vulnerability_comment**](docs/VulnerabilityCommentsApi.md#get_vulnerability_comment) | **GET** /vulnerabilities/{vuln-id}/comments/{comment-id} | Get Vulnerability Comment
*VulnerabilityCommentsApi* | [**get_vulnerability_comments**](docs/VulnerabilityCommentsApi.md#get_vulnerability_comments) | **GET** /vulnerabilities/{vuln-id}/comments | Get Vulnerability Comments
*VulnerabilityCommentsApi* | [**update_vulnerability_comment**](docs/VulnerabilityCommentsApi.md#update_vulnerability_comment) | **PUT** /vulnerabilities/{vuln-id}/comments/{comment-id} | Update Vulnerability Comment
*VulnerabilityHistoryApi* | [**get_vulnerability_history**](docs/VulnerabilityHistoryApi.md#get_vulnerability_history) | **GET** /vulnerabilities/{vuln-id}/history | Get Vulnerability History


## Documentation For Models

 - [AlfDataFile](docs/AlfDataFile.md)
 - [App](docs/App.md)
 - [AttackDocumentation](docs/AttackDocumentation.md)
 - [AttackMetadata](docs/AttackMetadata.md)
 - [AttackModule](docs/AttackModule.md)
 - [AttackTemplate](docs/AttackTemplate.md)
 - [AttackerConfig](docs/AttackerConfig.md)
 - [AuthConfig](docs/AuthConfig.md)
 - [AutoSequenceConfig](docs/AutoSequenceConfig.md)
 - [BinaryContentType](docs/BinaryContentType.md)
 - [BinaryExtension](docs/BinaryExtension.md)
 - [Blackout](docs/Blackout.md)
 - [BrowserDoNotDownloadContentType](docs/BrowserDoNotDownloadContentType.md)
 - [BrowserDoNotDownloadExtension](docs/BrowserDoNotDownloadExtension.md)
 - [BrowserDownloadAllowlist](docs/BrowserDownloadAllowlist.md)
 - [BrowserFormLoginConfig](docs/BrowserFormLoginConfig.md)
 - [ChatbotConfig](docs/ChatbotConfig.md)
 - [ChromeHostConfig](docs/ChromeHostConfig.md)
 - [CrawlConfig](docs/CrawlConfig.md)
 - [CrawlerInitializationConfig](docs/CrawlerInitializationConfig.md)
 - [CrawlerMonitoringConfig](docs/CrawlerMonitoringConfig.md)
 - [CredentialResource](docs/CredentialResource.md)
 - [CustomHeaders](docs/CustomHeaders.md)
 - [CustomParameterFile](docs/CustomParameterFile.md)
 - [DefaultDoNotAttackParam](docs/DefaultDoNotAttackParam.md)
 - [DenyListExtension](docs/DenyListExtension.md)
 - [DomElementRestriction](docs/DomElementRestriction.md)
 - [DomRestrictions](docs/DomRestrictions.md)
 - [Engine](docs/Engine.md)
 - [EngineAssignment](docs/EngineAssignment.md)
 - [EngineGroup](docs/EngineGroup.md)
 - [EntityModelApp](docs/EntityModelApp.md)
 - [EntityModelAttackTemplate](docs/EntityModelAttackTemplate.md)
 - [EntityModelBlackout](docs/EntityModelBlackout.md)
 - [EntityModelEngine](docs/EntityModelEngine.md)
 - [EntityModelEngineGroup](docs/EntityModelEngineGroup.md)
 - [EntityModelFile](docs/EntityModelFile.md)
 - [EntityModelReport](docs/EntityModelReport.md)
 - [EntityModelScan](docs/EntityModelScan.md)
 - [EntityModelScanConfig](docs/EntityModelScanConfig.md)
 - [EntityModelSchedule](docs/EntityModelSchedule.md)
 - [EntityModelTag](docs/EntityModelTag.md)
 - [EntityModelTarget](docs/EntityModelTarget.md)
 - [EntityModelVulnerability](docs/EntityModelVulnerability.md)
 - [EntityModelVulnerabilityComment](docs/EntityModelVulnerabilityComment.md)
 - [EntityModelVulnerabilityDiscovery](docs/EntityModelVulnerabilityDiscovery.md)
 - [Error](docs/Error.md)
 - [Exchange](docs/Exchange.md)
 - [File](docs/File.md)
 - [FrameworkConfig](docs/FrameworkConfig.md)
 - [FrameworksCrawlConfig](docs/FrameworksCrawlConfig.md)
 - [Frequency](docs/Frequency.md)
 - [GlobalTokenReplacement](docs/GlobalTokenReplacement.md)
 - [GraphQlConfigObject](docs/GraphQlConfigObject.md)
 - [GrayListExtension](docs/GrayListExtension.md)
 - [HmacConfig](docs/HmacConfig.md)
 - [HtmlContentType](docs/HtmlContentType.md)
 - [HttpAuthExt](docs/HttpAuthExt.md)
 - [HttpHeadersConfig](docs/HttpHeadersConfig.md)
 - [HttpParameter](docs/HttpParameter.md)
 - [IdResource](docs/IdResource.md)
 - [Link](docs/Link.md)
 - [LockedCookie](docs/LockedCookie.md)
 - [LogEvent](docs/LogEvent.md)
 - [LuxorPageable](docs/LuxorPageable.md)
 - [MacroConfig](docs/MacroConfig.md)
 - [MacroFile](docs/MacroFile.md)
 - [MacroFile1](docs/MacroFile1.md)
 - [ManualCrawlingConfig](docs/ManualCrawlingConfig.md)
 - [ManualSequenceConfig](docs/ManualSequenceConfig.md)
 - [ModuleConfig](docs/ModuleConfig.md)
 - [ModuleMetadata](docs/ModuleMetadata.md)
 - [MsalConfig](docs/MsalConfig.md)
 - [MsalConfigTokenRefreshPeriod](docs/MsalConfigTokenRefreshPeriod.md)
 - [MsalConfigTokenRefreshPeriodUnitsInner](docs/MsalConfigTokenRefreshPeriodUnitsInner.md)
 - [MultiRegexUrlParserConfig](docs/MultiRegexUrlParserConfig.md)
 - [NetworkSettingsConfig](docs/NetworkSettingsConfig.md)
 - [OAuthCustomField](docs/OAuthCustomField.md)
 - [OauthConfig](docs/OauthConfig.md)
 - [OneTimePasswordConfig](docs/OneTimePasswordConfig.md)
 - [OneTimeTokenConfig](docs/OneTimeTokenConfig.md)
 - [PageApp](docs/PageApp.md)
 - [PageAttackTemplate](docs/PageAttackTemplate.md)
 - [PageBlackout](docs/PageBlackout.md)
 - [PageEngine](docs/PageEngine.md)
 - [PageEngineGroup](docs/PageEngineGroup.md)
 - [PageFile](docs/PageFile.md)
 - [PageMetadata](docs/PageMetadata.md)
 - [PageObject](docs/PageObject.md)
 - [PageReport](docs/PageReport.md)
 - [PageScan](docs/PageScan.md)
 - [PageScanConfig](docs/PageScanConfig.md)
 - [PageSchedule](docs/PageSchedule.md)
 - [PageTag](docs/PageTag.md)
 - [PageTarget](docs/PageTarget.md)
 - [PageVulnerability](docs/PageVulnerability.md)
 - [PageVulnerabilityComment](docs/PageVulnerabilityComment.md)
 - [PageVulnerabilityDiscovery](docs/PageVulnerabilityDiscovery.md)
 - [ParameterParserConfig](docs/ParameterParserConfig.md)
 - [ParameterTrainingConfig](docs/ParameterTrainingConfig.md)
 - [ParameterValue](docs/ParameterValue.md)
 - [ParameterValueConfig](docs/ParameterValueConfig.md)
 - [PerformanceConfig](docs/PerformanceConfig.md)
 - [ProxyConfig](docs/ProxyConfig.md)
 - [ProxyExclusions](docs/ProxyExclusions.md)
 - [ReadOnlyIdResource](docs/ReadOnlyIdResource.md)
 - [ReferenceResource](docs/ReferenceResource.md)
 - [Report](docs/Report.md)
 - [ReportGeneration](docs/ReportGeneration.md)
 - [RequiredIdResource](docs/RequiredIdResource.md)
 - [RootCause](docs/RootCause.md)
 - [Scan](docs/Scan.md)
 - [ScanConfig](docs/ScanConfig.md)
 - [ScanConfigOptions](docs/ScanConfigOptions.md)
 - [ScanExecutionDetails](docs/ScanExecutionDetails.md)
 - [ScanModuleParameterFiles](docs/ScanModuleParameterFiles.md)
 - [ScanStateActionResource](docs/ScanStateActionResource.md)
 - [ScanSubmitter](docs/ScanSubmitter.md)
 - [ScanVerificationResource](docs/ScanVerificationResource.md)
 - [Schedule](docs/Schedule.md)
 - [ScopeConstraint](docs/ScopeConstraint.md)
 - [SearchRequest](docs/SearchRequest.md)
 - [SeedUrl](docs/SeedUrl.md)
 - [SeleniumConfig](docs/SeleniumConfig.md)
 - [SeleniumFile](docs/SeleniumFile.md)
 - [SequenceConfig](docs/SequenceConfig.md)
 - [SequenceIgnoreContentType](docs/SequenceIgnoreContentType.md)
 - [SequenceIgnoreExtension](docs/SequenceIgnoreExtension.md)
 - [SequenceRequest](docs/SequenceRequest.md)
 - [Sort](docs/Sort.md)
 - [SpecializedScanParamsResource](docs/SpecializedScanParamsResource.md)
 - [SslCertConfig](docs/SslCertConfig.md)
 - [StandardUrlParserConfig](docs/StandardUrlParserConfig.md)
 - [StringReferenceResource](docs/StringReferenceResource.md)
 - [SwaggerFile](docs/SwaggerFile.md)
 - [Tag](docs/Tag.md)
 - [Target](docs/Target.md)
 - [TextContentType](docs/TextContentType.md)
 - [TextExtension](docs/TextExtension.md)
 - [TokenReplacement](docs/TokenReplacement.md)
 - [TokenReplacementConfig](docs/TokenReplacementConfig.md)
 - [TrafficFile](docs/TrafficFile.md)
 - [TrafficHeader](docs/TrafficHeader.md)
 - [TrainingParameter](docs/TrainingParameter.md)
 - [UserDoNotAttackParam](docs/UserDoNotAttackParam.md)
 - [ValidationError](docs/ValidationError.md)
 - [ValidationErrors](docs/ValidationErrors.md)
 - [Variance](docs/Variance.md)
 - [VarianceDocumentation](docs/VarianceDocumentation.md)
 - [VarianceFilterRequest](docs/VarianceFilterRequest.md)
 - [Vulnerability](docs/Vulnerability.md)
 - [VulnerabilityChange](docs/VulnerabilityChange.md)
 - [VulnerabilityComment](docs/VulnerabilityComment.md)
 - [VulnerabilityDiscovery](docs/VulnerabilityDiscovery.md)
 - [VulnerabilityUpdate](docs/VulnerabilityUpdate.md)
 - [VulnerabilityUpdateSource](docs/VulnerabilityUpdateSource.md)
 - [WebDriverConfig](docs/WebDriverConfig.md)
 - [WebServiceAuthConfig](docs/WebServiceAuthConfig.md)
 - [WebServiceConfig](docs/WebServiceConfig.md)
 - [WebServiceParameter](docs/WebServiceParameter.md)
 - [Wsdl](docs/Wsdl.md)
 - [XmlContentType](docs/XmlContentType.md)


<a id="documentation-for-authorization"></a>
## Documentation For Authorization

Endpoints do not require authorization.


## Author




