# MsalConfigTokenRefreshPeriodUnitsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**duration_estimated** | **bool** |  | [optional] 
**time_based** | **bool** |  | [optional] 
**date_based** | **bool** |  | [optional] 

## Example

```python
from appsecapi.models.msal_config_token_refresh_period_units_inner import MsalConfigTokenRefreshPeriodUnitsInner

# TODO update the JSON string below
json = "{}"
# create an instance of MsalConfigTokenRefreshPeriodUnitsInner from a JSON string
msal_config_token_refresh_period_units_inner_instance = MsalConfigTokenRefreshPeriodUnitsInner.from_json(json)
# print the JSON string representation of the object
print(MsalConfigTokenRefreshPeriodUnitsInner.to_json())

# convert the object into a dict
msal_config_token_refresh_period_units_inner_dict = msal_config_token_refresh_period_units_inner_instance.to_dict()
# create an instance of MsalConfigTokenRefreshPeriodUnitsInner from a dict
msal_config_token_refresh_period_units_inner_from_dict = MsalConfigTokenRefreshPeriodUnitsInner.from_dict(msal_config_token_refresh_period_units_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


