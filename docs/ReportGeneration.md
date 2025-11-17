# ReportGeneration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the Report | 
**type** | **str** | The type of the Report | 
**format** | **str** | The format of the Report | 
**scan** | [**Scan**](Scan.md) |  | [optional] 
**app** | [**App**](App.md) |  | [optional] 
**start** | **str** | The start date range scope for the Report yyyy-mm-dd | [optional] 
**end** | **str** | The end date range scope for the Report yyyy-mm-dd | [optional] 
**month** | **str** | The month date range scope for the Report yyyy-mm | [optional] 
**filter** | **str** | Search-format filter relevant to the Report Type that narrows its scope | [optional] 

## Example

```python
from appsecapi.models.report_generation import ReportGeneration

# TODO update the JSON string below
json = "{}"
# create an instance of ReportGeneration from a JSON string
report_generation_instance = ReportGeneration.from_json(json)
# print the JSON string representation of the object
print(ReportGeneration.to_json())

# convert the object into a dict
report_generation_dict = report_generation_instance.to_dict()
# create an instance of ReportGeneration from a dict
report_generation_from_dict = ReportGeneration.from_dict(report_generation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


