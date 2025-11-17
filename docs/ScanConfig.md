# ScanConfig

The Scan Config used when the Scan was submitted, must be associated with the App specified for this Scan

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.scan_config import ScanConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ScanConfig from a JSON string
scan_config_instance = ScanConfig.from_json(json)
# print the JSON string representation of the object
print(ScanConfig.to_json())

# convert the object into a dict
scan_config_dict = scan_config_instance.to_dict()
# create an instance of ScanConfig from a dict
scan_config_from_dict = ScanConfig.from_dict(scan_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


