# appsecapi.TargetsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_target**](TargetsApi.md#create_target) | **POST** /targets | Create Target
[**delete_target**](TargetsApi.md#delete_target) | **DELETE** /targets/{target-id} | Delete Target
[**get_target**](TargetsApi.md#get_target) | **GET** /targets/{target-id} | Get Target
[**get_targets**](TargetsApi.md#get_targets) | **GET** /targets | Get Targets
[**update_target**](TargetsApi.md#update_target) | **PUT** /targets/{target-id} | Update Target


# **create_target**
> create_target(target)

Create Target

Create a Target

### Example


```python
import appsecapi
from appsecapi.models.target import Target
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
    api_instance = appsecapi.TargetsApi(api_client)
    target = appsecapi.Target() # Target | 

    try:
        # Create Target
        api_instance.create_target(target)
    except Exception as e:
        print("Exception when calling TargetsApi->create_target: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **target** | [**Target**](Target.md)|  | 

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

# **delete_target**
> delete_target(target_id)

Delete Target

Delete an existing Target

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
    api_instance = appsecapi.TargetsApi(api_client)
    target_id = 'target_id_example' # str | 

    try:
        # Delete Target
        api_instance.delete_target(target_id)
    except Exception as e:
        print("Exception when calling TargetsApi->delete_target: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **target_id** | **str**|  | 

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

# **get_target**
> EntityModelTarget get_target(target_id)

Get Target

Get a Target

### Example


```python
import appsecapi
from appsecapi.models.entity_model_target import EntityModelTarget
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
    api_instance = appsecapi.TargetsApi(api_client)
    target_id = 'target_id_example' # str | 

    try:
        # Get Target
        api_response = api_instance.get_target(target_id)
        print("The response of TargetsApi->get_target:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TargetsApi->get_target: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **target_id** | **str**|  | 

### Return type

[**EntityModelTarget**](EntityModelTarget.md)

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

# **get_targets**
> PageTarget get_targets(index=index, size=size, sort=sort, page_token=page_token)

Get Targets

Get a page of Targets, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Targets is "domain" (ascending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_target import PageTarget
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
    api_instance = appsecapi.TargetsApi(api_client)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Targets
        api_response = api_instance.get_targets(index=index, size=size, sort=sort, page_token=page_token)
        print("The response of TargetsApi->get_targets:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TargetsApi->get_targets: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageTarget**](PageTarget.md)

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

# **update_target**
> update_target(target_id, target)

Update Target

Update a Target

### Example


```python
import appsecapi
from appsecapi.models.target import Target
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
    api_instance = appsecapi.TargetsApi(api_client)
    target_id = 'target_id_example' # str | 
    target = appsecapi.Target() # Target | 

    try:
        # Update Target
        api_instance.update_target(target_id, target)
    except Exception as e:
        print("Exception when calling TargetsApi->update_target: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **target_id** | **str**|  | 
 **target** | [**Target**](Target.md)|  | 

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

