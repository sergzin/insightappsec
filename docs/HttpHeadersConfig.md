# HttpHeadersConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**http_protocol** | **str** |  | [optional] 
**accept** | **str** |  | [optional] 
**accept_charset** | **str** |  | [optional] 
**accept_encoding** | **str** |  | [optional] 
**accept_language** | **str** |  | [optional] 
**cookie** | **str** |  | [optional] 
**user_agent** | **str** |  | [optional] 
**overwrite_with_default_headers** | **bool** |  | [optional] 
**do_not_attack_user_agent** | **bool** |  | [optional] 
**custom_headers_list** | [**List[CustomHeaders]**](CustomHeaders.md) |  | [optional] 
**traffic_header_list** | [**List[TrafficHeader]**](TrafficHeader.md) |  | [optional] 

## Example

```python
from appsecapi.models.http_headers_config import HttpHeadersConfig

# TODO update the JSON string below
json = "{}"
# create an instance of HttpHeadersConfig from a JSON string
http_headers_config_instance = HttpHeadersConfig.from_json(json)
# print the JSON string representation of the object
print(HttpHeadersConfig.to_json())

# convert the object into a dict
http_headers_config_dict = http_headers_config_instance.to_dict()
# create an instance of HttpHeadersConfig from a dict
http_headers_config_from_dict = HttpHeadersConfig.from_dict(http_headers_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


