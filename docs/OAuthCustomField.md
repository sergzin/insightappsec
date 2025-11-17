# OAuthCustomField


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**value** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.o_auth_custom_field import OAuthCustomField

# TODO update the JSON string below
json = "{}"
# create an instance of OAuthCustomField from a JSON string
o_auth_custom_field_instance = OAuthCustomField.from_json(json)
# print the JSON string representation of the object
print(OAuthCustomField.to_json())

# convert the object into a dict
o_auth_custom_field_dict = o_auth_custom_field_instance.to_dict()
# create an instance of OAuthCustomField from a dict
o_auth_custom_field_from_dict = OAuthCustomField.from_dict(o_auth_custom_field_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


