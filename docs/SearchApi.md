# appsecapi.SearchApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**perform_search**](SearchApi.md#perform_search) | **POST** /search | Perform Search


# **perform_search**
> PageObject perform_search(search_request, limit_data=limit_data, index=index, size=size, sort=sort, page_token=page_token)

Perform Search

Perform a Search for a set of resources, returning a page, based on supplied <a href="#pagination">pagination parameters</a>

### Example


```python
import appsecapi
from appsecapi.models.page_object import PageObject
from appsecapi.models.search_request import SearchRequest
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
    api_instance = appsecapi.SearchApi(api_client)
    search_request = appsecapi.SearchRequest() # SearchRequest | 
    limit_data = True # bool |  (optional)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Perform Search
        api_response = api_instance.perform_search(search_request, limit_data=limit_data, index=index, size=size, sort=sort, page_token=page_token)
        print("The response of SearchApi->perform_search:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SearchApi->perform_search: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_request** | [**SearchRequest**](SearchRequest.md)|  | 
 **limit_data** | **bool**|  | [optional] 
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageObject**](PageObject.md)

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

