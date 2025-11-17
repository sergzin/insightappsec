# appsecapi.VariancesDocumentationApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_documentation_by_variance**](VariancesDocumentationApi.md#get_documentation_by_variance) | **GET** /vulnerabilities/{vuln-id}/variances/{variance-id}/documentation | Get Vulnerability Variance Documentation
[**get_documentation_by_variances**](VariancesDocumentationApi.md#get_documentation_by_variances) | **POST** /vulnerabilities/variances/documentation | Get Vulnerability Variances Documentation


# **get_documentation_by_variance**
> VarianceDocumentation get_documentation_by_variance(vuln_id, variance_id)

Get Vulnerability Variance Documentation

Get full description about a specific vulnerability according to CWE (Common Weakness Enumeration) / CVE (Common Vulnerability Enumeration) and provide recommendations to fix it.

### Example


```python
import appsecapi
from appsecapi.models.variance_documentation import VarianceDocumentation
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
    api_instance = appsecapi.VariancesDocumentationApi(api_client)
    vuln_id = 'vuln_id_example' # str | 
    variance_id = 'variance_id_example' # str | 

    try:
        # Get Vulnerability Variance Documentation
        api_response = api_instance.get_documentation_by_variance(vuln_id, variance_id)
        print("The response of VariancesDocumentationApi->get_documentation_by_variance:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VariancesDocumentationApi->get_documentation_by_variance: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **vuln_id** | **str**|  | 
 **variance_id** | **str**|  | 

### Return type

[**VarianceDocumentation**](VarianceDocumentation.md)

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

# **get_documentation_by_variances**
> Dict[str, VarianceDocumentation] get_documentation_by_variances(variance_filter_request)

Get Vulnerability Variances Documentation

Get full description  for all vulnerabilities according to CWE (Common Weakness Enumeration) / CVE (Common Vulnerability Enumeration) and provide recommendations to fix them.

### Example


```python
import appsecapi
from appsecapi.models.variance_documentation import VarianceDocumentation
from appsecapi.models.variance_filter_request import VarianceFilterRequest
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
    api_instance = appsecapi.VariancesDocumentationApi(api_client)
    variance_filter_request = appsecapi.VarianceFilterRequest() # VarianceFilterRequest | 

    try:
        # Get Vulnerability Variances Documentation
        api_response = api_instance.get_documentation_by_variances(variance_filter_request)
        print("The response of VariancesDocumentationApi->get_documentation_by_variances:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VariancesDocumentationApi->get_documentation_by_variances: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **variance_filter_request** | [**VarianceFilterRequest**](VarianceFilterRequest.md)|  | 

### Return type

[**Dict[str, VarianceDocumentation]**](VarianceDocumentation.md)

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

