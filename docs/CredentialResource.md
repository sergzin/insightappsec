# CredentialResource


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_key** | **str** |  | 

## Example

```python
from appsecapi.models.credential_resource import CredentialResource

# TODO update the JSON string below
json = "{}"
# create an instance of CredentialResource from a JSON string
credential_resource_instance = CredentialResource.from_json(json)
# print the JSON string representation of the object
print(CredentialResource.to_json())

# convert the object into a dict
credential_resource_dict = credential_resource_instance.to_dict()
# create an instance of CredentialResource from a dict
credential_resource_from_dict = CredentialResource.from_dict(credential_resource_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


