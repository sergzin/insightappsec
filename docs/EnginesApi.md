# appsecapi.EnginesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_engine**](EnginesApi.md#create_engine) | **POST** /engines | Create Engine
[**delete_engine**](EnginesApi.md#delete_engine) | **DELETE** /engines/{engine-id} | Delete Engine
[**delete_engine_credential**](EnginesApi.md#delete_engine_credential) | **DELETE** /engines/{engine-id}/credential | Delete Engine Credential
[**get_engine**](EnginesApi.md#get_engine) | **GET** /engines/{engine-id} | Get Engine
[**get_engine_credential**](EnginesApi.md#get_engine_credential) | **GET** /engines/{engine-id}/credential | Get Engine Credential
[**get_engines**](EnginesApi.md#get_engines) | **GET** /engines | Get Engines
[**regenerate_engine_credential**](EnginesApi.md#regenerate_engine_credential) | **PUT** /engines/{engine-id}/credential | Regenerate Engine Credential
[**update_engine**](EnginesApi.md#update_engine) | **PUT** /engines/{engine-id} | Update Engine
[**upgrade_engine**](EnginesApi.md#upgrade_engine) | **POST** /engines/{engine-id}/upgrade | Upgrade Engine


# **create_engine**
> create_engine(engine)

Create Engine

Create a new Engine.

### Example


```python
import appsecapi
from appsecapi.models.engine import Engine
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
    api_instance = appsecapi.EnginesApi(api_client)
    engine = appsecapi.Engine() # Engine | 

    try:
        # Create Engine
        api_instance.create_engine(engine)
    except Exception as e:
        print("Exception when calling EnginesApi->create_engine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine** | [**Engine**](Engine.md)|  | 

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

# **delete_engine**
> delete_engine(engine_id)

Delete Engine

Delete an existing Engine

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
    api_instance = appsecapi.EnginesApi(api_client)
    engine_id = 'engine_id_example' # str | 

    try:
        # Delete Engine
        api_instance.delete_engine(engine_id)
    except Exception as e:
        print("Exception when calling EnginesApi->delete_engine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_id** | **str**|  | 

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

# **delete_engine_credential**
> delete_engine_credential(engine_id)

Delete Engine Credential

Delete an Engine Credential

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
    api_instance = appsecapi.EnginesApi(api_client)
    engine_id = 'engine_id_example' # str | 

    try:
        # Delete Engine Credential
        api_instance.delete_engine_credential(engine_id)
    except Exception as e:
        print("Exception when calling EnginesApi->delete_engine_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_id** | **str**|  | 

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

# **get_engine**
> EntityModelEngine get_engine(engine_id)

Get Engine

Get an Engine

### Example


```python
import appsecapi
from appsecapi.models.entity_model_engine import EntityModelEngine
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
    api_instance = appsecapi.EnginesApi(api_client)
    engine_id = 'engine_id_example' # str | 

    try:
        # Get Engine
        api_response = api_instance.get_engine(engine_id)
        print("The response of EnginesApi->get_engine:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EnginesApi->get_engine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_id** | **str**|  | 

### Return type

[**EntityModelEngine**](EntityModelEngine.md)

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

# **get_engine_credential**
> CredentialResource get_engine_credential(engine_id)

Get Engine Credential

Get an Engine Credential

### Example


```python
import appsecapi
from appsecapi.models.credential_resource import CredentialResource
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
    api_instance = appsecapi.EnginesApi(api_client)
    engine_id = 'engine_id_example' # str | 

    try:
        # Get Engine Credential
        api_response = api_instance.get_engine_credential(engine_id)
        print("The response of EnginesApi->get_engine_credential:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EnginesApi->get_engine_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_id** | **str**|  | 

### Return type

[**CredentialResource**](CredentialResource.md)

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

# **get_engines**
> PageEngine get_engines(page_config)

Get Engines

Get a page of Engines, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Engines is "name" (ascending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.luxor_pageable import LuxorPageable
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
    api_instance = appsecapi.EnginesApi(api_client)
    page_config = appsecapi.LuxorPageable() # LuxorPageable | 

    try:
        # Get Engines
        api_response = api_instance.get_engines(page_config)
        print("The response of EnginesApi->get_engines:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EnginesApi->get_engines: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_config** | [**LuxorPageable**](.md)|  | 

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

# **regenerate_engine_credential**
> regenerate_engine_credential(engine_id)

Regenerate Engine Credential

Regenerate an Engine Credential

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
    api_instance = appsecapi.EnginesApi(api_client)
    engine_id = 'engine_id_example' # str | 

    try:
        # Regenerate Engine Credential
        api_instance.regenerate_engine_credential(engine_id)
    except Exception as e:
        print("Exception when calling EnginesApi->regenerate_engine_credential: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_id** | **str**|  | 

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
**200** | OK |  -  |
**400** | Bad Request |  -  |
**401** | Unauthenticated |  -  |
**403** | Unauthorized |  -  |
**404** | Resource not found |  -  |
**500** | Internal error |  -  |
**409** | Action conflict |  -  |
**422** | Resource validation error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_engine**
> update_engine(engine_id, engine)

Update Engine

Update an existing Engine

### Example


```python
import appsecapi
from appsecapi.models.engine import Engine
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
    api_instance = appsecapi.EnginesApi(api_client)
    engine_id = 'engine_id_example' # str | 
    engine = appsecapi.Engine() # Engine | 

    try:
        # Update Engine
        api_instance.update_engine(engine_id, engine)
    except Exception as e:
        print("Exception when calling EnginesApi->update_engine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_id** | **str**|  | 
 **engine** | [**Engine**](Engine.md)|  | 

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

# **upgrade_engine**
> upgrade_engine(engine_id)

Upgrade Engine

Upgrade an Engine. In order to upgrade the engine must be in IDLE state and not have latest version.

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
    api_instance = appsecapi.EnginesApi(api_client)
    engine_id = 'engine_id_example' # str | 

    try:
        # Upgrade Engine
        api_instance.upgrade_engine(engine_id)
    except Exception as e:
        print("Exception when calling EnginesApi->upgrade_engine: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **engine_id** | **str**|  | 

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
**202** | Accepted |  -  |
**400** | Bad Request |  -  |
**401** | Unauthenticated |  -  |
**403** | Unauthorized |  -  |
**404** | Resource not found |  -  |
**500** | Internal error |  -  |
**409** | Action conflict |  -  |
**422** | Resource validation error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

