# Report


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** | The name of the Report | [optional] [readonly] 
**type** | **str** | The type of the Report | [optional] [readonly] 
**format** | **str** | The format of the Report | [optional] [readonly] 
**owner** | [**ReadOnlyIdResource**](ReadOnlyIdResource.md) |  | [optional] 
**generated_date** | **datetime** | The time the Report was generated | [optional] [readonly] 
**app** | [**ReferenceResource**](ReferenceResource.md) |  | [optional] 
**status** | **str** | The status of the Report | [optional] [readonly] 

## Example

```python
from appsecapi.models.report import Report

# TODO update the JSON string below
json = "{}"
# create an instance of Report from a JSON string
report_instance = Report.from_json(json)
# print the JSON string representation of the object
print(Report.to_json())

# convert the object into a dict
report_dict = report_instance.to_dict()
# create an instance of Report from a dict
report_from_dict = Report.from_dict(report_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


