# VarianceFilterRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**variance_ids** | **List[str]** |  | [optional] 
**scan_id** | **str** |  | [optional] 
**vuln_uuids** | **List[str]** |  | [optional] 
**vuln_ids** | **List[str]** |  | [optional] 

## Example

```python
from appsecapi.models.variance_filter_request import VarianceFilterRequest

# TODO update the JSON string below
json = "{}"
# create an instance of VarianceFilterRequest from a JSON string
variance_filter_request_instance = VarianceFilterRequest.from_json(json)
# print the JSON string representation of the object
print(VarianceFilterRequest.to_json())

# convert the object into a dict
variance_filter_request_dict = variance_filter_request_instance.to_dict()
# create an instance of VarianceFilterRequest from a dict
variance_filter_request_from_dict = VarianceFilterRequest.from_dict(variance_filter_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


