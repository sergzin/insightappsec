# OneTimePasswordConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**algorithm** | **str** |  | [optional] 
**counter** | **int** |  | [optional] 
**period** | **int** |  | [optional] 
**secret** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.one_time_password_config import OneTimePasswordConfig

# TODO update the JSON string below
json = "{}"
# create an instance of OneTimePasswordConfig from a JSON string
one_time_password_config_instance = OneTimePasswordConfig.from_json(json)
# print the JSON string representation of the object
print(OneTimePasswordConfig.to_json())

# convert the object into a dict
one_time_password_config_dict = one_time_password_config_instance.to_dict()
# create an instance of OneTimePasswordConfig from a dict
one_time_password_config_from_dict = OneTimePasswordConfig.from_dict(one_time_password_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


