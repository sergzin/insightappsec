# EntityModelReport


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
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_report import EntityModelReport

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelReport from a JSON string
entity_model_report_instance = EntityModelReport.from_json(json)
# print the JSON string representation of the object
print(EntityModelReport.to_json())

# convert the object into a dict
entity_model_report_dict = entity_model_report_instance.to_dict()
# create an instance of EntityModelReport from a dict
entity_model_report_from_dict = EntityModelReport.from_dict(entity_model_report_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


