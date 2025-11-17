# ManualSequenceConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sequence_request_list** | [**List[SequenceRequest]**](SequenceRequest.md) |  | [optional] 

## Example

```python
from appsecapi.models.manual_sequence_config import ManualSequenceConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ManualSequenceConfig from a JSON string
manual_sequence_config_instance = ManualSequenceConfig.from_json(json)
# print the JSON string representation of the object
print(ManualSequenceConfig.to_json())

# convert the object into a dict
manual_sequence_config_dict = manual_sequence_config_instance.to_dict()
# create an instance of ManualSequenceConfig from a dict
manual_sequence_config_from_dict = ManualSequenceConfig.from_dict(manual_sequence_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


