# WebServiceAuthConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** |  | [optional] 
**auth_wsdl** | **str** |  | [optional] 
**auth_web_method** | **str** |  | [optional] 
**get_auth_token_xpath** | **str** |  | [optional] 
**put_auth_token_xpath** | **str** |  | [optional] 
**extract_auth_token** | **bool** |  | [optional] 
**web_service_parameter_list** | [**List[WebServiceParameter]**](WebServiceParameter.md) |  | [optional] 

## Example

```python
from appsecapi.models.web_service_auth_config import WebServiceAuthConfig

# TODO update the JSON string below
json = "{}"
# create an instance of WebServiceAuthConfig from a JSON string
web_service_auth_config_instance = WebServiceAuthConfig.from_json(json)
# print the JSON string representation of the object
print(WebServiceAuthConfig.to_json())

# convert the object into a dict
web_service_auth_config_dict = web_service_auth_config_instance.to_dict()
# create an instance of WebServiceAuthConfig from a dict
web_service_auth_config_from_dict = WebServiceAuthConfig.from_dict(web_service_auth_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


