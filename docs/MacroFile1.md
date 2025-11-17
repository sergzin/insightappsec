# MacroFile1


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**macro_file_name** | **str** |  | [optional] 
**java_script_engine** | **str** |  | [optional] 
**show_in_browser** | **bool** |  | [optional] 
**replay_speed** | **float** |  | [optional] 
**asap_mode** | **bool** |  | [optional] 
**asap_mode_min_delay** | **int** |  | [optional] 
**extra_delay_after_macro** | **int** |  | [optional] 
**attack_as_sequence** | **bool** |  | [optional] 
**sequence_config** | [**SequenceConfig**](SequenceConfig.md) |  | [optional] 
**web_driver_config** | [**WebDriverConfig**](WebDriverConfig.md) |  | [optional] 

## Example

```python
from appsecapi.models.macro_file1 import MacroFile1

# TODO update the JSON string below
json = "{}"
# create an instance of MacroFile1 from a JSON string
macro_file1_instance = MacroFile1.from_json(json)
# print the JSON string representation of the object
print(MacroFile1.to_json())

# convert the object into a dict
macro_file1_dict = macro_file1_instance.to_dict()
# create an instance of MacroFile1 from a dict
macro_file1_from_dict = MacroFile1.from_dict(macro_file1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


