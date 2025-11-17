# appsecapi.TagsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_tag**](TagsApi.md#create_tag) | **POST** /tags | Create Tag
[**delete_tag**](TagsApi.md#delete_tag) | **DELETE** /tags/{tag-id} | Delete Tag
[**get_tag**](TagsApi.md#get_tag) | **GET** /tags/{tag-id} | Get Tag
[**get_tags**](TagsApi.md#get_tags) | **GET** /tags | Get Tags
[**update_tag**](TagsApi.md#update_tag) | **PUT** /tags/{tag-id} | Update Tag


# **create_tag**
> create_tag(tag)

Create Tag

Create a new Tag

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
    api_instance = appsecapi.TagsApi(api_client)
    tag = appsecapi.Tag() # Tag | 

    try:
        # Create Tag
        api_instance.create_tag(tag)
    except Exception as e:
        print("Exception when calling TagsApi->create_tag: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tag** | [**Tag**](Tag.md)|  | 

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

# **delete_tag**
> delete_tag(tag_id, cascade=cascade)

Delete Tag

Delete an existing Tag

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
    api_instance = appsecapi.TagsApi(api_client)
    tag_id = 'tag_id_example' # str | 
    cascade = False # bool |  (optional) (default to False)

    try:
        # Delete Tag
        api_instance.delete_tag(tag_id, cascade=cascade)
    except Exception as e:
        print("Exception when calling TagsApi->delete_tag: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tag_id** | **str**|  | 
 **cascade** | **bool**|  | [optional] [default to False]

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

# **get_tag**
> EntityModelTag get_tag(tag_id)

Get Tag

Get a Tag

### Example


```python
import appsecapi
from appsecapi.models.entity_model_tag import EntityModelTag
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
    api_instance = appsecapi.TagsApi(api_client)
    tag_id = 'tag_id_example' # str | 

    try:
        # Get Tag
        api_response = api_instance.get_tag(tag_id)
        print("The response of TagsApi->get_tag:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TagsApi->get_tag: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tag_id** | **str**|  | 

### Return type

[**EntityModelTag**](EntityModelTag.md)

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

# **get_tags**
> PageTag get_tags(root=root, index=index, size=size, sort=sort, page_token=page_token)

Get Tags

Get a page of Tags, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Tags is "name" (ascending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_tag import PageTag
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
    api_instance = appsecapi.TagsApi(api_client)
    root = False # bool |  (optional) (default to False)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Tags
        api_response = api_instance.get_tags(root=root, index=index, size=size, sort=sort, page_token=page_token)
        print("The response of TagsApi->get_tags:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TagsApi->get_tags: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **root** | **bool**|  | [optional] [default to False]
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageTag**](PageTag.md)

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

# **update_tag**
> update_tag(tag_id, tag)

Update Tag

Update an existing Tag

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
    api_instance = appsecapi.TagsApi(api_client)
    tag_id = 'tag_id_example' # str | 
    tag = appsecapi.Tag() # Tag | 

    try:
        # Update Tag
        api_instance.update_tag(tag_id, tag)
    except Exception as e:
        print("Exception when calling TagsApi->update_tag: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tag_id** | **str**|  | 
 **tag** | [**Tag**](Tag.md)|  | 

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

