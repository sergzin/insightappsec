# appsecapi.AppsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_app_tag**](AppsApi.md#add_app_tag) | **POST** /apps/{app-id}/tags | Add App Tag
[**add_app_user**](AppsApi.md#add_app_user) | **POST** /apps/{app-id}/users | Add App User
[**create_app**](AppsApi.md#create_app) | **POST** /apps | Create App
[**delete_app**](AppsApi.md#delete_app) | **DELETE** /apps/{app-id} | Delete App
[**get_app**](AppsApi.md#get_app) | **GET** /apps/{app-id} | Get App
[**get_app_tags**](AppsApi.md#get_app_tags) | **GET** /apps/{app-id}/tags | Get App Tags
[**get_app_users**](AppsApi.md#get_app_users) | **GET** /apps/{app-id}/users | Get App Users
[**get_apps**](AppsApi.md#get_apps) | **GET** /apps | Get Apps
[**remove_app_tag**](AppsApi.md#remove_app_tag) | **DELETE** /apps/{app-id}/tags/{tag-id} | Remove App Tag
[**remove_app_user**](AppsApi.md#remove_app_user) | **DELETE** /apps/{app-id}/users/{user-id} | Remove App User
[**update_app**](AppsApi.md#update_app) | **PUT** /apps/{app-id} | Update App


# **add_app_tag**
> add_app_tag(app_id, reference_resource)

Add App Tag

Add a Tag to an App

### Example


```python
import appsecapi
from appsecapi.models.reference_resource import ReferenceResource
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
    except Exception as e:
        print("Exception when calling AppsApi->add_app_tag: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  | 
 **reference_resource** | [**ReferenceResource**](ReferenceResource.md)|  | 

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

# **add_app_user**
> add_app_user(app_id, required_id_resource)

Add App User

Associate a user to an App

### Example


```python
import appsecapi
from appsecapi.models.required_id_resource import RequiredIdResource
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
    required_id_resource = appsecapi.RequiredIdResource() # RequiredIdResource | 

    try:
        # Add App User
        api_instance.add_app_user(app_id, required_id_resource)
    except Exception as e:
        print("Exception when calling AppsApi->add_app_user: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  | 
 **required_id_resource** | [**RequiredIdResource**](RequiredIdResource.md)|  | 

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

# **create_app**
> create_app(app)

Create App

Create a new App.<li>When using a user API key the associated user will be added to the App</li><li>When using an org API key no user will be added to the App</li>

### Example


```python
import appsecapi
from appsecapi.models.app import App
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
    app = appsecapi.App() # App | 

    try:
        # Create App
        api_instance.create_app(app)
    except Exception as e:
        print("Exception when calling AppsApi->create_app: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app** | [**App**](App.md)|  | 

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

# **delete_app**
> delete_app(app_id)

Delete App

Delete an existing App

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
    api_instance = appsecapi.AppsApi(api_client)
    app_id = 'app_id_example' # str | 

    try:
        # Delete App
        api_instance.delete_app(app_id)
    except Exception as e:
        print("Exception when calling AppsApi->delete_app: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  | 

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

# **get_app**
> EntityModelApp get_app(app_id)

Get App

Get an App

### Example


```python
import appsecapi
from appsecapi.models.entity_model_app import EntityModelApp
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

    try:
        # Get App
        api_response = api_instance.get_app(app_id)
        print("The response of AppsApi->get_app:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppsApi->get_app: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  | 

### Return type

[**EntityModelApp**](EntityModelApp.md)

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

# **get_app_tags**
> List[Tag] get_app_tags(app_id)

Get App Tags

Get all Tags applied to an App

### Example


```python
import appsecapi
from appsecapi.models.tag import Tag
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

    try:
        # Get App Tags
        api_response = api_instance.get_app_tags(app_id)
        print("The response of AppsApi->get_app_tags:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppsApi->get_app_tags: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  | 

### Return type

[**List[Tag]**](Tag.md)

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

# **get_app_users**
> List[IdResource] get_app_users(app_id)

Get App Users

Get users associated with an App

### Example


```python
import appsecapi
from appsecapi.models.id_resource import IdResource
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

    try:
        # Get App Users
        api_response = api_instance.get_app_users(app_id)
        print("The response of AppsApi->get_app_users:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppsApi->get_app_users: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  | 

### Return type

[**List[IdResource]**](IdResource.md)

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

# **get_apps**
> PageApp get_apps(index=index, size=size, sort=sort, page_token=page_token)

Get Apps

Get a page of Apps, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Apps is "name" (ascending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_app import PageApp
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
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Apps
        api_response = api_instance.get_apps(index=index, size=size, sort=sort, page_token=page_token)
        print("The response of AppsApi->get_apps:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppsApi->get_apps: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageApp**](PageApp.md)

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

# **remove_app_tag**
> remove_app_tag(app_id, tag_id)

Remove App Tag

Remove a Tag from an App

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
    api_instance = appsecapi.AppsApi(api_client)
    app_id = 'app_id_example' # str | 
    tag_id = 'tag_id_example' # str | 

    try:
        # Remove App Tag
        api_instance.remove_app_tag(app_id, tag_id)
    except Exception as e:
        print("Exception when calling AppsApi->remove_app_tag: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  | 
 **tag_id** | **str**|  | 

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

# **remove_app_user**
> remove_app_user(app_id, user_id)

Remove App User

Dissociate a user from an App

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
    api_instance = appsecapi.AppsApi(api_client)
    app_id = 'app_id_example' # str | 
    user_id = 'user_id_example' # str | 

    try:
        # Remove App User
        api_instance.remove_app_user(app_id, user_id)
    except Exception as e:
        print("Exception when calling AppsApi->remove_app_user: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  | 
 **user_id** | **str**|  | 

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

# **update_app**
> update_app(app_id, app)

Update App

Update an existing App

### Example


```python
import appsecapi
from appsecapi.models.app import App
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
    app = appsecapi.App() # App | 

    try:
        # Update App
        api_instance.update_app(app_id, app)
    except Exception as e:
        print("Exception when calling AppsApi->update_app: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_id** | **str**|  | 
 **app** | [**App**](App.md)|  | 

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

