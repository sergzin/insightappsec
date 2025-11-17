# appsecapi.ScansApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_scan**](ScansApi.md#delete_scan) | **DELETE** /scans/{scan-id} | Delete Scan
[**get_scan**](ScansApi.md#get_scan) | **GET** /scans/{scan-id} | Get Scan
[**get_scan_action**](ScansApi.md#get_scan_action) | **GET** /scans/{scan-id}/action | Get Scan Action
[**get_scan_engine_events**](ScansApi.md#get_scan_engine_events) | **GET** /scans/{scan-id}/engine-events | Get Scan Engine Events
[**get_scan_execution_details**](ScansApi.md#get_scan_execution_details) | **GET** /scans/{scan-id}/execution-details | Get Scan Execution Details
[**get_scan_platform_events**](ScansApi.md#get_scan_platform_events) | **GET** /scans/{scan-id}/platform-events | Get Scan Platform Events
[**get_scans**](ScansApi.md#get_scans) | **GET** /scans | Get Scans
[**submit_scan**](ScansApi.md#submit_scan) | **POST** /scans | Submit Scan
[**submit_scan_action**](ScansApi.md#submit_scan_action) | **PUT** /scans/{scan-id}/action | Submit Scan Action


# **delete_scan**
> delete_scan(scan_id)

Delete Scan

Delete a Scan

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
    api_instance = appsecapi.ScansApi(api_client)
    scan_id = 'scan_id_example' # str | 

    try:
        # Delete Scan
        api_instance.delete_scan(scan_id)
    except Exception as e:
        print("Exception when calling ScansApi->delete_scan: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_id** | **str**|  | 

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

# **get_scan**
> EntityModelScan get_scan(scan_id)

Get Scan

Get a Scan

### Example


```python
import appsecapi
from appsecapi.models.entity_model_scan import EntityModelScan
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
    api_instance = appsecapi.ScansApi(api_client)
    scan_id = 'scan_id_example' # str | 

    try:
        # Get Scan
        api_response = api_instance.get_scan(scan_id)
        print("The response of ScansApi->get_scan:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScansApi->get_scan: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_id** | **str**|  | 

### Return type

[**EntityModelScan**](EntityModelScan.md)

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

# **get_scan_action**
> ScanStateActionResource get_scan_action(scan_id)

Get Scan Action

Get any current Scan action

### Example


```python
import appsecapi
from appsecapi.models.scan_state_action_resource import ScanStateActionResource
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
    api_instance = appsecapi.ScansApi(api_client)
    scan_id = 'scan_id_example' # str | 

    try:
        # Get Scan Action
        api_response = api_instance.get_scan_action(scan_id)
        print("The response of ScansApi->get_scan_action:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScansApi->get_scan_action: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_id** | **str**|  | 

### Return type

[**ScanStateActionResource**](ScanStateActionResource.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_scan_engine_events**
> List[LogEvent] get_scan_engine_events(scan_id)

Get Scan Engine Events

Get the engine events from a Scan

### Example


```python
import appsecapi
from appsecapi.models.log_event import LogEvent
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
    api_instance = appsecapi.ScansApi(api_client)
    scan_id = 'scan_id_example' # str | 

    try:
        # Get Scan Engine Events
        api_response = api_instance.get_scan_engine_events(scan_id)
        print("The response of ScansApi->get_scan_engine_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScansApi->get_scan_engine_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_id** | **str**|  | 

### Return type

[**List[LogEvent]**](LogEvent.md)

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

# **get_scan_execution_details**
> ScanExecutionDetails get_scan_execution_details(scan_id)

Get Scan Execution Details

Get real-time details of the execution of a Scan

### Example


```python
import appsecapi
from appsecapi.models.scan_execution_details import ScanExecutionDetails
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
    api_instance = appsecapi.ScansApi(api_client)
    scan_id = 'scan_id_example' # str | 

    try:
        # Get Scan Execution Details
        api_response = api_instance.get_scan_execution_details(scan_id)
        print("The response of ScansApi->get_scan_execution_details:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScansApi->get_scan_execution_details: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_id** | **str**|  | 

### Return type

[**ScanExecutionDetails**](ScanExecutionDetails.md)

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

# **get_scan_platform_events**
> List[LogEvent] get_scan_platform_events(scan_id)

Get Scan Platform Events

Get the platform events from a Scan

### Example


```python
import appsecapi
from appsecapi.models.log_event import LogEvent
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
    api_instance = appsecapi.ScansApi(api_client)
    scan_id = 'scan_id_example' # str | 

    try:
        # Get Scan Platform Events
        api_response = api_instance.get_scan_platform_events(scan_id)
        print("The response of ScansApi->get_scan_platform_events:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScansApi->get_scan_platform_events: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_id** | **str**|  | 

### Return type

[**List[LogEvent]**](LogEvent.md)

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

# **get_scans**
> PageScan get_scans(index=index, size=size, sort=sort, page_token=page_token)

Get Scans

Get a page of Scans, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Scans is "submit_time" (descending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_scan import PageScan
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
    api_instance = appsecapi.ScansApi(api_client)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Scans
        api_response = api_instance.get_scans(index=index, size=size, sort=sort, page_token=page_token)
        print("The response of ScansApi->get_scans:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScansApi->get_scans: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageScan**](PageScan.md)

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

# **submit_scan**
> submit_scan(scan)

Submit Scan

Submit a new Scan

### Example


```python
import appsecapi
from appsecapi.models.scan import Scan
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
    api_instance = appsecapi.ScansApi(api_client)
    scan = appsecapi.Scan() # Scan | 

    try:
        # Submit Scan
        api_instance.submit_scan(scan)
    except Exception as e:
        print("Exception when calling ScansApi->submit_scan: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan** | [**Scan**](Scan.md)|  | 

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

# **submit_scan_action**
> submit_scan_action(scan_id, scan_state_action_resource)

Submit Scan Action

Submit a new Scan action

### Example


```python
import appsecapi
from appsecapi.models.scan_state_action_resource import ScanStateActionResource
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
    api_instance = appsecapi.ScansApi(api_client)
    scan_id = 'scan_id_example' # str | 
    scan_state_action_resource = appsecapi.ScanStateActionResource() # ScanStateActionResource | 

    try:
        # Submit Scan Action
        api_instance.submit_scan_action(scan_id, scan_state_action_resource)
    except Exception as e:
        print("Exception when calling ScansApi->submit_scan_action: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_id** | **str**|  | 
 **scan_state_action_resource** | [**ScanStateActionResource**](ScanStateActionResource.md)|  | 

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
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Unauthenticated |  -  |
**403** | Unauthorized |  -  |
**404** | Resource not found |  -  |
**500** | Internal error |  -  |
**409** | Action conflict |  -  |
**422** | Resource validation error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

