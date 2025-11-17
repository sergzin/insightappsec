# MsalConfigTokenRefreshPeriod


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**seconds** | **int** |  | [optional] 
**zero** | **bool** |  | [optional] 
**nano** | **int** |  | [optional] 
**negative** | **bool** |  | [optional] 
**positive** | **bool** |  | [optional] 
**units** | [**List[MsalConfigTokenRefreshPeriodUnitsInner]**](MsalConfigTokenRefreshPeriodUnitsInner.md) |  | [optional] 

## Example

```python
from appsecapi.models.msal_config_token_refresh_period import MsalConfigTokenRefreshPeriod

# TODO update the JSON string below
json = "{}"
# create an instance of MsalConfigTokenRefreshPeriod from a JSON string
msal_config_token_refresh_period_instance = MsalConfigTokenRefreshPeriod.from_json(json)
# print the JSON string representation of the object
print(MsalConfigTokenRefreshPeriod.to_json())

# convert the object into a dict
msal_config_token_refresh_period_dict = msal_config_token_refresh_period_instance.to_dict()
# create an instance of MsalConfigTokenRefreshPeriod from a dict
msal_config_token_refresh_period_from_dict = MsalConfigTokenRefreshPeriod.from_dict(msal_config_token_refresh_period_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


