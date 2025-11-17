# PageReport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelReport]**](EntityModelReport.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_report import PageReport

# TODO update the JSON string below
json = "{}"
# create an instance of PageReport from a JSON string
page_report_instance = PageReport.from_json(json)
# print the JSON string representation of the object
print(PageReport.to_json())

# convert the object into a dict
page_report_dict = page_report_instance.to_dict()
# create an instance of PageReport from a dict
page_report_from_dict = PageReport.from_dict(page_report_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


