# appsecapi.BlackoutsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_blackout**](BlackoutsApi.md#create_blackout) | **POST** /blackouts | Create Blackout
[**delete_blackout**](BlackoutsApi.md#delete_blackout) | **DELETE** /blackouts/{blackout-id} | Delete Blackout
[**get_blackout**](BlackoutsApi.md#get_blackout) | **GET** /blackouts/{blackout-id} | Get Blackout
[**get_blackouts**](BlackoutsApi.md#get_blackouts) | **GET** /blackouts | Get Blackouts
[**update_blackout**](BlackoutsApi.md#update_blackout) | **PUT** /blackouts/{blackout-id} | Update Blackout


# **create_blackout**
> create_blackout(blackout)

Create Blackout

Create a new Blackout

### Example


```python
import appsecapi
from appsecapi.models.blackout import Blackout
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
    api_instance = appsecapi.BlackoutsApi(api_client)
    blackout = appsecapi.Blackout() # Blackout | 

    try:
        # Create Blackout
        api_instance.create_blackout(blackout)
    except Exception as e:
        print("Exception when calling BlackoutsApi->create_blackout: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **blackout** | [**Blackout**](Blackout.md)|  | 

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

# **delete_blackout**
> delete_blackout(blackout_id)

Delete Blackout

Delete an existing Blackout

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
    api_instance = appsecapi.BlackoutsApi(api_client)
    blackout_id = 'blackout_id_example' # str | 

    try:
        # Delete Blackout
        api_instance.delete_blackout(blackout_id)
    except Exception as e:
        print("Exception when calling BlackoutsApi->delete_blackout: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **blackout_id** | **str**|  | 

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

# **get_blackout**
> EntityModelBlackout get_blackout(blackout_id)

Get Blackout

Get a Blackout

### Example


```python
import appsecapi
from appsecapi.models.entity_model_blackout import EntityModelBlackout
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
    api_instance = appsecapi.BlackoutsApi(api_client)
    blackout_id = 'blackout_id_example' # str | 

    try:
        # Get Blackout
        api_response = api_instance.get_blackout(blackout_id)
        print("The response of BlackoutsApi->get_blackout:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlackoutsApi->get_blackout: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **blackout_id** | **str**|  | 

### Return type

[**EntityModelBlackout**](EntityModelBlackout.md)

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

# **get_blackouts**
> PageBlackout get_blackouts(index=index, size=size, sort=sort, page_token=page_token)

Get Blackouts

Get a page of Blackouts, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Blackouts is "name" (ascending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_blackout import PageBlackout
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
    api_instance = appsecapi.BlackoutsApi(api_client)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Blackouts
        api_response = api_instance.get_blackouts(index=index, size=size, sort=sort, page_token=page_token)
        print("The response of BlackoutsApi->get_blackouts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BlackoutsApi->get_blackouts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageBlackout**](PageBlackout.md)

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

# **update_blackout**
> update_blackout(blackout_id, blackout)

Update Blackout

Update an existing Blackout

### Example


```python
import appsecapi
from appsecapi.models.blackout import Blackout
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
    api_instance = appsecapi.BlackoutsApi(api_client)
    blackout_id = 'blackout_id_example' # str | 
    blackout = appsecapi.Blackout() # Blackout | 

    try:
        # Update Blackout
        api_instance.update_blackout(blackout_id, blackout)
    except Exception as e:
        print("Exception when calling BlackoutsApi->update_blackout: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **blackout_id** | **str**|  | 
 **blackout** | [**Blackout**](Blackout.md)|  | 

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

