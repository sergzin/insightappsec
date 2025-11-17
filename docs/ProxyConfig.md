# ProxyConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**http_host** | **str** |  | [optional] 
**http_port** | **int** |  | [optional] 
**https_host** | **str** |  | [optional] 
**https_port** | **int** |  | [optional] 
**pac_file** | **str** |  | [optional] 
**username** | **str** |  | [optional] 
**password** | **str** |  | [optional] 
**proxy_exclusions_list** | [**List[ProxyExclusions]**](ProxyExclusions.md) |  | [optional] 

## Example

```python
from appsecapi.models.proxy_config import ProxyConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ProxyConfig from a JSON string
proxy_config_instance = ProxyConfig.from_json(json)
# print the JSON string representation of the object
print(ProxyConfig.to_json())

# convert the object into a dict
proxy_config_dict = proxy_config_instance.to_dict()
# create an instance of ProxyConfig from a dict
proxy_config_from_dict = ProxyConfig.from_dict(proxy_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


