# OneTimeTokenConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_detect_csrf** | **bool** |  | [optional] 
**max_token_lifetime** | **datetime** |  | [optional] 
**expiration_regex** | **str** |  | [optional] 
**token_name_regex** | **str** |  | [optional] 
**token_value_regex** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.one_time_token_config import OneTimeTokenConfig

# TODO update the JSON string below
json = "{}"
# create an instance of OneTimeTokenConfig from a JSON string
one_time_token_config_instance = OneTimeTokenConfig.from_json(json)
# print the JSON string representation of the object
print(OneTimeTokenConfig.to_json())

# convert the object into a dict
one_time_token_config_dict = one_time_token_config_instance.to_dict()
# create an instance of OneTimeTokenConfig from a dict
one_time_token_config_from_dict = OneTimeTokenConfig.from_dict(one_time_token_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


