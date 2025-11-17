# WebServiceConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**username** | **str** |  | [optional] 
**password** | **str** |  | [optional] 
**content_type** | **str** |  | [optional] 
**wsdl_regex** | **str** |  | [optional] 
**auto_discover_wsdl** | **bool** |  | [optional] 
**web_services_enhancements** | **bool** |  | [optional] 
**password_option** | **str** |  | [optional] 
**swagger_host_name** | **str** |  | [optional] 
**swagger_parse_fail** | **bool** |  | [optional] 
**use_swagger_v1** | **bool** |  | [optional] 
**save_swagger_files** | **bool** |  | [optional] 
**swagger_warning_level** | **str** |  | [optional] 
**wsdl_list** | [**List[Wsdl]**](Wsdl.md) |  | [optional] 
**swagger_file_list** | [**List[SwaggerFile]**](SwaggerFile.md) |  | [optional] 
**graph_ql_config_object_list** | [**List[GraphQlConfigObject]**](GraphQlConfigObject.md) |  | [optional] 

## Example

```python
from appsecapi.models.web_service_config import WebServiceConfig

# TODO update the JSON string below
json = "{}"
# create an instance of WebServiceConfig from a JSON string
web_service_config_instance = WebServiceConfig.from_json(json)
# print the JSON string representation of the object
print(WebServiceConfig.to_json())

# convert the object into a dict
web_service_config_dict = web_service_config_instance.to_dict()
# create an instance of WebServiceConfig from a dict
web_service_config_from_dict = WebServiceConfig.from_dict(web_service_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


