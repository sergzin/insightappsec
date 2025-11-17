# appsecapi.VulnerabilitiesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_attack**](VulnerabilitiesApi.md#get_attack) | **GET** /modules/{module-id}/attacks/{attack-id} | Get Attack
[**get_attack_documentation**](VulnerabilitiesApi.md#get_attack_documentation) | **GET** /modules/{module-id}/attacks/{attack-id}/documentation | Get Attack Documentation
[**get_module**](VulnerabilitiesApi.md#get_module) | **GET** /modules/{module-id} | Get Module
[**get_modules**](VulnerabilitiesApi.md#get_modules) | **GET** /modules | Get Modules
[**get_vulnerabilities**](VulnerabilitiesApi.md#get_vulnerabilities) | **GET** /vulnerabilities | Get Vulnerabilities
[**get_vulnerability**](VulnerabilitiesApi.md#get_vulnerability) | **GET** /vulnerabilities/{vuln-id} | Get Vulnerability
[**get_vulnerability_discoveries**](VulnerabilitiesApi.md#get_vulnerability_discoveries) | **GET** /vulnerabilities/{vuln-id}/discoveries | Get Vulnerability Discoveries
[**get_vulnerability_discovery**](VulnerabilitiesApi.md#get_vulnerability_discovery) | **GET** /vulnerabilities/{vuln-id}/discoveries/{vuln-discovery-id} | Get Vulnerability Discovery
[**update_vulnerability**](VulnerabilitiesApi.md#update_vulnerability) | **PUT** /vulnerabilities/{vuln-id} | Update Vulnerability


# **get_attack**
> AttackMetadata get_attack(module_id, attack_id)

Get Attack

Get the metadata of an attack

### Example


```python
import appsecapi
from appsecapi.models.attack_metadata import AttackMetadata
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
    api_instance = appsecapi.VulnerabilitiesApi(api_client)
    module_id = 'module_id_example' # str | 
    attack_id = 'attack_id_example' # str | 

    try:
        # Get Attack
        api_response = api_instance.get_attack(module_id, attack_id)
        print("The response of VulnerabilitiesApi->get_attack:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VulnerabilitiesApi->get_attack: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **module_id** | **str**|  | 
 **attack_id** | **str**|  | 

### Return type

[**AttackMetadata**](AttackMetadata.md)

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

# **get_attack_documentation**
> AttackDocumentation get_attack_documentation(module_id, attack_id)

Get Attack Documentation

Get the documentation of an attack

### Example


```python
import appsecapi
from appsecapi.models.attack_documentation import AttackDocumentation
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
    api_instance = appsecapi.VulnerabilitiesApi(api_client)
    module_id = 'module_id_example' # str | 
    attack_id = 'attack_id_example' # str | 

    try:
        # Get Attack Documentation
        api_response = api_instance.get_attack_documentation(module_id, attack_id)
        print("The response of VulnerabilitiesApi->get_attack_documentation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VulnerabilitiesApi->get_attack_documentation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **module_id** | **str**|  | 
 **attack_id** | **str**|  | 

### Return type

[**AttackDocumentation**](AttackDocumentation.md)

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

# **get_module**
> ModuleMetadata get_module(module_id)

Get Module

Get the metadata of a module

### Example


```python
import appsecapi
from appsecapi.models.module_metadata import ModuleMetadata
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
    api_instance = appsecapi.VulnerabilitiesApi(api_client)
    module_id = 'module_id_example' # str | 

    try:
        # Get Module
        api_response = api_instance.get_module(module_id)
        print("The response of VulnerabilitiesApi->get_module:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VulnerabilitiesApi->get_module: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **module_id** | **str**|  | 

### Return type

[**ModuleMetadata**](ModuleMetadata.md)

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

# **get_modules**
> List[ModuleMetadata] get_modules()

Get Modules

Get the metadata of all modules

### Example


```python
import appsecapi
from appsecapi.models.module_metadata import ModuleMetadata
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
    api_instance = appsecapi.VulnerabilitiesApi(api_client)

    try:
        # Get Modules
        api_response = api_instance.get_modules()
        print("The response of VulnerabilitiesApi->get_modules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VulnerabilitiesApi->get_modules: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[ModuleMetadata]**](ModuleMetadata.md)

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

# **get_vulnerabilities**
> PageVulnerability get_vulnerabilities(index=index, size=size, sort=sort, page_token=page_token)

Get Vulnerabilities

Get a page of Vulnerabilities, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Vulnerabilities is "severity" (descending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_vulnerability import PageVulnerability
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
    api_instance = appsecapi.VulnerabilitiesApi(api_client)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Vulnerabilities
        api_response = api_instance.get_vulnerabilities(index=index, size=size, sort=sort, page_token=page_token)
        print("The response of VulnerabilitiesApi->get_vulnerabilities:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VulnerabilitiesApi->get_vulnerabilities: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageVulnerability**](PageVulnerability.md)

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

# **get_vulnerability**
> EntityModelVulnerability get_vulnerability(vuln_id)

Get Vulnerability

Get a Vulnerability

### Example


```python
import appsecapi
from appsecapi.models.entity_model_vulnerability import EntityModelVulnerability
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
    api_instance = appsecapi.VulnerabilitiesApi(api_client)
    vuln_id = 'vuln_id_example' # str | 

    try:
        # Get Vulnerability
        api_response = api_instance.get_vulnerability(vuln_id)
        print("The response of VulnerabilitiesApi->get_vulnerability:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VulnerabilitiesApi->get_vulnerability: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **vuln_id** | **str**|  | 

### Return type

[**EntityModelVulnerability**](EntityModelVulnerability.md)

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

# **get_vulnerability_discoveries**
> PageVulnerabilityDiscovery get_vulnerability_discoveries(vuln_id, index=index, size=size, sort=sort, page_token=page_token)

Get Vulnerability Discoveries

Get a page of Vulnerability Discoveries, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Vulnerability Discoveries is "discovered" (descending) </p>

### Example


```python
import appsecapi
from appsecapi.models.page_vulnerability_discovery import PageVulnerabilityDiscovery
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
    api_instance = appsecapi.VulnerabilitiesApi(api_client)
    vuln_id = 'vuln_id_example' # str | 
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Vulnerability Discoveries
        api_response = api_instance.get_vulnerability_discoveries(vuln_id, index=index, size=size, sort=sort, page_token=page_token)
        print("The response of VulnerabilitiesApi->get_vulnerability_discoveries:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VulnerabilitiesApi->get_vulnerability_discoveries: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **vuln_id** | **str**|  | 
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageVulnerabilityDiscovery**](PageVulnerabilityDiscovery.md)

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

# **get_vulnerability_discovery**
> EntityModelVulnerabilityDiscovery get_vulnerability_discovery(vuln_id, vuln_discovery_id)

Get Vulnerability Discovery

Get a Vulnerability Discovery

### Example


```python
import appsecapi
from appsecapi.models.entity_model_vulnerability_discovery import EntityModelVulnerabilityDiscovery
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
    api_instance = appsecapi.VulnerabilitiesApi(api_client)
    vuln_id = 'vuln_id_example' # str | 
    vuln_discovery_id = 'vuln_discovery_id_example' # str | 

    try:
        # Get Vulnerability Discovery
        api_response = api_instance.get_vulnerability_discovery(vuln_id, vuln_discovery_id)
        print("The response of VulnerabilitiesApi->get_vulnerability_discovery:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VulnerabilitiesApi->get_vulnerability_discovery: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **vuln_id** | **str**|  | 
 **vuln_discovery_id** | **str**|  | 

### Return type

[**EntityModelVulnerabilityDiscovery**](EntityModelVulnerabilityDiscovery.md)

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

# **update_vulnerability**
> update_vulnerability(vuln_id, vulnerability)

Update Vulnerability

Update a Vulnerability

### Example


```python
import appsecapi
from appsecapi.models.vulnerability import Vulnerability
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
    api_instance = appsecapi.VulnerabilitiesApi(api_client)
    vuln_id = 'vuln_id_example' # str | 
    vulnerability = appsecapi.Vulnerability() # Vulnerability | 

    try:
        # Update Vulnerability
        api_instance.update_vulnerability(vuln_id, vulnerability)
    except Exception as e:
        print("Exception when calling VulnerabilitiesApi->update_vulnerability: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **vuln_id** | **str**|  | 
 **vulnerability** | [**Vulnerability**](Vulnerability.md)|  | 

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

