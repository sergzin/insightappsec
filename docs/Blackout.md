# Blackout


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Blackout | [optional] [readonly] 
**name** | **str** | The name of the Blackout | 
**scope** | **str** | The scope of the Blackout | [optional] [readonly] 
**enabled** | **bool** | The enabled property of the Blackout | 
**active** | **bool** | The current active status of the Blackout | [optional] [readonly] 
**app** | [**ReferenceResource**](ReferenceResource.md) |  | [optional] 
**first_start** | **datetime** | The first start date and time of the Blackout | 
**first_end** | **datetime** | The first end date and time of the Blackout | 
**last_start** | **datetime** | The last start date and time of the Blackout | [optional] 
**frequency** | [**Frequency**](Frequency.md) |  | [optional] 
**rrule** | **str** | The rrule describes how (and if) the blackout should repeat. Should not be included if a frequency has been provided. | [optional] 

## Example

```python
from appsecapi.models.blackout import Blackout

# TODO update the JSON string below
json = "{}"
# create an instance of Blackout from a JSON string
blackout_instance = Blackout.from_json(json)
# print the JSON string representation of the object
print(Blackout.to_json())

# convert the object into a dict
blackout_dict = blackout_instance.to_dict()
# create an instance of Blackout from a dict
blackout_from_dict = Blackout.from_dict(blackout_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


