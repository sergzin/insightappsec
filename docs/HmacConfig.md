# HmacConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**hmac_header_generator_dll_filename** | **str** |  | [optional] 
**hmac_username** | **str** |  | [optional] 
**hmac_api_key** | **str** |  | [optional] 
**hmac_hash_algorithm** | **int** |  | [optional] 

## Example

```python
from appsecapi.models.hmac_config import HmacConfig

# TODO update the JSON string below
json = "{}"
# create an instance of HmacConfig from a JSON string
hmac_config_instance = HmacConfig.from_json(json)
# print the JSON string representation of the object
print(HmacConfig.to_json())

# convert the object into a dict
hmac_config_dict = hmac_config_instance.to_dict()
# create an instance of HmacConfig from a dict
hmac_config_from_dict = HmacConfig.from_dict(hmac_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


