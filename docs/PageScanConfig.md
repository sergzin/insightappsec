# PageScanConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[EntityModelScanConfig]**](EntityModelScanConfig.md) |  | [optional] 
**metadata** | [**PageMetadata**](PageMetadata.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.page_scan_config import PageScanConfig

# TODO update the JSON string below
json = "{}"
# create an instance of PageScanConfig from a JSON string
page_scan_config_instance = PageScanConfig.from_json(json)
# print the JSON string representation of the object
print(PageScanConfig.to_json())

# convert the object into a dict
page_scan_config_dict = page_scan_config_instance.to_dict()
# create an instance of PageScanConfig from a dict
page_scan_config_from_dict = PageScanConfig.from_dict(page_scan_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


