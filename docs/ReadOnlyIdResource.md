# ReadOnlyIdResource

The ID of the module

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] [readonly] 

## Example

```python
from appsecapi.models.read_only_id_resource import ReadOnlyIdResource

# TODO update the JSON string below
json = "{}"
# create an instance of ReadOnlyIdResource from a JSON string
read_only_id_resource_instance = ReadOnlyIdResource.from_json(json)
# print the JSON string representation of the object
print(ReadOnlyIdResource.to_json())

# convert the object into a dict
read_only_id_resource_dict = read_only_id_resource_instance.to_dict()
# create an instance of ReadOnlyIdResource from a dict
read_only_id_resource_from_dict = ReadOnlyIdResource.from_dict(read_only_id_resource_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


