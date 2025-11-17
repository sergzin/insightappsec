# MsalConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**x509_cert_filename** | **str** |  | [optional] 
**x509_cert_password** | **str** |  | [optional] 
**x509_cert_store_key** | **str** |  | [optional] 
**tenant_id** | **str** |  | [optional] 
**client_id** | **str** |  | [optional] 
**client_secret** | **str** |  | [optional] 
**scope** | **str** |  | [optional] 
**token_refresh_period** | [**MsalConfigTokenRefreshPeriod**](MsalConfigTokenRefreshPeriod.md) |  | [optional] 
**authority_url** | **str** |  | [optional] 

## Example

```python
from appsecapi.models.msal_config import MsalConfig

# TODO update the JSON string below
json = "{}"
# create an instance of MsalConfig from a JSON string
msal_config_instance = MsalConfig.from_json(json)
# print the JSON string representation of the object
print(MsalConfig.to_json())

# convert the object into a dict
msal_config_dict = msal_config_instance.to_dict()
# create an instance of MsalConfig from a dict
msal_config_from_dict = MsalConfig.from_dict(msal_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


