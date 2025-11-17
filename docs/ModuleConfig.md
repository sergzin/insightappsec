# ModuleConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the default attack module | [optional] [readonly] 
**name** | **str** | The name of the default attack module | [optional] 
**description** | **str** | The description of the default attack module | [optional] 
**types** | **List[str]** | The type of the default attack module | [optional] 
**max_findings** | **int** | The maximum findings of the default attack module | [optional] 
**severity** | **str** | The severity of the default attack module | [optional] 
**parameter_locations** | **List[str]** | The list of parameters locations for default attack module | [optional] 

## Example

```python
from appsecapi.models.module_config import ModuleConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ModuleConfig from a JSON string
module_config_instance = ModuleConfig.from_json(json)
# print the JSON string representation of the object
print(ModuleConfig.to_json())

# convert the object into a dict
module_config_dict = module_config_instance.to_dict()
# create an instance of ModuleConfig from a dict
module_config_from_dict = ModuleConfig.from_dict(module_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


