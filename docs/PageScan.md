# PageScan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelScan]**](EntityModelScan.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_scan import PageScan

# TODO update the JSON string below
json = "{}"
# create an instance of PageScan from a JSON string
page_scan_instance = PageScan.from_json(json)
# print the JSON string representation of the object
print(PageScan.to_json())

# convert the object into a dict
page_scan_dict = page_scan_instance.to_dict()
# create an instance of PageScan from a dict
page_scan_from_dict = PageScan.from_dict(page_scan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


