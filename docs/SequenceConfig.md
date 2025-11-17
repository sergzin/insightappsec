# SequenceConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reset_session** | **bool** |  | [optional] 
**auto_sequence_config** | **bool** |  | [optional] 
**manual_sequence_config** | [**ManualSequenceConfig**](ManualSequenceConfig.md) |  | [optional] 

## Example

```python
from appsecapi.models.sequence_config import SequenceConfig

# TODO update the JSON string below
json = "{}"
# create an instance of SequenceConfig from a JSON string
sequence_config_instance = SequenceConfig.from_json(json)
# print the JSON string representation of the object
print(SequenceConfig.to_json())

# convert the object into a dict
sequence_config_dict = sequence_config_instance.to_dict()
# create an instance of SequenceConfig from a dict
sequence_config_from_dict = SequenceConfig.from_dict(sequence_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


