# ScanVerificationResource

The Validation resource. Should not be included if a Specialized Scan Parameters Resource has been provided.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**parent_scan_id** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.scan_verification_resource import ScanVerificationResource

# TODO update the JSON string below
json = "{}"
# create an instance of ScanVerificationResource from a JSON string
scan_verification_resource_instance = ScanVerificationResource.from_json(json)
# print the JSON string representation of the object
print(ScanVerificationResource.to_json())

# convert the object into a dict
scan_verification_resource_dict = scan_verification_resource_instance.to_dict()
# create an instance of ScanVerificationResource from a dict
scan_verification_resource_from_dict = ScanVerificationResource.from_dict(scan_verification_resource_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


