# HttpAuthExt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**host_name** | **str** |  | [optional] 
**username** | **str** |  | [optional] 
**password** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.http_auth_ext import HttpAuthExt

# TODO update the JSON string below
json = "{}"
# create an instance of HttpAuthExt from a JSON string
http_auth_ext_instance = HttpAuthExt.from_json(json)
# print the JSON string representation of the object
print(HttpAuthExt.to_json())

# convert the object into a dict
http_auth_ext_dict = http_auth_ext_instance.to_dict()
# create an instance of HttpAuthExt from a dict
http_auth_ext_from_dict = HttpAuthExt.from_dict(http_auth_ext_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


