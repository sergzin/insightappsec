# WebServiceParameter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | [optional] 
**getx_path** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.web_service_parameter import WebServiceParameter

# TODO update the JSON string below
json = "{}"
# create an instance of WebServiceParameter from a JSON string
web_service_parameter_instance = WebServiceParameter.from_json(json)
# print the JSON string representation of the object
print(WebServiceParameter.to_json())

# convert the object into a dict
web_service_parameter_dict = web_service_parameter_instance.to_dict()
# create an instance of WebServiceParameter from a dict
web_service_parameter_from_dict = WebServiceParameter.from_dict(web_service_parameter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


