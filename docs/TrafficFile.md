# TrafficFile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**traffic_file_name** | **str** |  | [optional] 
**traffic_file_password** | **str** |  | [optional] 
**attack_as_sequence** | **bool** |  | [optional] 
**begin_attack_request** | **int** |  | [optional] 
**end_attack_request** | **int** |  | [optional] 

## Example

```python
from appsecapi.models.traffic_file import TrafficFile

# TODO update the JSON string below
json = "{}"
# create an instance of TrafficFile from a JSON string
traffic_file_instance = TrafficFile.from_json(json)
# print the JSON string representation of the object
print(TrafficFile.to_json())

# convert the object into a dict
traffic_file_dict = traffic_file_instance.to_dict()
# create an instance of TrafficFile from a dict
traffic_file_from_dict = TrafficFile.from_dict(traffic_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


