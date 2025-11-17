# appsecapi.ReportsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_report**](ReportsApi.md#delete_report) | **DELETE** /reports/{report-id} | Delete Report
[**generate_report**](ReportsApi.md#generate_report) | **POST** /reports | Generate Report
[**get_report**](ReportsApi.md#get_report) | **GET** /reports/{report-id} | Get Report
[**get_reports**](ReportsApi.md#get_reports) | **GET** /reports | Get Reports


# **delete_report**
> delete_report(report_id)

Delete Report

Delete an existing Report

### Example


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
    api_instance = appsecapi.ReportsApi(api_client)
    report_id = 'report_id_example' # str | 

    try:
        # Delete Report
        api_instance.delete_report(report_id)
    except Exception as e:
        print("Exception when calling ReportsApi->delete_report: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **report_id** | **str**|  | 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**415** | Unsupported Media Type |  -  |
**204** | No Content |  -  |
**400** | Bad Request |  -  |
**401** | Unauthenticated |  -  |
**403** | Unauthorized |  -  |
**404** | Resource not found |  -  |
**500** | Internal error |  -  |
**409** | Action conflict |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **generate_report**
> generate_report(report_generation)

Generate Report

Generate a new Report<br><br>The following table outlines per report type whether a field is required (<span>&#9989;</span>), optional (<span>&#10035;</span>) or not to be included (<span>&#10060;</span>) for report generation<table> <thead><tr> <th>Report Type</th> <th>name</th> <th>type</th> <th>format</th> <th>scanId</th> <th>filter</th> </tr> </thead> <tbody> <tr><td><code>VULN_SUMMARY</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr> <td><code>VULN_REMEDIATION</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr><td><code>PCI_COMPLIANCE</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr><td><code>PCI4_COMPLIANCE</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr><td><code>OWASP_2013_COMPLIANCE</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr><td><code>OWASP_2017_COMPLIANCE</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr><td><code>OWASP_2021_COMPLIANCE</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr><td><code>OWASP_2023API_COMPLIANCE</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr><td><code>GDPR_2016_COMPLIANCE</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr><td><code>SOX_COMPLIANCE</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tr><td><code>HIPAA_COMPLIANCE</code></td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#9989;</span><br/> </td> <td><span>&#10035;</span><br/> </td> </tr> <tbody> </table>

### Example


```python
import appsecapi
from appsecapi.models.report_generation import ReportGeneration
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
    api_instance = appsecapi.ReportsApi(api_client)
    report_generation = appsecapi.ReportGeneration() # ReportGeneration | 

    try:
        # Generate Report
        api_instance.generate_report(report_generation)
    except Exception as e:
        print("Exception when calling ReportsApi->generate_report: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **report_generation** | [**ReportGeneration**](ReportGeneration.md)|  | 

### Return type

void (empty response body)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**415** | Unsupported Media Type |  -  |
**201** | Created |  -  |
**400** | Bad Request |  -  |
**401** | Unauthenticated |  -  |
**403** | Unauthorized |  -  |
**404** | Resource not found |  -  |
**500** | Internal error |  -  |
**409** | Action conflict |  -  |
**422** | Resource validation error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_report**
> bytearray get_report(report_id)

Get Report

Get a Report <br/><b> NOTE: This API allows for the retrieval of both Report Information and Report Contents depending on which Mime-Type the client advertises acceptance of in the <code>Accept</code> header passed in the call.</b></br> When retrieving only the Report Information the client should supply an <code>Accept</code> header value that indicates acceptance of the <code>application/json</code> mime type only.</br></br> To download the Report Contents the client is required to supply <code>Accept</code> header values that indicate acceptance of <code>application/pdf</code> for PDF reports, <code>application/zip</code> for HTML reports or <code>text/csv</code> for CSV reports. To ensure errors can be returned <code>application/json</code> should also be provided as the second <code>Accept</code> header value. Attempts to download a report for which the generation status is not <code>COMPLETE</code> will result in a response of "204 No Content".<br/> This request can be polled until the status becomes <code>COMPLETE</code>

### Example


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
    api_instance = appsecapi.ReportsApi(api_client)
    report_id = 'report_id_example' # str | 

    try:
        # Get Report
        api_response = api_instance.get_report(report_id)
        print("The response of ReportsApi->get_report:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ReportsApi->get_report: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **report_id** | **str**|  | 

### Return type

**bytearray**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv, application/zip, application/pdf

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**415** | Unsupported Media Type |  -  |
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Unauthenticated |  -  |
**403** | Unauthorized |  -  |
**404** | Resource not found |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_reports**
> PageReport get_reports(index=index, size=size, sort=sort, page_token=page_token)

Get Reports

Get a page of Reports, based on the supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Reports is "generatedDate" (descending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_report import PageReport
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
    api_instance = appsecapi.ReportsApi(api_client)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Reports
        api_response = api_instance.get_reports(index=index, size=size, sort=sort, page_token=page_token)
        print("The response of ReportsApi->get_reports:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ReportsApi->get_reports: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageReport**](PageReport.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**415** | Unsupported Media Type |  -  |
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Unauthenticated |  -  |
**403** | Unauthorized |  -  |
**404** | Resource not found |  -  |
**500** | Internal error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

