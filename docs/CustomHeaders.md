# CustomHeaders


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.custom_headers import CustomHeaders

# TODO update the JSON string below
json = "{}"
# create an instance of CustomHeaders from a JSON string
custom_headers_instance = CustomHeaders.from_json(json)
# print the JSON string representation of the object
print(CustomHeaders.to_json())

# convert the object into a dict
custom_headers_dict = custom_headers_instance.to_dict()
# create an instance of CustomHeaders from a dict
custom_headers_from_dict = CustomHeaders.from_dict(custom_headers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


