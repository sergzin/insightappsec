# StringReferenceResource

The ID of the attack

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.string_reference_resource import StringReferenceResource

# TODO update the JSON string below
json = "{}"
# create an instance of StringReferenceResource from a JSON string
string_reference_resource_instance = StringReferenceResource.from_json(json)
# print the JSON string representation of the object
print(StringReferenceResource.to_json())

# convert the object into a dict
string_reference_resource_dict = string_reference_resource_instance.to_dict()
# create an instance of StringReferenceResource from a dict
string_reference_resource_from_dict = StringReferenceResource.from_dict(string_reference_resource_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


