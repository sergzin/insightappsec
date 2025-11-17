# AutoSequenceConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sequence_ignore_extension_list** | [**List[SequenceIgnoreExtension]**](SequenceIgnoreExtension.md) |  | [optional] 
**sequence_ignore_content_type_list** | [**List[SequenceIgnoreContentType]**](SequenceIgnoreContentType.md) |  | [optional] 

## Example

```python
from appsecapi.models.auto_sequence_config import AutoSequenceConfig

# TODO update the JSON string below
json = "{}"
# create an instance of AutoSequenceConfig from a JSON string
auto_sequence_config_instance = AutoSequenceConfig.from_json(json)
# print the JSON string representation of the object
print(AutoSequenceConfig.to_json())

# convert the object into a dict
auto_sequence_config_dict = auto_sequence_config_instance.to_dict()
# create an instance of AutoSequenceConfig from a dict
auto_sequence_config_from_dict = AutoSequenceConfig.from_dict(auto_sequence_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


