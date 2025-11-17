# SslCertConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**file** | **str** |  | [optional] 
**password** | **str** |  | [optional] 
**serial_number** | **str** |  | [optional] 
**issuer_name_base64** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.ssl_cert_config import SslCertConfig

# TODO update the JSON string below
json = "{}"
# create an instance of SslCertConfig from a JSON string
ssl_cert_config_instance = SslCertConfig.from_json(json)
# print the JSON string representation of the object
print(SslCertConfig.to_json())

# convert the object into a dict
ssl_cert_config_dict = ssl_cert_config_instance.to_dict()
# create an instance of SslCertConfig from a dict
ssl_cert_config_from_dict = SslCertConfig.from_dict(ssl_cert_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


