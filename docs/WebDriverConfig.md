# WebDriverConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chrome_driver_port** | **int** |  | [optional] 
**chrome_debug_port** | **int** |  | [optional] 

## Example

```python
from appsecapi.models.web_driver_config import WebDriverConfig

# TODO update the JSON string below
json = "{}"
# create an instance of WebDriverConfig from a JSON string
web_driver_config_instance = WebDriverConfig.from_json(json)
# print the JSON string representation of the object
print(WebDriverConfig.to_json())

# convert the object into a dict
web_driver_config_dict = web_driver_config_instance.to_dict()
# create an instance of WebDriverConfig from a dict
web_driver_config_from_dict = WebDriverConfig.from_dict(web_driver_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


