# SpecializedScanParamsResource

The Specialized Scan Parameters Resource used to start a validation scan with a subset of vulnerability ids. Should not be included if a Scan Verification Resource has been provided.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**scan_id** | **str** |  | [optional] 
**parent_scan_id** | **str** |  | 
**vulnerability_ids** | **List[str]** |  | [optional] 

## Example

```python
from appsecapi.models.specialized_scan_params_resource import SpecializedScanParamsResource

# TODO update the JSON string below
json = "{}"
# create an instance of SpecializedScanParamsResource from a JSON string
specialized_scan_params_resource_instance = SpecializedScanParamsResource.from_json(json)
# print the JSON string representation of the object
print(SpecializedScanParamsResource.to_json())

# convert the object into a dict
specialized_scan_params_resource_dict = specialized_scan_params_resource_instance.to_dict()
# create an instance of SpecializedScanParamsResource from a dict
specialized_scan_params_resource_from_dict = SpecializedScanParamsResource.from_dict(specialized_scan_params_resource_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


