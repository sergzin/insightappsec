# MacroFile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**macro_file_name** | **str** |  | [optional] 
**java_script_engine** | **str** |  | [optional] 
**replay_speed** | **float** |  | [optional] 
**extra_delay_after_macro** | **int** |  | [optional] 
**attack_as_sequence** | **bool** |  | [optional] 
**sequence_config** | [**SequenceConfig**](SequenceConfig.md) |  | [optional] 

## Example

```python
from appsecapi.models.macro_file import MacroFile

# TODO update the JSON string below
json = "{}"
# create an instance of MacroFile from a JSON string
macro_file_instance = MacroFile.from_json(json)
# print the JSON string representation of the object
print(MacroFile.to_json())

# convert the object into a dict
macro_file_dict = macro_file_instance.to_dict()
# create an instance of MacroFile from a dict
macro_file_from_dict = MacroFile.from_dict(macro_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


