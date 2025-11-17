# FrameworkConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**default_config_version** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**head** | **bool** |  | [optional] 
**detection_regex** | **str** |  | [optional] 
**healthcheck_string** | **str** |  | [optional] 
**file_name** | **str** |  | [optional] 
**get_all_events_script** | **str** |  | [optional] 
**get_all_events_delay** | **int** |  | [optional] 
**get_version_string_script** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.framework_config import FrameworkConfig

# TODO update the JSON string below
json = "{}"
# create an instance of FrameworkConfig from a JSON string
framework_config_instance = FrameworkConfig.from_json(json)
# print the JSON string representation of the object
print(FrameworkConfig.to_json())

# convert the object into a dict
framework_config_dict = framework_config_instance.to_dict()
# create an instance of FrameworkConfig from a dict
framework_config_from_dict = FrameworkConfig.from_dict(framework_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


