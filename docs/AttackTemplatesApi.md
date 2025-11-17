# appsecapi.AttackTemplatesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_attack_module**](AttackTemplatesApi.md#create_attack_module) | **POST** /attack-templates/{attack-template-id}/modules | Create Attack Module
[**create_attack_template**](AttackTemplatesApi.md#create_attack_template) | **POST** /attack-templates | Create Attack Template
[**delete_attack_module**](AttackTemplatesApi.md#delete_attack_module) | **DELETE** /attack-templates/{attack-template-id}/modules/{attack-module-id} | Delete Attack Module
[**delete_attack_template**](AttackTemplatesApi.md#delete_attack_template) | **DELETE** /attack-templates/{attack-template-id} | Delete Attack Template
[**get_attack_modules**](AttackTemplatesApi.md#get_attack_modules) | **GET** /attack-templates/{attack-template-id}/modules | Get Attack Modules
[**get_attack_modules_configs**](AttackTemplatesApi.md#get_attack_modules_configs) | **GET** /attack-templates/module-configs | Get Attack Modules Configs
[**get_attack_template**](AttackTemplatesApi.md#get_attack_template) | **GET** /attack-templates/{attack-template-id} | Get Attack Template
[**get_attack_templates**](AttackTemplatesApi.md#get_attack_templates) | **GET** /attack-templates | Get Attack Templates
[**update_attack_module**](AttackTemplatesApi.md#update_attack_module) | **PUT** /attack-templates/{attack-template-id}/modules/{attack-module-id} | Update Attack Module
[**update_attack_template**](AttackTemplatesApi.md#update_attack_template) | **PUT** /attack-templates/{attack-template-id} | Update Attack Template


# **create_attack_module**
> create_attack_module(attack_template_id, attack_module)

Create Attack Module

Create a new Attack Module

### Example


```python
import appsecapi
from appsecapi.models.attack_module import AttackModule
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
    api_instance = appsecapi.AttackTemplatesApi(api_client)
    attack_template_id = 'attack_template_id_example' # str | 
    attack_module = appsecapi.AttackModule() # AttackModule | 

    try:
        # Create Attack Module
        api_instance.create_attack_module(attack_template_id, attack_module)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->create_attack_module: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attack_template_id** | **str**|  | 
 **attack_module** | [**AttackModule**](AttackModule.md)|  | 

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

# **create_attack_template**
> create_attack_template(attack_template)

Create Attack Template

Create a new Attack Template

### Example


```python
import appsecapi
from appsecapi.models.attack_template import AttackTemplate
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
    api_instance = appsecapi.AttackTemplatesApi(api_client)
    attack_template = appsecapi.AttackTemplate() # AttackTemplate | 

    try:
        # Create Attack Template
        api_instance.create_attack_template(attack_template)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->create_attack_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attack_template** | [**AttackTemplate**](AttackTemplate.md)|  | 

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

# **delete_attack_module**
> delete_attack_module(attack_template_id, attack_module_id)

Delete Attack Module

Delete an existing Attack Module associated with an Attack Template if is not flagged as system-defined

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
    api_instance = appsecapi.AttackTemplatesApi(api_client)
    attack_template_id = 'attack_template_id_example' # str | 
    attack_module_id = 'attack_module_id_example' # str | 

    try:
        # Delete Attack Module
        api_instance.delete_attack_module(attack_template_id, attack_module_id)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->delete_attack_module: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attack_template_id** | **str**|  | 
 **attack_module_id** | **str**|  | 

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

# **delete_attack_template**
> delete_attack_template(attack_template_id)

Delete Attack Template

Delete an existing Attack Template if is not flagged as system-defined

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
    api_instance = appsecapi.AttackTemplatesApi(api_client)
    attack_template_id = 'attack_template_id_example' # str | 

    try:
        # Delete Attack Template
        api_instance.delete_attack_template(attack_template_id)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->delete_attack_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attack_template_id** | **str**|  | 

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

# **get_attack_modules**
> List[AttackModule] get_attack_modules(attack_template_id)

Get Attack Modules

Get Attack Modules associated with an Attack Template

### Example


```python
import appsecapi
from appsecapi.models.attack_module import AttackModule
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
    api_instance = appsecapi.AttackTemplatesApi(api_client)
    attack_template_id = 'attack_template_id_example' # str | 

    try:
        # Get Attack Modules
        api_response = api_instance.get_attack_modules(attack_template_id)
        print("The response of AttackTemplatesApi->get_attack_modules:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->get_attack_modules: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attack_template_id** | **str**|  | 

### Return type

[**List[AttackModule]**](AttackModule.md)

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

# **get_attack_modules_configs**
> List[ModuleConfig] get_attack_modules_configs()

Get Attack Modules Configs

Get list of Attack Modules Default Configuration

### Example


```python
import appsecapi
from appsecapi.models.module_config import ModuleConfig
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
    api_instance = appsecapi.AttackTemplatesApi(api_client)

    try:
        # Get Attack Modules Configs
        api_response = api_instance.get_attack_modules_configs()
        print("The response of AttackTemplatesApi->get_attack_modules_configs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->get_attack_modules_configs: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[ModuleConfig]**](ModuleConfig.md)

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

# **get_attack_template**
> EntityModelAttackTemplate get_attack_template(attack_template_id)

Get Attack Template

Get an attack template

### Example


```python
import appsecapi
from appsecapi.models.entity_model_attack_template import EntityModelAttackTemplate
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
    api_instance = appsecapi.AttackTemplatesApi(api_client)
    attack_template_id = 'attack_template_id_example' # str | 

    try:
        # Get Attack Template
        api_response = api_instance.get_attack_template(attack_template_id)
        print("The response of AttackTemplatesApi->get_attack_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->get_attack_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attack_template_id** | **str**|  | 

### Return type

[**EntityModelAttackTemplate**](EntityModelAttackTemplate.md)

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

# **get_attack_templates**
> PageAttackTemplate get_attack_templates(index=index, size=size, sort=sort, page_token=page_token)

Get Attack Templates

Get a page of attack templates, based on supplied <a href="#pagination">pagination parameters</a>. <p>The default sort for Attack Templates is "name" (ascending); for a full list of sortable properties, refer to the Search Catalog detailed in the Search API.</p>

### Example


```python
import appsecapi
from appsecapi.models.page_attack_template import PageAttackTemplate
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
    api_instance = appsecapi.AttackTemplatesApi(api_client)
    index = 56 # int |  (optional)
    size = 56 # int |  (optional)
    sort = 'sort_example' # str |  (optional)
    page_token = 'page_token_example' # str |  (optional)

    try:
        # Get Attack Templates
        api_response = api_instance.get_attack_templates(index=index, size=size, sort=sort, page_token=page_token)
        print("The response of AttackTemplatesApi->get_attack_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->get_attack_templates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **index** | **int**|  | [optional] 
 **size** | **int**|  | [optional] 
 **sort** | **str**|  | [optional] 
 **page_token** | **str**|  | [optional] 

### Return type

[**PageAttackTemplate**](PageAttackTemplate.md)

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

# **update_attack_module**
> update_attack_module(attack_template_id, attack_module_id, attack_module)

Update Attack Module

Update an existing Attack Module associated with an Attack Template if is not flagged as system-defined

### Example


```python
import appsecapi
from appsecapi.models.attack_module import AttackModule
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
    api_instance = appsecapi.AttackTemplatesApi(api_client)
    attack_template_id = 'attack_template_id_example' # str | 
    attack_module_id = 'attack_module_id_example' # str | 
    attack_module = appsecapi.AttackModule() # AttackModule | 

    try:
        # Update Attack Module
        api_instance.update_attack_module(attack_template_id, attack_module_id, attack_module)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->update_attack_module: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attack_template_id** | **str**|  | 
 **attack_module_id** | **str**|  | 
 **attack_module** | [**AttackModule**](AttackModule.md)|  | 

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

# **update_attack_template**
> update_attack_template(attack_template_id, attack_template)

Update Attack Template

Update an existing Attack Template if is not flagged as system-defined

### Example


```python
import appsecapi
from appsecapi.models.attack_template import AttackTemplate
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
    api_instance = appsecapi.AttackTemplatesApi(api_client)
    attack_template_id = 'attack_template_id_example' # str | 
    attack_template = appsecapi.AttackTemplate() # AttackTemplate | 

    try:
        # Update Attack Template
        api_instance.update_attack_template(attack_template_id, attack_template)
    except Exception as e:
        print("Exception when calling AttackTemplatesApi->update_attack_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **attack_template_id** | **str**|  | 
 **attack_template** | [**AttackTemplate**](AttackTemplate.md)|  | 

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

