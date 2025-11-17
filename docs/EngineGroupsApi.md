# appsecapi.EngineGroupsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_engine_group**](EngineGroupsApi.md#create_engine_group) | **POST** /engine-groups | Create Engine Group
[**delete_engine_group**](EngineGroupsApi.md#delete_engine_group) | **DELETE** /engine-groups/{engine-group-id} | Delete Engine Group
[**get_engine_group**](EngineGroupsApi.md#get_engine_group) | **GET** /engine-groups/{engine-group-id} | Get Engine Group
[**get_engine_group_engines**](EngineGroupsApi.md#get_engine_group_engines) | **GET** /engine-groups/{engine-group-id}/engines | Get Engine Group Engines
[**get_engine_groups**](EngineGroupsApi.md#get_engine_groups) | **GET** /engine-groups | Get Engine Groups
[**update_engine_group**](EngineGroupsApi.md#update_engine_group) | **PUT** /engine-groups/{engine-group-id} | Update Engine Group


# **create_engine_group**
> create_engine_group(engine_group)

Create Engine Group

Create a new Engine Group.

### Example


```python
import appsecapi
from appsecapi.models.engine_group import EngineGroup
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
    api_instance = appsecapi.EngineGroupsApi(api_client)
    engine_group = appsecapi.EngineGroup() # EngineGroup | 

    try:
        # Create Engine Group
        api_instance.create_engine_group(engine_group)
    except Exception as e:
        print("Exception when calling EngineGroupsApi->create_engine_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_group** | [**EngineGroup**](EngineGroup.md)|  | 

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

# **delete_engine_group**
> delete_engine_group(engine_group_id)

Delete Engine Group

Delete an existing Engine Group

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
    api_instance = appsecapi.EngineGroupsApi(api_client)
    engine_group_id = 'engine_group_id_example' # str | 

    try:
        # Delete Engine Group
        api_instance.delete_engine_group(engine_group_id)
    except Exception as e:
        print("Exception when calling EngineGroupsApi->delete_engine_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_group_id** | **str**|  | 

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

# **get_engine_group**
> EntityModelEngineGroup get_engine_group(engine_group_id)

Get Engine Group

Get an Engine Group

### Example


```python
import appsecapi
from appsecapi.models.entity_model_engine_group import EntityModelEngineGroup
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
    api_instance = appsecapi.EngineGroupsApi(api_client)
    engine_group_id = 'engine_group_id_example' # str | 

    try:
        # Get Engine Group
        api_response = api_instance.get_engine_group(engine_group_id)
        print("The response of EngineGroupsApi->get_engine_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EngineGroupsApi->get_engine_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_group_id** | **str**|  | 

### Return type

[**EntityModelEngineGroup**](EntityModelEngineGroup.md)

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

# **get_engine_group_engines**
> PageEngine get_engine_group_engines(engine_group_id, index=index, size=size, sort=sort, page_token=page_token)

Get Engine Group Engines

Get Engines associated with an Engine Group

### Example


```python
import appsecapi
from appsecapi.models.page_engine import PageEngine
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
    api_instance = appsecapi.EngineGroupsApi(api_client)
    engine_group_id = 'engine_group_id_example' # str | 
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Engine Group Engines
        api_response = api_instance.get_engine_group_engines(engine_group_id, index=index, size=size, sort=sort, page_token=page_token)
        print("The response of EngineGroupsApi->get_engine_group_engines:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EngineGroupsApi->get_engine_group_engines: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_group_id** | **str**|  | 
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageEngine**](PageEngine.md)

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

# **get_engine_groups**
> PageEngineGroup get_engine_groups(index=index, size=size, sort=sort, page_token=page_token)

Get Engine Groups

Get a page of Engine Groups, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Engine Groups is "name" (ascending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_engine_group import PageEngineGroup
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
    api_instance = appsecapi.EngineGroupsApi(api_client)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Engine Groups
        api_response = api_instance.get_engine_groups(index=index, size=size, sort=sort, page_token=page_token)
        print("The response of EngineGroupsApi->get_engine_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EngineGroupsApi->get_engine_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageEngineGroup**](PageEngineGroup.md)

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

# **update_engine_group**
> update_engine_group(engine_group_id, engine_group)

Update Engine Group

Update an existing Engine Group

### Example


```python
import appsecapi
from appsecapi.models.engine_group import EngineGroup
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
    api_instance = appsecapi.EngineGroupsApi(api_client)
    engine_group_id = 'engine_group_id_example' # str | 
    engine_group = appsecapi.EngineGroup() # EngineGroup | 

    try:
        # Update Engine Group
        api_instance.update_engine_group(engine_group_id, engine_group)
    except Exception as e:
        print("Exception when calling EngineGroupsApi->update_engine_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_group_id** | **str**|  | 
 **engine_group** | [**EngineGroup**](EngineGroup.md)|  | 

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

