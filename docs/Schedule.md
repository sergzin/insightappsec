# Schedule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Schedule | [optional] [readonly] 
**name** | **str** | The name of the Schedule | 
**enabled** | **bool** | The enabled property of the Schedule | 
**scan_config** | [**RequiredIdResource**](RequiredIdResource.md) |  | 
**first_start** | **datetime** | The first start date and time of the Schedule | 
**last_start** | **datetime** | The last start date and time of the Schedule | [optional] 
**frequency** | [**Frequency**](Frequency.md) |  | [optional] 
**rrule** | **str** | The rrule describes how (and if) the schedule should repeat. Should not be included if a frequency has been provided. | [optional] 

## Example

```python
from appsecapi.models.schedule import Schedule

# TODO update the JSON string below
json = "{}"
# create an instance of Schedule from a JSON string
schedule_instance = Schedule.from_json(json)
# print the JSON string representation of the object
print(Schedule.to_json())

# convert the object into a dict
schedule_dict = schedule_instance.to_dict()
# create an instance of Schedule from a dict
schedule_from_dict = Schedule.from_dict(schedule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


