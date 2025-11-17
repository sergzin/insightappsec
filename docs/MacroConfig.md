# MacroConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sequential_macro_playback** | **bool** |  | [optional] 
**macro_file_list** | [**List[MacroFile]**](MacroFile.md) |  | [optional] 

## Example

```python
from appsecapi.models.macro_config import MacroConfig

# TODO update the JSON string below
json = "{}"
# create an instance of MacroConfig from a JSON string
macro_config_instance = MacroConfig.from_json(json)
# print the JSON string representation of the object
print(MacroConfig.to_json())

# convert the object into a dict
macro_config_dict = macro_config_instance.to_dict()
# create an instance of MacroConfig from a dict
macro_config_from_dict = MacroConfig.from_dict(macro_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


