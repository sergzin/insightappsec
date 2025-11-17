# EntityModelScan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The ID of the Scan | [optional] [readonly] 
**app** | [**ReadOnlyIdResource**](ReadOnlyIdResource.md) |  | [optional] 
**scan_config** | [**ScanConfig**](ScanConfig.md) |  | 
**submitter** | [**ScanSubmitter**](ScanSubmitter.md) |  | [optional] 
**submit_time** | **str** | The time the Scan was submitted | [optional] [readonly] 
**completion_time** | **str** | The time the Scan was completed | [optional] [readonly] 
**status** | **str** | The status of the Scan | [optional] [readonly] 
**failure_reason** | **str** | The reason the Scan may have failed | [optional] [readonly] 
**validation** | [**ScanVerificationResource**](ScanVerificationResource.md) |  | [optional] 
**scan_type** | **str** | The type of Scan | [optional] 
**specialized_scan_parameters** | [**SpecializedScanParamsResource**](SpecializedScanParamsResource.md) |  | [optional] 
**links** | [**List[Link]**](Link.md) |  | [optional] 

## Example

```python
from appsecapi.models.entity_model_scan import EntityModelScan

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelScan from a JSON string
entity_model_scan_instance = EntityModelScan.from_json(json)
# print the JSON string representation of the object
print(EntityModelScan.to_json())

# convert the object into a dict
entity_model_scan_dict = entity_model_scan_instance.to_dict()
# create an instance of EntityModelScan from a dict
entity_model_scan_from_dict = EntityModelScan.from_dict(entity_model_scan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


