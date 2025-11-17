# TrafficHeader


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.traffic_header import TrafficHeader

# TODO update the JSON string below
json = "{}"
# create an instance of TrafficHeader from a JSON string
traffic_header_instance = TrafficHeader.from_json(json)
# print the JSON string representation of the object
print(TrafficHeader.to_json())

# convert the object into a dict
traffic_header_dict = traffic_header_instance.to_dict()
# create an instance of TrafficHeader from a dict
traffic_header_from_dict = TrafficHeader.from_dict(traffic_header_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


