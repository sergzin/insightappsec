# ScanSubmitter

The submitter of the Scan

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The type of submitter | [optional] [readonly] 
**id** | **str** | The ID of the submitter | [optional] [readonly] 

## Example

```python
from appsecapi.models.scan_submitter import ScanSubmitter

# TODO update the JSON string below
json = "{}"
# create an instance of ScanSubmitter from a JSON string
scan_submitter_instance = ScanSubmitter.from_json(json)
# print the JSON string representation of the object
print(ScanSubmitter.to_json())

# convert the object into a dict
scan_submitter_dict = scan_submitter_instance.to_dict()
# create an instance of ScanSubmitter from a dict
scan_submitter_from_dict = ScanSubmitter.from_dict(scan_submitter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


