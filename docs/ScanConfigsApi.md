# appsecapi.ScanConfigsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_scan_config**](ScanConfigsApi.md#create_scan_config) | **POST** /scan-configs | Create Scan Config
[**delete_scan_config**](ScanConfigsApi.md#delete_scan_config) | **DELETE** /scan-configs/{scan-config-id} | Delete Scan Config
[**get_scan_config**](ScanConfigsApi.md#get_scan_config) | **GET** /scan-configs/{scan-config-id} | Get Scan Config
[**get_scan_config_options**](ScanConfigsApi.md#get_scan_config_options) | **GET** /scan-configs/{scan-config-id}/options | Get Scan Config Options
[**get_scan_configs**](ScanConfigsApi.md#get_scan_configs) | **GET** /scan-configs | Get Scan Configs
[**get_scan_configs_options_default**](ScanConfigsApi.md#get_scan_configs_options_default) | **GET** /scan-configs/options/default | Get Scan Configs Options Default
[**update_scan_config**](ScanConfigsApi.md#update_scan_config) | **PUT** /scan-configs/{scan-config-id} | Update Scan Config
[**update_scan_config_options**](ScanConfigsApi.md#update_scan_config_options) | **PUT** /scan-configs/{scan-config-id}/options | Update Scan Config Options


# **create_scan_config**
> create_scan_config(scan_config)

Create Scan Config

Create a new Scan Config

### Example


```python
import appsecapi
from appsecapi.models.scan_config import ScanConfig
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
    api_instance = appsecapi.ScanConfigsApi(api_client)
    scan_config = appsecapi.ScanConfig() # ScanConfig | 

    try:
        # Create Scan Config
        api_instance.create_scan_config(scan_config)
    except Exception as e:
        print("Exception when calling ScanConfigsApi->create_scan_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_config** | [**ScanConfig**](ScanConfig.md)|  | 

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

# **delete_scan_config**
> delete_scan_config(scan_config_id)

Delete Scan Config

Delete an existing Scan Config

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
    api_instance = appsecapi.ScanConfigsApi(api_client)
    scan_config_id = 'scan_config_id_example' # str | 

    try:
        # Delete Scan Config
        api_instance.delete_scan_config(scan_config_id)
    except Exception as e:
        print("Exception when calling ScanConfigsApi->delete_scan_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_config_id** | **str**|  | 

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

# **get_scan_config**
> EntityModelScanConfig get_scan_config(scan_config_id)

Get Scan Config

Get a Scan Config

### Example


```python
import appsecapi
from appsecapi.models.entity_model_scan_config import EntityModelScanConfig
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
    api_instance = appsecapi.ScanConfigsApi(api_client)
    scan_config_id = 'scan_config_id_example' # str | 

    try:
        # Get Scan Config
        api_response = api_instance.get_scan_config(scan_config_id)
        print("The response of ScanConfigsApi->get_scan_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScanConfigsApi->get_scan_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_config_id** | **str**|  | 

### Return type

[**EntityModelScanConfig**](EntityModelScanConfig.md)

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

# **get_scan_config_options**
> ScanConfigOptions get_scan_config_options(scan_config_id)

Get Scan Config Options

Get the current options of a Scan Config

### Example


```python
import appsecapi
from appsecapi.models.scan_config_options import ScanConfigOptions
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
    api_instance = appsecapi.ScanConfigsApi(api_client)
    scan_config_id = 'scan_config_id_example' # str | 

    try:
        # Get Scan Config Options
        api_response = api_instance.get_scan_config_options(scan_config_id)
        print("The response of ScanConfigsApi->get_scan_config_options:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScanConfigsApi->get_scan_config_options: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_config_id** | **str**|  | 

### Return type

[**ScanConfigOptions**](ScanConfigOptions.md)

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

# **get_scan_configs**
> PageScanConfig get_scan_configs(include_errors=include_errors, index=index, size=size, sort=sort, page_token=page_token)

Get Scan Configs

Get a page of Scan Configs, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Scan Configs is "name" (ascending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p> <p>By default, the <code>errors</code> property is populated and requires validation of each scan config's options in order to do so; this can be expensive in a number of cases, such as options with a number of associated files or credentials, and requests with a large page size may suffer as a result. Including the <code>include-errors=false</code> request parameter will dramatically reduce response times for calls to this endpoint.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_scan_config import PageScanConfig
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
    api_instance = appsecapi.ScanConfigsApi(api_client)
    include_errors = True # bool |  (optional) (default to True)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Scan Configs
        api_response = api_instance.get_scan_configs(include_errors=include_errors, index=index, size=size, sort=sort, page_token=page_token)
        print("The response of ScanConfigsApi->get_scan_configs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScanConfigsApi->get_scan_configs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **include_errors** | **bool**|  | [optional] [default to True]
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageScanConfig**](PageScanConfig.md)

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

# **get_scan_configs_options_default**
> ScanConfigOptions get_scan_configs_options_default()

Get Scan Configs Options Default

Get the current default options

### Example


```python
import appsecapi
from appsecapi.models.scan_config_options import ScanConfigOptions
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
    api_instance = appsecapi.ScanConfigsApi(api_client)

    try:
        # Get Scan Configs Options Default
        api_response = api_instance.get_scan_configs_options_default()
        print("The response of ScanConfigsApi->get_scan_configs_options_default:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScanConfigsApi->get_scan_configs_options_default: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ScanConfigOptions**](ScanConfigOptions.md)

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

# **update_scan_config**
> update_scan_config(scan_config_id, scan_config)

Update Scan Config

Update an existing Scan Config

### Example


```python
import appsecapi
from appsecapi.models.scan_config import ScanConfig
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
    api_instance = appsecapi.ScanConfigsApi(api_client)
    scan_config_id = 'scan_config_id_example' # str | 
    scan_config = appsecapi.ScanConfig() # ScanConfig | 

    try:
        # Update Scan Config
        api_instance.update_scan_config(scan_config_id, scan_config)
    except Exception as e:
        print("Exception when calling ScanConfigsApi->update_scan_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_config_id** | **str**|  | 
 **scan_config** | [**ScanConfig**](ScanConfig.md)|  | 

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

# **update_scan_config_options**
> update_scan_config_options(scan_config_id, scan_config_options)

Update Scan Config Options

Update the options of a Scan Config

### Example


```python
import appsecapi
from appsecapi.models.scan_config_options import ScanConfigOptions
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
    api_instance = appsecapi.ScanConfigsApi(api_client)
    scan_config_id = 'scan_config_id_example' # str | 
    scan_config_options = appsecapi.ScanConfigOptions() # ScanConfigOptions | 

    try:
        # Update Scan Config Options
        api_instance.update_scan_config_options(scan_config_id, scan_config_options)
    except Exception as e:
        print("Exception when calling ScanConfigsApi->update_scan_config_options: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **scan_config_id** | **str**|  | 
 **scan_config_options** | [**ScanConfigOptions**](ScanConfigOptions.md)|  | 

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

