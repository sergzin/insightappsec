# SequenceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sequence_request_type** | **str** |  | [optional] 
**url** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.sequence_request import SequenceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SequenceRequest from a JSON string
sequence_request_instance = SequenceRequest.from_json(json)
# print the JSON string representation of the object
print(SequenceRequest.to_json())

# convert the object into a dict
sequence_request_dict = sequence_request_instance.to_dict()
# create an instance of SequenceRequest from a dict
sequence_request_from_dict = SequenceRequest.from_dict(sequence_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


